# Skip Trace Quality Enhancer — Skill #10

**Skill ID:** skip-trace-quality-enhancer  
**Version:** 1.0  
**Category:** Lead Gen  
**RE Reset Skill #10**

## Description

Not all skip trace results are equal. A raw hit might return 6 phone numbers with no quality signal — you waste hours dialing disconnected lines and wrong contacts. This skill takes raw skip trace output and runs a quality enhancement layer: confidence scoring, phone type classification, recency ranking, deduplication, DNC cross-reference, and prioritized outreach ordering.

**Use when:** You have a list of leads with raw skip trace data and need to know which phone to call first, which emails are likely live, and which contacts to skip entirely.  
**Triggers on:** "clean skip trace results", "rank contacts", "which number should I call", "score these phones", "DNC check", "enhance skip trace", "best contact for", "quality check my leads"

---

## Why Quality Matters

Raw skip trace returns 3–8 phone numbers per person. Without quality scoring:
- 40–60% of dials hit disconnected lines
- You call landlines when the person only answers mobile
- You hit wrong relatives with the same last name
- You burn DNC violations ($500–$1,500 per call)
- You don't know which email is actually monitored

A 2-hour session of calling 50 unscored leads → 8–12 real conversations.  
The same session with quality-scored leads → 22–28 real conversations.

---

## Quality Dimensions

### 1. Phone Line Type
| Type | Priority | Notes |
|------|----------|-------|
| Mobile (cell) | 🟢 Highest | Person answers; also enables SMS |
| VoIP | 🟡 Medium | Could be cell or business line; worth trying |
| Landline | 🟠 Lower | Answer rates declining; useful as backup |
| Unknown | ⚪ Unranked | Try only after mobile/VoIP exhausted |

### 2. Confidence Score (from provider)
| Score | Meaning | Action |
|-------|---------|--------|
| 90–100% | Strong match — owner linked | Call first |
| 70–89% | Good match — likely owner | Call second |
| 50–69% | Partial match — possible relative/spouse | Call third |
| <50% | Weak match | Skip unless no better option |

### 3. Line Recency
- **Connected in last 6 months:** High value — person is active on this number
- **Connected 6–24 months:** Medium — number still active, person may have moved on
- **Connected 24+ months:** Low — stale, high disconnect risk
- **No recency data:** Treat as medium

### 4. Do Not Call Status
- **Federal DNC Registry:** Never call (TCPA violation — up to $1,500/call)
- **State DNC List:** Check state-specific rules (TX, FL, CA have strict rules)
- **Internal DNC (your list):** Cross-reference against your opt-out log
- **Litigator list:** Check known TCPA litigators (use 000800.com or TCPA Guardian)

### 5. Email Quality
| Signal | Score |
|--------|-------|
| @gmail.com / @yahoo.com / @hotmail.com (common) | Medium — valid but high-volume inbox |
| @icloud.com | High — typically owner's personal account |
| Custom domain (e.g., @smithbusiness.com) | High — business owner, reads email |
| Catch-all domain (generic MX) | Low — may not deliver |
| Bounced previously | Remove |

---

## Quality Scoring Formula

Score each contact record (phone or email) 0–100:

```
PHONE SCORE = (Type_Weight × 0.3) + (Confidence × 0.4) + (Recency_Weight × 0.2) + (DNC_Clear × 0.1)

Where:
  Type_Weight:     Mobile=100, VoIP=70, Landline=40, Unknown=20
  Confidence:      Provider score (0–100)
  Recency_Weight:  <6mo=100, 6-24mo=60, 24+mo=20, Unknown=50
  DNC_Clear:       Not on DNC=100, On DNC=0 (exclude immediately)

EMAIL SCORE = (Domain_Weight × 0.4) + (Confidence × 0.4) + (Bounce_History × 0.2)
  Domain_Weight:   Custom=100, iCloud=90, Gmail/Yahoo=70, Catch-all=30
  Bounce_History:  Never bounced=100, Soft bounce=50, Hard bounce=0
```

---

## Output Format

### Single Lead Output
```
LEAD: John Smith — 1234 Oak St, Lubbock TX 79401
SKIP TRACE SOURCE: BatchSkipTracing (run: 2026-03-21)

PHONES (ranked by quality):
  1. (806) 555-1234 [Mobile, 94% confidence, 3mo recency] — Score: 87 🟢 CALL FIRST
  2. (806) 555-9876 [VoIP, 71% confidence, 14mo recency] — Score: 61 🟡 BACKUP
  3. (806) 555-4321 [Landline, 55% confidence, 30mo recency] — Score: 31 🟠 LOW VALUE
  4. (806) 555-0011 [Unknown, 43% confidence, unknown recency] — Score: 22 ⚪ SKIP

DNC STATUS: Clear on Federal + TX state list ✅

EMAILS (ranked by quality):
  1. jsmith@smithrentals.com [Custom domain, 88% confidence] — Score: 89 🟢 USE
  2. jsmith1965@gmail.com [Gmail, 72% confidence] — Score: 65 🟡 SECONDARY

OUTREACH PLAN:
  Call #1: (806) 555-1234 — Mobile
  Text: (806) 555-1234 — Mobile (SMS eligible)
  Email: jsmith@smithrentals.com
  Backup call: (806) 555-9876

CONFIDENCE SUMMARY: High — 3 quality contacts found
```

