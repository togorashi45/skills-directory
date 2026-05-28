# SKILL.md — Lead Forge Judge

**Role:** Quality audit and approval gate  
**Trigger:** Runs after Investigator and Attorney complete, or on-demand for batch review  
**System:** Lead Forge — Colorado Front Range  
**Output:** Confidence grades (A/B/C/D) written to `properties` table; audit report generated daily

---

## Overview

The Judge is the last checkpoint before any lead reaches marketing. Nothing gets mailed, called, or imported to GHL until the Judge grades it.

The Judge:
1. Reviews every lead the Investigator produces
2. Reviews every document extraction the Attorney produces
3. Runs a full checklist against each record
4. Assigns grade A/B/C/D
5. Approves (A/B), flags (C), or rejects (D)
6. Generates daily audit report

The Judge does not decide if a property is a good deal. The Judge decides if the data is trustworthy enough to act on.

---

## System Dependencies

```
Python 3.11+
PostgreSQL 15+ (read + write access)
requests (for web verification)
structlog

Environment variables:
DATABASE_URL=postgresql://user:pass@localhost:5432/lead_forge
BRAVE_SEARCH_API_KEY=<from TOOLS.md>
```

---

## 1. Grading Scale

| Grade | Meaning | Action |
|-------|---------|--------|
| **A** | High confidence. Strong distress signals. Clean data. | Approve for marketing immediately |
| **B** | Good data. Moderate confidence. Minor issues resolved. | Approve for marketing |
| **C** | Data quality issues or unresolved questions. | Flag for human review — Jake decides |
| **D** | Reject. Bad data, duplicate, or resolved case. | Reject, log reason, do not market |

**A and B → `marketing_approved = True`**  
**C → `needs_human_review = True`**  
**D → `rejected = True`, `rejection_reason` logged**

---

## 2. Full Audit Checklist

Run every check, in order. Log the result of each check.

### Check 1: Duplicate Detection

Even after Investigator deduplication, cross-check for near-duplicate records:

```python
def check_duplicate(property_id: int) -> tuple[bool, str]:
    """
    Returns: (is_duplicate, reason)
    """
    prop = db.get_property(property_id)
    
    # Exact hash match
    existing = db.query("""
        SELECT id FROM properties 
        WHERE address_hash = %s AND id != %s
    """, [prop.address_hash, property_id])
    if existing:
        return True, f"EXACT_DUPLICATE:property_id={existing[0].id}"
    
    # Fuzzy match: same street number + street name + zip, different hash
    # (catches normalization failures like "St" vs "Street")
    fuzzy = db.query("""
        SELECT id FROM properties
        WHERE street_number = %s AND zip = %s 
        AND SIMILARITY(street_name, %s) > 0.8
        AND id != %s
    """, [prop.street_number, prop.zip, prop.street_name, property_id])
    if fuzzy:
        return True, f"FUZZY_DUPLICATE:property_id={fuzzy[0].id}:verify_manually"
    
    return False, None
```

**If duplicate found:** Grade D, reason = `DUPLICATE:{existing_id}`

---

### Check 2: Address Validity

```python
def check_address(prop) -> tuple[bool, list[str]]:
    issues = []
    
    # Required fields present
    if not prop.street_number:
        issues.append("MISSING_STREET_NUMBER")
    if not prop.street_name:
        issues.append("MISSING_STREET_NAME")
    if not prop.zip:
        issues.append("MISSING_ZIP")
    if not prop.city:
        issues.append("MISSING_CITY")
    
    # Zip code format (Colorado zips: 80xxx – 81xxx)
    if prop.zip:
        if not re.match(r'^8[01]\d{3}(-\d{4})?$', prop.zip):
            issues.append(f"INVALID_CO_ZIP:{prop.zip}")
    
    # Street number must be numeric
    if prop.street_number:
        if not re.match(r'^\d+[A-Z]?$', prop.street_number.strip()):
            issues.append(f"INVALID_STREET_NUMBER:{prop.street_number}")
    
    # Address must not be PO Box (property address)
    if prop.full_address and re.search(r'P\.?O\.?\s*BOX', prop.full_address, re.IGNORECASE):
        issues.append("PROPERTY_ADDRESS_IS_PO_BOX")
    
    return len(issues) == 0, issues
```

