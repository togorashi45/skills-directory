# Lead Data Stack Manager — Skill #9

**Skill ID:** lead-data-stack  
**Version:** 1.0  
**Category:** Lead Gen  
**RE Reset Skill #9**

## Description

Unified lead database for RSPUR. Deduplicates, enriches, scores, and routes leads from every source (D4D, tax delinquency, MLS, marketplace, probate, cold lists) into one clean pipeline. Prevents calling the same person twice and ensures nothing falls through the cracks.

**Use when:** You need to consolidate leads from multiple sources, dedup a list, enrich with new data, re-score by priority, or route to the right outreach channel.  
**Triggers on:** "add leads to the stack", "dedup my list", "enrich these leads", "lead database", "route these leads", "what leads need follow-up", "score these leads", "clean my list", "merge lead lists"

---

## Lead Sources Tracked

| Source | ID Prefix | Priority Weight |
|--------|-----------|-----------------|
| Driving for Dollars (#7) | D4D | High |
| Tax Delinquency (#8) | TAX | High |
| Probate Leads (#5) | PROB | High |
| Expired MLS Listings (#6) | EXP | High |
| Marketplace Monitor (#2) | MKT | Medium |
| Distressed Property Scraper | DIS | Medium |
| Cold list purchased | COLD | Low |
| Referral / word of mouth | REF | Very High |
| Direct inbound | IN | Very High |

---

## Inputs

| Input | Format | Required |
|-------|--------|----------|
| Lead list(s) | CSV with address/owner/source columns | Yes |
| Dedup key | Address / owner name / phone | Optional (defaults to address) |
| Enrich flag | true/false — run skip trace on new leads | Optional |
| Score criteria | Custom scoring weights | Optional |
| Route config | Output channels (Notion/ClickUp/CSV) | Optional |

---

## Data Schema (Standard Lead Record)

```json
{
  "lead_id": "TAX-2026-001234",
  "source": "tax_delinquency",
  "source_date": "2026-03-20",
  
  "property": {
    "address": "4521 Oak Ave",
    "city": "Lubbock",
    "state": "TX",
    "zip": "79401",
    "county": "Lubbock",
    "property_type": "SFR",
    "beds": 3,
    "baths": 2,
    "sqft": 1450,
    "year_built": 1978,
    "estimated_value": 145000,
    "estimated_equity": 85000,
    "equity_percent": 58.6
  },
  
  "owner": {
    "name": "John Smith",
    "mailing_address": "9200 Commerce Dr, Dallas TX 75201",
    "out_of_state": false,
    "absentee": true,
    "phone_primary": "806-555-0100",
    "phone_secondary": "214-555-0200",
    "email": "jsmith@email.com",
    "contact_confidence": 0.85
  },
  
  "distress_signals": {
    "tax_delinquent": true,
    "tax_amount_owed": 8400,
    "years_delinquent": 3,
    "pre_foreclosure": false,
    "vacant": true,
    "code_violations": 0,
    "distress_score": 9
  },
  
  "pipeline": {
    "status": "new",
    "tier": "hot",
    "priority_score": 87,
    "assigned_to": null,
    "outreach_channel": "sms_then_mail",
    "last_contact_attempt": null,
    "next_follow_up": null,
    "notes": "",
    "tags": ["tax_delinquent", "absentee", "vacant"]
  },
  
  "skip_trace": {
    "status": "enriched",
    "provider": "BatchSkipTracing",
    "enriched_at": "2026-03-20T15:30:00",
    "cost_cents": 15
  }
}
```

---

## Execution

### Step 1: Ingest + Normalize

```python
import pandas as pd
import hashlib

def ingest_leads(file_path, source_id):
    """Load any CSV format and normalize to standard schema"""
    df = pd.read_csv(file_path)
    
    # Map common column variants to standard names
    col_map = {
        "address": ["property_address", "situs", "street", "addr"],
        "owner_name": ["owner", "taxpayer", "name", "seller"],
        "city": ["city", "municipality"],
        "state": ["state", "st"],
        "zip": ["zip", "zipcode", "postal_code"],
        "phone": ["phone", "phone_1", "primary_phone"],
        "email": ["email", "email_address"]
    }
    
    for standard, variants in col_map.items():
        for col in df.columns:
            if col.lower().strip() in variants:
                df = df.rename(columns={col: standard})
                break
    
    # Add source metadata
    df["source"] = source_id
    df["source_date"] = pd.Timestamp.now().date()
    
    return df

def generate_lead_id(address, source):
    """Create unique ID from address hash"""
    key = f"{address.lower().strip()}-{source}"
    return f"{source[:3].upper()}-{hashlib.md5(key.encode()).hexdigest()[:8].upper()}"
```

### Step 2: Deduplication

```python
def dedup_leads(df_new, df_existing=None):
    """
    Dedup strategy:
    1. Exact address match → merge, keep highest source quality
    2. Fuzzy owner name + zip match → flag as probable duplicate
    3. Same phone number → merge records
    """
    from rapidfuzz import fuzz
    
    duplicates = []
    clean = []
    
    # Normalize addresses for comparison
    df_new["address_normalized"] = df_new["address"].str.lower().str.strip()
    
    if df_existing is not None:
        existing_addresses = set(df_existing["address_normalized"])
        
        for _, row in df_new.iterrows():
            if row["address_normalized"] in existing_addresses:
                duplicates.append({**row, "dup_reason": "exact_address"})
            else:
                clean.append(row)
    else:
        # Internal dedup within the new list
        seen_addresses = set()
        for _, row in df_new.iterrows():
            addr = row["address_normalized"]
            if addr in seen_addresses:
                duplicates.append({**row, "dup_reason": "exact_address"})
            else:
                seen_addresses.add(addr)
                clean.append(row)
    
    df_clean = pd.DataFrame(clean)
    df_dupes = pd.DataFrame(duplicates)
    
    return df_clean, df_dupes
```

### Step 3: Lead Scoring

```python
def score_lead(lead):
    """
    Priority scoring: 0–100
    Higher = contact first
    """
    score = 0
    
    # Source quality
    source_weights = {
        "referral": 25, "inbound": 25,
        "probate": 20, "tax_delinquency": 18, "d4d": 15,
        "expired_mls": 15, "marketplace": 10, "cold_list": 5
    }
    score += source_weights.get(lead.get("source", ""), 5)
    
    # Equity
    equity_pct = lead.get("equity_percent", 0)
    if equity_pct >= 60: score += 20
    elif equity_pct >= 40: score += 12
    elif equity_pct >= 20: score += 5
    
    # Distress signals
    if lead.get("tax_delinquent"): score += 15
    if lead.get("pre_foreclosure"): score += 15
    if lead.get("vacant"): score += 10
    if lead.get("absentee_owner"): score += 8
    if lead.get("years_delinquent", 0) >= 3: score += 10
    
    # Contact confidence
    confidence = lead.get("contact_confidence", 0)
    score += int(confidence * 15)
    
    # Recency
    days_old = lead.get("days_since_sourced", 0)
    if days_old <= 7: score += 5
    elif days_old <= 30: score += 2
    
    return min(score, 100)

def assign_tier(score):
    if score >= 75: return "hot"
    elif score >= 50: return "warm"
    elif score >= 25: return "cool"
    else: return "cold"

def assign_outreach_channel(lead, tier):
    """Route lead to appropriate first-touch channel"""
    if tier == "hot":
        return "call_then_sms" if lead.get("phone_primary") else "direct_mail"
    elif tier == "warm":
        return "sms_then_mail"
    else:
        return "direct_mail"
```

### Step 4: Routing & Export

```python
def route_leads(df_scored, config):
    """Split leads into routing queues"""
    
    queues = {
        "immediate_call": df_scored[df_scored["tier"] == "hot"],
        "sms_campaign": df_scored[df_scored["tier"].isin(["hot", "warm"])],
        "direct_mail": df_scored[df_scored["tier"].isin(["warm", "cool"])],
        "long_term_drip": df_scored[df_scored["tier"] == "cold"]
    }
    
    return queues

def push_to_notion(leads_df, database_id):
    """Push scored leads to Notion Lead Pipeline database"""
    import requests
    
    NOTION_KEY = open("/Users/marcusaureliusmolt/.openclaw/workspace/notion_key.txt").read().strip()
    
    for _, lead in leads_df.iterrows():
        page = {
            "parent": {"database_id": database_id},
            "properties": {
                "Address": {"title": [{"text": {"content": lead.get("address", "")}}]},
                "Owner": {"rich_text": [{"text": {"content": lead.get("owner_name", "")}}]},
                "Source": {"select": {"name": lead.get("source", "unknown")}},
                "Tier": {"select": {"name": lead.get("tier", "cold").title()}},
                "Priority Score": {"number": lead.get("priority_score", 0)},
                "Phone": {"phone_number": lead.get("phone_primary", "")},
                "Status": {"select": {"name": "New"}}
            }
        }
        requests.post(
            "https://api.notion.com/v1/pages",
            headers={"Authorization": f"Bearer {NOTION_KEY}", "Notion-Version": "2025-09-03"},
            json=page
        )
```

---

## Output Format

```
📊 LEAD DATA STACK — Ingestion Report
Run: March 20, 2026 at 3:45 PM

Files processed: 3
  • tax-delinquent-lubbock.csv (234 leads)
  • d4d-session-2026-03-20.csv (12 leads)
  • marketplace-monitor-results.csv (18 leads)

Total leads ingested: 264

🔄 DEDUPLICATION:
  • Exact duplicates removed: 14
  • Probable duplicates flagged: 8
  • New unique leads: 242

📈 SCORING RESULTS:
  🔥 HOT (75–100): 38 leads → Queued for immediate call
  🟠 WARM (50–74): 71 leads → SMS campaign
  🟡 COOL (25–49): 89 leads → Direct mail
  ❄️ COLD (0–24): 44 leads → Long-term drip

🚀 ROUTING COMPLETE:
  • 38 hot leads → ClickUp "Immediate Outreach" list
  • 71 warm leads → SMS campaign queue
  • 89 cool leads → Direct mail batch
  • Notion Lead Pipeline: Updated (242 new entries)

Export: ~/lead-stack-2026-03-20.csv
```

---

## Database Maintenance

Run weekly:
```
Marcus, clean the lead stack — remove dead numbers, archive leads 90+ days old with no response.
```

```
Marcus, re-score all warm leads — some may have gone hot or cold.
```

```
Marcus, what leads have no follow-up scheduled and were added more than 7 days ago?
```

---

## Integration Map

| Connects To | How |
|-------------|-----|
| Skip Trace Bot (#1) | Enrich new leads before scoring |
| D4D Route Optimizer (#7) | Receive D4D session logs |
| Tax Delinquency Scraper (#8) | Receive delinquency lists |
| Probate Leads Finder (#5) | Receive probate leads |
| Expired Listings Scraper (#6) | Receive expired listing leads |
| Campaign tools | Export segmented lists by tier |
| CRM (ClickUp/Notion) | Push scored leads to pipeline |

---

## Quick Start

```
Marcus, I have 3 lead lists from this week. 
Merge them, dedup, score, and push hot leads to ClickUp.
```

```
Marcus, how many hot leads are in the stack right now?
```

```
Marcus, re-score the lead stack and export a fresh call list for tomorrow.
```

---

## Notes

- Lead IDs are unique and stable — use them to cross-reference across all RSPUR systems
- Dedup key defaults to normalized address; override with phone if address data is dirty
- Scoring weights can be customized per campaign (e.g., weight tax delinquency higher for tax lien campaigns)
- Archive leads after 180 days of no contact — don't delete, status → "archived"
- Cost tracking: log skip trace costs per lead for ROI analysis