### Batch Output (CSV Columns)
```
lead_id, owner_name, address, best_phone, best_phone_score, best_phone_type, 
best_email, best_email_score, dnc_clear, outreach_eligible, skip_reason
```

---

## Inputs

| Input | Format | Notes |
|-------|--------|-------|
| Raw skip trace data | CSV or paste | From any provider |
| Provider name | Text | BatchSkipTracing, PropStream, REISift |
| DNC check | true/false | Default: true |
| Score threshold | Number (0–100) | Filter out contacts below threshold |
| Market state | Text (e.g., "TX") | For state-specific DNC rules |

---

## DNC Check Workflow

```
1. Federal DNC: donotcall.gov registry (API: $7,500/yr for access, or use list service)
   → Affordable alternative: dncscrub.com, DNCListService.com ($0.001/check)

2. State DNC: Check state-specific lists
   → TX: Texas No-Call list (texasnocall.com)
   → CA: enforceable for CA residents
   → FL: Florida Do Not Call Act

3. Internal opt-out log: Cross-reference your CSV against CRM opt-out records

4. TCPA litigator scrub: Optional but smart for large lists
   → Service: 000800.com, Real Estate Scrubbing services
```

---

## Batch Processing Workflow

```
INPUT: Raw skip trace CSV (from any provider)
  ↓
NORMALIZE: Standardize phone formats (E.164), email lowercase
  ↓
TYPE CLASSIFICATION: Carrier lookup (Twilio Lookup API or Telnyx: ~$0.005/number)
  ↓
DNC SCRUB: Check federal + state + internal opt-out
  ↓
SCORE: Apply quality formula to each contact method
  ↓
RANK: Sort contacts per lead by score (highest first)
  ↓
FLAG: Mark leads as "outreach ready", "partial", or "no valid contacts"
  ↓
OUTPUT: Enhanced CSV + summary stats
```

### Carrier Lookup (Phone Type Classification)
Best option: Twilio Lookup API
```bash
curl -X GET "https://lookups.twilio.com/v2/PhoneNumbers/+18065551234?Fields=line_type_intelligence" \
  -u "$TWILIO_ACCOUNT_SID:$TWILIO_AUTH_TOKEN"

# Returns: mobile, landline, voip, toll-free, fixed-voip, non-fixed-voip, unknown
# Cost: ~$0.005/lookup
```

---

## Example Prompts

**Score a paste of raw skip trace:**
> "Here's raw skip trace output for 12 leads [paste]. Score each contact, flag DNC risks, and give me a ranked outreach list."

**Single lead quality check:**
> "I got these 5 phone numbers back for John Smith at 1234 Oak St Lubbock: [list]. Which one should I call first and why?"

**Batch enhancement:**
> "I have a CSV of 200 leads from BatchSkipTracing. Enhance the quality, remove DNC numbers, and give me the top 50 to call today."

**Email quality check:**
> "Which of these emails are worth sending to: jsmith@gmail.com, john.smith@smithco.net, jsmith65@hotmail.com?"

---

## Integration with Other Skills

| Skill | How It Connects |
|-------|----------------|
| #6 Expired MLS Hunter | Enrich expired listing seller contacts |
| #7 Driving for Dollars | Quality-score D4D route leads |
| #8 Tax Delinquency Finder | Scrub tax delinquent owner contacts |
| #9 Lead Data Stack | Feed enhanced contacts into master database |
| Follow-Up Sequence (#40) | Route quality-scored leads to right sequence |
| GHL CRM | Push enhanced contact to GHL record (phone + email ranked) |

---

## Quality Benchmarks

| Metric | Target | Poor |
|--------|--------|------|
| Dial-to-connect rate | >30% | <15% |
| Mobile % of contacts | >60% | <40% |
| DNC violation rate | 0% | Any |
| Avg contact confidence | >75% | <55% |
| List cost per contact | <$0.25 | >$0.50 |

---

## CRM Push — GHL Integration

After enhancement, push best contact to GHL:
```bash
# Update contact phone (primary)
curl -X PUT "https://rest.gohighlevel.com/v1/contacts/{contactId}" \
  -H "Authorization: Bearer $GHL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "+18065551234",
    "tags": ["skip-trace-enhanced", "quality-score-87", "mobile-verified"]
  }'
```

Tag convention: `quality-score-{score}` enables filtering in GHL smart lists.

---

## Notes & Compliance

- **TCPA:** Every scrubbed mobile number that will receive SMS must have documented consent OR fall under established business relationship (EBR) exemption for investor-to-owner contact. When in doubt, call only — do not text unsolicited.
- **FDCPA:** Does not apply to direct investors purchasing property (not debt collection), but document your investor status.
- **Record keeping:** Log DNC scrub dates and services used. Regulators require you to show due diligence.
- **Re-scrub cadence:** DNC lists update monthly — re-scrub any list older than 31 days before dialing.
- **Revocation:** Any person who says "stop calling" must be added to your internal DNC immediately, that call.