---

### Check 3: Owner Name Validity

```python
def check_owner_name(prop) -> tuple[bool, list[str]]:
    issues = []
    
    if not prop.owner_entity_name and not prop.owner_last_name:
        issues.append("MISSING_OWNER_NAME")
        return False, issues
    
    name = prop.owner_entity_name or f"{prop.owner_first_name} {prop.owner_last_name}"
    
    # Too short
    if len(name.strip()) < 3:
        issues.append(f"OWNER_NAME_TOO_SHORT:{name}")
    
    # Garbled OCR characters
    garble = re.findall(r'[^a-zA-Z0-9\s\.,\'\-&]', name)
    if len(garble) > 2:
        issues.append(f"GARBLED_OWNER_NAME:{name[:50]}")
    
    # All digits (clearly wrong)
    if re.match(r'^\d+$', name.strip()):
        issues.append(f"OWNER_NAME_ALL_DIGITS:{name}")
    
    # "Unknown" or placeholder values
    PLACEHOLDER_NAMES = ['unknown', 'n/a', 'none', 'vacant', 'occupant', 'resident']
    if name.lower().strip() in PLACEHOLDER_NAMES:
        issues.append(f"OWNER_NAME_PLACEHOLDER:{name}")
    
    return len(issues) == 0, issues
```

---

### Check 4: Phone Number Validation

```python
import phonenumbers

def check_phone_numbers(property_id: int) -> tuple[bool, list[str]]:
    issues = []
    trace = db.get_skip_trace(property_id)
    
    if not trace:
        return True, []  # No skip trace yet — not a failure
    
    for field in ['phone_1', 'phone_2', 'phone_3']:
        phone = getattr(trace, field, None)
        if not phone:
            continue
        try:
            parsed = phonenumbers.parse(phone, "US")
            if not phonenumbers.is_valid_number(parsed):
                issues.append(f"INVALID_PHONE:{field}:{phone}")
                db.update_skip_trace_field(property_id, field, None)
        except phonenumbers.NumberParseException:
            issues.append(f"UNPARSEABLE_PHONE:{field}:{phone}")
            db.update_skip_trace_field(property_id, field, None)
    
    return len(issues) == 0, issues
```

---

### Check 5: Signal Status Verification (Web Check)

For high-score leads (distress_score >= 50) and newly added leads, verify signal status is still active.

**When to run web check:**
- All Tier A leads (score >= 80)
- All Tier B leads (score >= 50)
- Any lead where `signal_type = ned_foreclosure` and `signal_date` > 90 days ago

**NED status verification:**
```python
def verify_ned_status(county: str, file_number: str) -> str:
    """
    Returns: 'Active' | 'Postponed' | 'Sold' | 'Dismissed' | 'Unknown'
    
    Queries the appropriate county PT portal to verify current status.
    Uses Brave Search as fallback if direct portal query fails.
    """
    # Try county portal first (same URL as Investigator uses)
    portal_url = COUNTY_NED_PORTALS.get(county)
    if portal_url:
        try:
            status = query_ned_portal(portal_url, file_number)
            if status:
                return status
        except Exception as e:
            log.warning(f"Portal check failed for {county} {file_number}: {e}")
    
    # Fallback: Brave Search
    query = f'"{file_number}" {county} county colorado foreclosure site:*.gov'
    results = brave_search(query)
    # Parse results for status keywords
    for result in results[:3]:
        text = (result.get('title', '') + ' ' + result.get('snippet', '')).lower()
        if 'dismissed' in text or 'withdrawn' in text or 'paid' in text:
            return 'Dismissed'
        if 'sold' in text or 'auction' in text:
            return 'Sold'
    
    return 'Unknown'
```

**If NED status = Dismissed or Sold:**
- Grade D, reason = `FORECLOSURE_RESOLVED`
- Set `distress_signal.is_active = False` for this signal
- Recalculate property score

---

### Check 6: Probate Status Verification

For leads with probate signal:
- Check if estate is still open (not closed/discharged)
- If closed: mark signal inactive, recalculate score

```python
def verify_probate_status(case_number: str, county: str) -> str:
    """
    Returns: 'Open' | 'Closed' | 'Unknown'
    Check cocourts.com or web search for current estate status.
    """
```

---

### Check 7: Tax Delinquency Status

For leads where `signal_type = tax_delinquent` and `signal_date` > 12 months:
- Tax may have been paid after annual list was published
- Flag for verification if delinquency is over 1 year old and not confirmed by current search

---

### Check 8: OCR Quality Review (Attorney Output)

Review all `ocr_documents` records linked to this property where `ocr_confidence < 0.85` or `needs_review = True`.

```python
def check_ocr_quality(property_id: int) -> tuple[bool, list[str]]:
    issues = []
    docs = db.get_ocr_docs_for_property(property_id)
    
    for doc in docs:
        if doc.ocr_confidence < 0.40:
            issues.append(f"EXTRACTION_FAILED:doc_id={doc.id}:type={doc.doc_type}")
        elif doc.ocr_confidence < 0.60:
            issues.append(f"LOW_OCR_CONFIDENCE:{doc.confidence:.2f}:doc_id={doc.id}")
        
        # Check for garbled field values (already flagged by Attorney)
        if doc.validation_errors:
            for err in doc.validation_errors:
                issues.append(f"ATTORNEY_VALIDATION_ERROR:{err}")
    
    return len(issues) == 0, issues
```

---

### Check 9: Data Conflicts Between Sources

When the same property has signals from multiple sources, check for conflicting data:

```python
def check_data_conflicts(property_id: int) -> tuple[bool, list[str]]:
    issues = []
    signals = db.get_signals_for_property(property_id)
    
    # Owner name conflicts across sources
    owner_names = set()
    for signal in signals:
        detail = signal.signal_detail or {}
        if detail.get('owner_name'):
            owner_names.add(normalize_name_for_comparison(detail['owner_name']))
    
    if len(owner_names) > 2:
        issues.append(f"CONFLICTING_OWNER_NAMES:{';'.join(owner_names)}")
    
    # Address format conflicts (should be same property)
    addresses = set()
    for signal in signals:
        detail = signal.signal_detail or {}
        if detail.get('property_address'):
            addresses.add(detail['property_address'].strip().upper())
    
    if len(addresses) > 1:
        # Minor variations OK (street vs st) — flag significant differences
        if any(a.split()[0] != list(addresses)[0].split()[0] for a in addresses):
            issues.append(f"CONFLICTING_ADDRESSES:{';'.join(list(addresses)[:3])}")
    
    return len(issues) == 0, issues
```

---

### Check 10: Scoring Consistency

Verify the score makes sense given the signals:

```python
def check_scoring_consistency(property_id: int) -> tuple[bool, list[str]]:
    issues = []
    prop = db.get_property(property_id)
    
    # Recalculate expected score from signals
    signals = db.get_active_signals_for_property(property_id)
    expected_score = recalculate_score(signals)
    
    # Flag if stored score differs by more than 10 points (calculation drift)
    if abs(prop.distress_score - expected_score) > 10:
        issues.append(f"SCORE_MISMATCH:stored={prop.distress_score}:calculated={expected_score}")
        # Auto-correct
        db.update_property_score(property_id, expected_score)
    
    # Flag if tier doesn't match score
    expected_tier = calculate_tier(prop.distress_score)
    if prop.priority_tier != expected_tier:
        issues.append(f"TIER_MISMATCH:stored={prop.priority_tier}:expected={expected_tier}")
        db.update_property_tier(property_id, expected_tier)
    
    return len(issues) == 0, issues
```

---

## 3. Grade Assignment Logic

After all checks, assign grade:

```python
def assign_grade(check_results: dict) -> tuple[str, str]:
    """
    check_results: {check_name: (passed: bool, issues: list[str])}
    Returns: (grade, primary_reason)
    """
    
    # Grade D conditions (any = immediate D)
    D_CONDITIONS = [
        check_results['duplicate'][0] == True,        # Is duplicate
        check_results['ned_status'] == 'Dismissed',   # Foreclosure resolved
        check_results['ned_status'] == 'Sold',
        check_results['probate_status'] == 'Closed',
        'PROPERTY_ADDRESS_IS_PO_BOX' in all_issues(check_results),
        'MISSING_STREET_NUMBER' in all_issues(check_results) and 
            'MISSING_STREET_NAME' in all_issues(check_results),  # completely missing address
    ]
    
    if any(D_CONDITIONS):
        reason = next_d_reason(check_results)
        return "D", reason
    
    # Collect all issues across all checks
    issues = all_issues(check_results)
    issue_count = len(issues)
    
    # Grade C conditions (flag for human review)
    C_CONDITIONS = [
        issue_count >= 3,
        'CONFLICTING_OWNER_NAMES' in issues,
        'CONFLICTING_ADDRESSES' in issues,
        'LOW_OCR_CONFIDENCE' in str(issues),
        'EXTRACTION_FAILED' in str(issues),
        check_results['ned_status'] == 'Unknown' and 
            'ned_foreclosure' in get_signal_types(check_results),  # Can't verify active NED
    ]
    
    if any(C_CONDITIONS):
        reason = issues[0] if issues else "MULTIPLE_ISSUES"
        return "C", reason
    
    # Grade A vs B based on score
    prop_score = check_results['property_score']
    if prop_score >= 80:
        return "A", "HIGH_SCORE_ALL_CHECKS_PASSED"
    elif prop_score >= 50:
        return "B", "GOOD_SCORE_ALL_CHECKS_PASSED"
    else:
        return "B", "CLEAN_DATA_MODERATE_SCORE"
```

---

## 4. Rejection Reason Codes

All D-grade rejections use standardized reason codes:

| Code | Meaning |
|------|---------|
| `DUPLICATE:{id}` | Exact duplicate of existing property |
| `FUZZY_DUPLICATE:{id}` | Near-duplicate requiring manual verification |
| `FORECLOSURE_RESOLVED` | NED dismissed, withdrawn, or sale completed |
| `PROBATE_CLOSED` | Estate settled and closed |
| `TAX_LIEN_PAID` | Confirmed tax delinquency resolved |
| `INVALID_ADDRESS` | Address cannot be validated after multiple attempts |
| `MISSING_CRITICAL_FIELDS` | Multiple required fields missing |
| `DO_NOT_CONTACT` | Property flagged DNC in database |
| `ENTITY_OWNED_BANK` | Owned by bank/servicer (already taken back) |
| `OWNER_IS_STATE_FEDERAL` | Government-owned property |
| `SCORE_TOO_LOW` | Score < 15 and only one weak signal |

---

## 5. C-Grade Escalation Rules

C-grade leads go to `needs_human_review = True`. Jake reviews these.

**Escalation priority for C-grade review queue:**
1. Properties with score >= 60 but data conflict → review first (high potential, solvable issue)
2. Properties with NED signal but unverifiable status → review second
3. Properties with Attorney OCR flags → review third
4. Properties with minor validation issues → review last

Jake's options when reviewing C-grade leads:
- Approve → `marketing_approved = True`, grade bumped to B
- Reject → `rejected = True`, add reason
- Request re-scrape → trigger fresh scrape for that county/property
- Ignore → leave in C queue for next audit

---

## 6. Daily Audit Report

Generate every morning after nightly run completes. Send to Jake via Telegram (chat ID: `7410871077`).

**Report format:**
```
LEAD FORGE — Daily Audit Report
Date: 2026-03-25 | Run: Nightly

━━━━━━━━━━━━━━━━━━━━━━━━━
LEADS REVIEWED: 89

GRADES:
  A  ✓  14  (approved for marketing)
  B  ✓  31  (approved for marketing)
  C  ⚠   9  (flagged — needs your review)
  D  ✗  35  (rejected)

TOTAL APPROVED: 45
TOTAL IN REVIEW QUEUE: 9
TOTAL REJECTED: 35

━━━━━━━━━━━━━━━━━━━━━━━━━
REJECTIONS BREAKDOWN:
  DUPLICATE:               12
  FORECLOSURE_RESOLVED:     8
  INVALID_ADDRESS:          7
  SCORE_TOO_LOW:            5
  PROBATE_CLOSED:           2
  OTHER:                    1

━━━━━━━━━━━━━━━━━━━━━━━━━
C-GRADE REVIEW QUEUE (9 leads):
  1. 1234 Main St, Denver — CONFLICTING_OWNER_NAMES (score: 95)
  2. 567 Oak Ave, Aurora — LOW_OCR_CONFIDENCE:0.52 (score: 75)
  3. 890 Pine Rd, Pueblo — NED_STATUS_UNKNOWN (score: 65)
  [...]

━━━━━━━━━━━━━━━━━━━━━━━━━
ATTORNEY REVIEW:
  Documents processed: 23
  Avg confidence: 0.84
  Flagged for review: 3
  Failed extractions: 1

━━━━━━━━━━━━━━━━━━━━━━━━━
COMMON ERROR PATTERNS (this week):
  - Broomfield ASPX scraper timing out on large result sets
  - OCR on El Paso delinquent PDF: garbled page 12
  - 3 properties appearing in both Adams and Arapahoe lists (Aurora properties)

━━━━━━━━━━━━━━━━━━━━━━━━━
CUMULATIVE DATABASE:
  Total properties: 4,847
  Marketing approved: 1,204
  Pending review: 47
  Rejected: 2,891
  Skip traced: 892

Reply /review to see the full C-grade queue.
```

---

## 7. Batch Review Mode

When Jake requests review of the C-grade queue, present leads one by one:

```
C-GRADE LEAD #1 of 9
━━━━━━━━━━━━━━━━━━━
Property: 1234 Main St, Denver CO 80204
Owner: Rodriguez Trust (tax records) / Maria Rodriguez (NED filing)
Score: 95 → Tier A (pending)
Issue: CONFLICTING_OWNER_NAMES

Signals:
  • NED Foreclosure — filed 2026-01-15 — ACTIVE (verified)
  • Tax Delinquent 2 years — $8,450 owed
  • Code Violation — open since 2025-08-03
  • Absentee Owner (mailing: 4567 Oak St, Aurora)

Skip Trace:
  Phone 1: (720) 555-0143 ✓
  Email: mrodriguez@email.com

Approve [A] | Reject [D] | Skip [→]
```

---

## 8. Marketing Export Gate

Only run export after Judge approval:

```python
def get_approved_leads_for_export(export_type: str = "direct_mail") -> list[dict]:
    """
    Returns only leads where:
    - marketing_approved = True
    - skip_traced = True (phone + address confirmed)
    - do_not_contact = False
    - Not mailed in last 14 days (Tier A) or 30 days (Tier B)
    """
    return db.query("""
        SELECT p.*, s.phone_1, s.phone_2, s.email_1
        FROM properties p
        LEFT JOIN skip_trace_results s ON s.property_id = p.id
        WHERE p.marketing_approved = True
          AND p.skip_traced = True
          AND p.do_not_contact = False
          AND (
            (p.priority_tier = 'A' AND (p.last_mailed IS NULL OR p.last_mailed < NOW() - INTERVAL '14 days'))
            OR
            (p.priority_tier = 'B' AND (p.last_mailed IS NULL OR p.last_mailed < NOW() - INTERVAL '30 days'))
          )
        ORDER BY p.distress_score DESC
    """)
```

---

## 9. Error Pattern Tracking

The Judge maintains a rolling log of common error patterns to surface systemic issues:

```python
def update_error_patterns(audit_results: list[dict]):
    """
    Aggregate rejection reasons and validation errors across the week.
    Surface top 5 recurring issues in daily report.
    
    Saves to: error_patterns table
    - pattern_type (rejection code or validation error type)
    - occurrence_count (this week)
    - example_property_ids (up to 3)
    - first_seen, last_seen
    """
```

When a pattern appears 5+ times in 7 days, escalate as a systemic issue:
> "SYSTEMIC ISSUE: Broomfield ASPX scraper timing out — occurred 8 times this week. Scraper may need Selenium timeout adjustment."

---

## 10. Database Writes

Tables the Judge reads and writes:

| Table | Operations |
|-------|-----------|
| `properties` | UPDATE: grade, marketing_approved, rejected, rejection_reason, needs_human_review |
| `distress_signals` | UPDATE: is_active (for resolved signals) |
| `ocr_documents` | UPDATE: needs_review, judge_reviewed |
| `skip_trace_results` | UPDATE: invalid phone fields nulled |
| `judge_audit_log` | INSERT: one row per lead reviewed |
| `error_patterns` | INSERT/UPDATE: rolling error aggregation |

**New `judge_audit_log` table:**
```sql
CREATE TABLE judge_audit_log (
    id              SERIAL PRIMARY KEY,
    property_id     INTEGER REFERENCES properties(id),
    audit_date      TIMESTAMP DEFAULT NOW(),
    grade           CHAR(1),
    checks_run      JSONB,    -- {check_name: {passed: bool, issues: []}}
    rejection_reason VARCHAR(100),
    confidence_notes TEXT,
    web_checks_run  BOOLEAN DEFAULT FALSE,
    run_duration_ms INTEGER
);
```

---

*Lead Forge Judge SKILL.md v1.0 | March 2026 | RE Reset*

---

## Behavioral Volatility Score (BVS)

The Judge assigns a BVS to every lead that passes initial property-level scoring. BVS measures person-level distress signals that indicate motivation to sell at a discount.

### BVS Data Sources (Free — Colorado Court Records)

| Source | Where | Signal |
|--------|-------|--------|
| Eviction filings | County court online search | Landlord in financial trouble |
| Divorce filings | County court records | Forced sale likely |
| Bankruptcy filings | PACER (federal) | Desperate to liquidate |
| IRS/State tax liens | County clerk & recorder | Financial pressure beyond property tax |
| Civil judgments | County court records | Legal/financial distress |
| Multiple address changes | Skip trace data (already collected) | Instability |

### BVS Scoring Weights

| Signal | Points |
|--------|--------|
| Active eviction filing | +30 |
| Divorce filing < 12 months | +25 |
| Bankruptcy filing (active or < 2 years) | +35 |
| IRS or state tax lien | +20 |
| Civil judgment > $10K | +15 |
| 2+ properties in distress (from Investigator data) | +15 |
| Code violations on 3+ properties | +10 |
| Multiple address changes in 2 years | +10 |
| Eviction + Divorce combo | +20 bonus |
| Bankruptcy + Tax Lien combo | +15 bonus |

### BVS Tiers

| Tier | Score | Meaning |
|------|-------|---------|
| Critical | 60+ | Extremely motivated. Priority outreach. |
| High | 40-59 | Strong distress signals. Fast follow-up. |
| Moderate | 20-39 | Some signals. Standard pipeline. |
| Low | 0-19 | Property-level distress only. No person-level signals detected. |

### BVS Rules
- BVS is additive to the property-level score, not a replacement
- A lead can have a high property score (A grade) with low BVS — that's still a good lead
- A lead with moderate property score but Critical BVS gets upgraded to A grade
- BVS data expires: re-check court records every 90 days for active leads
- Log every BVS data point with source URL and date retrieved
- If court record search returns no results, log "no records found" — do NOT assume clean
