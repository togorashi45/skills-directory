# Probate Leads Finder

**Skill ID:** probate-leads-finder  
**Version:** 1.0  
**Category:** Lead Gen  
**RE Reset Skill #3**

## Description

Find motivated sellers through probate court filings. When someone dies and leaves real estate, heirs often want to sell quickly — especially if the property is out of state or needs work. Probate leads are among the highest-converting motivated seller lists because heirs are emotionally and financially motivated to close.

**Use when:** You want pre-market leads with high sell motivation.  
**Triggers on:** "probate leads in", "find estate sales", "probate properties", "recently deceased property owners"

---

## Inputs

| Input | Format | Required |
|-------|--------|----------|
| County/State | e.g., "Arapahoe County, CO" | Yes |
| Date range | Filing date range (default: last 90 days) | Optional |
| Property type | SFR, multi-family, land (default: SFR) | Optional |

---

## Outputs

- Lead list: decedent name, property address, estate value, attorney name, case number, filing date
- Scored by: estate size, time since filing, property condition indicators
- Skip-trace ready CSV (feed directly into Skip Trace Bot)

---

## Understanding Probate

**How it works:**
1. Person dies owning real estate
2. Estate opens probate case at county court
3. Personal representative (heir) is assigned
4. They have authority to sell the property
5. Most want to sell fast — carrying costs add up

**Best windows:**
- **30-90 days after filing**: PR just getting started, open to offers
- **6-12 months in**: Case dragging, more motivated
- **Contested estates**: Most motivated — multiple heirs, disagreements

**Key contacts:**
- Personal Representative (PR) — who to call
- Probate attorney — gatekeepers, can be allies
- Heirs — secondary contacts if PR unresponsive

---

## Steps

### Step 1 — Find Probate Filings

**Option A: County Court Website (Free)**

Most Colorado counties publish probate records online.

**Prompt Marcus:**
> "Search [county] probate court records for new estate filings in the last 90 days. I'm looking for estates that include real property."

**Colorado County Probate Search URLs:**
```
Arapahoe County: https://www.arapahoecounty.org/clerk-recording/court-records
Denver County:   https://www.denvercountycourt.org/records/
Jefferson County: https://www.jeffco.us/1440/Court-Records
Adams County:    https://www.adcogov.org/clerk-and-recorders-office
El Paso County:  https://www.elpasoco.com/clerk-and-recorder/
```

**What to search for:**
- Case type: "PR" (Probate) or "Estate"  
- Filing date: Last 90 days
- Look for cases with real property in the assets

**Script: `scripts/probate_scraper.py`**
```python
import requests
from bs4 import BeautifulSoup
import csv, time

def search_probate_records(county, state, days_back=90):
    """
    Scrape county probate records.
    NOTE: Each county has different website structure.
    This template works for counties using Tyler Technologies' e-Filing system.
    """
    # Tyler Technologies court search (common in CO counties)
    base_url = f"https://www.{county.lower().replace(' ', '')}.co.us/court-records"
    
    print(f"Searching probate records for {county}, {state}")
    print(f"Manual step required: Visit {base_url}")
    print(f"Search criteria:")
    print(f"  - Case type: Probate/Estate (PR)")
    print(f"  - Filed: Last {days_back} days")
    print(f"  - Status: Open/Pending")
    
    # Return structured template for manual entry
    return {
        'county': county,
        'state': state,
        'search_url': base_url,
        'manual_required': True,
        'fields_to_capture': [
            'case_number', 'decedent_name', 'filing_date',
            'personal_representative', 'attorney', 'estate_value'
        ]
    }

def parse_probate_csv(input_file):
    """Parse manually exported probate records CSV."""
    with open(input_file) as f:
        return list(csv.DictReader(f))
```

**Option B: PACER / Court Data Aggregators**

For faster, automated pulls use:
- **Probate Data** (probatedata.com) — $0.15-0.25/record
- **US Legal Leads** (uslegalleads.com) — Monthly subscription
- **Batch Probate Leads** — Wholesale probate lists

**Prompt Marcus:**
> "Pull probate leads from [service] for [county]. Filter for estates with real property. Export and parse the results."

---

### Step 2 — Property Lookup

**Prompt Marcus:**
> "For each probate case, cross-reference the decedent's name with county property records to find the address and assess value."

**Script: `scripts/probate_property_match.py`**
```python
import requests, csv

def lookup_property_by_owner(owner_name, county, state):
    """
    Cross-reference decedent name with county assessor records.
    Returns property address and estimated value.
    """
    # Most counties have online assessor search
    # Example: Arapahoe County
    assessor_urls = {
        'arapahoe': 'https://www.co.arapahoe.co.us/1029/Property-Search',
        'denver': 'https://www.denvergov.org/Government/Agencies-Departments-Offices/Departments/Assessors-Office',
        'jefferson': 'https://assessor.jeffco.us/assessor-data/property-search'
    }
    
    county_key = county.lower().split()[0]
    url = assessor_urls.get(county_key, f'https://assessor.{county_key}.gov')
    
    return {
        'owner_name': owner_name,
        'search_url': url,
        'note': f'Search "{owner_name}" at county assessor to find property details'
    }

def enrich_probate_leads(probate_records, output_file):
    """Enrich probate records with property data."""
    enriched = []
    for record in probate_records:
        # Add property lookup instruction
        prop = lookup_property_by_owner(
            record.get('decedent_name', ''),
            record.get('county', ''),
            record.get('state', '')
        )
        record.update(prop)
        enriched.append(record)
    
    if enriched:
        with open(output_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=enriched[0].keys())
            writer.writeheader()
            writer.writerows(enriched)
    
    return enriched
```

---

### Step 3 — Lead Scoring

**Prompt Marcus:**
> "Score these probate leads. Prioritize by: estate value, time since filing, number of heirs, and whether property is owner-occupied or vacant."

**Script: `scripts/probate_score.py`**
```python
import csv
from datetime import datetime

def score_probate_lead(record):
    """Score a probate lead on 0-100 scale."""
    score = 0
    
    # Time since filing (sweet spot: 30-180 days)
    try:
        filing_date = datetime.strptime(record.get('filing_date', ''), '%Y-%m-%d')
        days_since = (datetime.now() - filing_date).days
        if 30 <= days_since <= 180:
            score += 30
        elif days_since < 30:
            score += 20  # Too early, PR still overwhelmed
        elif 180 < days_since <= 365:
            score += 25  # Getting stale but still motivated
    except:
        pass
    
    # Estate value (prefer mid-range — big enough to matter, not so big heirs are patient)
    try:
        value = float(str(record.get('estate_value', '0')).replace('$', '').replace(',', ''))
        if 100000 <= value <= 500000:
            score += 25
        elif 500000 < value <= 1000000:
            score += 15
        elif value > 0:
            score += 10
    except:
        pass
    
    # Multiple heirs (more parties = more motivation to just sell)
    heir_count = int(record.get('heir_count', 1))
    if heir_count >= 3:
        score += 20
    elif heir_count == 2:
        score += 10
    
    # Out-of-state heirs
    if record.get('heir_state', '') != record.get('property_state', ''):
        score += 15
    
    # Attorney assigned (more organized process)
    if record.get('attorney', ''):
        score += 10
    
    return min(score, 100)

def score_all_leads(input_file, output_file):
    with open(input_file) as f:
        leads = list(csv.DictReader(f))
    
    for lead in leads:
        lead['probate_score'] = score_probate_lead(lead)
        lead['tier'] = 'HIGH' if lead['probate_score'] >= 65 else (
                       'MEDIUM' if lead['probate_score'] >= 40 else 'LOW')
    
    leads.sort(key=lambda x: int(x.get('probate_score', 0)), reverse=True)
    
    with open(output_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=leads[0].keys())
        writer.writeheader()
        writer.writerows(leads)
    
    high = sum(1 for l in leads if l['tier'] == 'HIGH')
    print(f"Scored {len(leads)} probate leads: {high} HIGH priority")
```

---

### Step 4 — Outreach Sequence

**Script: `scripts/probate_outreach.py`**

**Prompt Marcus:**
> "Generate a compassionate but direct outreach letter for [personal representative name] regarding the estate of [decedent name] at [property address]."

**Template letter:**
```
[Date]

[Personal Representative Name]
[City, State]

Re: Property at [Address]

Dear [First Name],

I understand you're handling the estate of [Decedent Name], and I wanted to reach out at what I'm sure is a difficult time.

I'm a local real estate investor who specializes in purchasing homes quickly and in as-is condition — which is often helpful for families navigating probate. There's no need to clean out, repair, or list the property.

If selling [Address] is something the estate may need to do, I'd be glad to make a straightforward, no-obligation offer within 24 hours of speaking with you.

My contact information:
[Your name, phone, email]

I respect that timing is sensitive. No pressure — just wanted you to know this option exists.

Respectfully,
[Your Name]
```

**Note:** Always use a compassionate tone. This is someone dealing with loss.

---

## Example Prompts

**Find fresh leads:**
> "Pull probate filings for Arapahoe County, CO from the last 60 days. I want estates with real property and multiple heirs."

**Score and prioritize:**
> "I have 50 probate cases. Score them and give me the top 15 to contact first."

**Draft outreach:**
> "Write a probate letter to John Smith who's the PR for the estate of Mary Smith at 123 Oak Street, Denver."

---

## Data Sources

| Source | Cost | Coverage | Notes |
|--------|------|----------|-------|
| County court websites | Free | County-specific | Manual, time-intensive |
| Probate Data (.com) | $0.15-0.25/record | National | Best value |
| US Legal Leads | ~$200/mo | National | High quality |
| ATTOM Data | $$$ | National | Bundled with other data |
| PropStream | $99/mo | National | Easy but less granular |

---

## Tips

- **First contact = letter, not call**: PRS are overwhelmed. A letter stands out.
- **Follow up 3x**: 30/60/90 day cadence
- **Build attorney relationships**: Probate attorneys refer clients regularly. Lunch + referral fee = ongoing pipeline
- **Don't lowball**: Heirs know the value. Fair offer + certainty + speed wins
- **Combine with Skip Trace Bot (#1)** to get phone numbers for follow-up calls
- **Stack with Distressed Scraper (#2)**: A probate property that's ALSO code-violated = maximum motivation

---

## Target Counties (Priority — from probate-lead-scraper)
- Denver County, CO
- Jefferson County, CO
- Arapahoe County, CO
- El Paso County, CO
*(Expand based on Jake's active markets)*

## Notion Push (from probate-lead-scraper)

After scoring, push to Notion Probate Pipeline database:
```bash
# POST to Notion database with enriched lead data
# Database: 32f4c2ea-4c67-81bc-8951-db8471488930 (check current DB ID in TOOLS.md)
curl -X POST "https://api.notion.com/v1/pages" \
  -H "Authorization: Bearer [YOUR_NOTION_API_KEY]" \
  -H "Content-Type: application/json" \
  -H "Notion-Version: 2022-06-28" \
  -d '{"parent":{"database_id":"<probate-db-id>"},"properties":{...}}'
```

## Lead Output Format (from probate-lead-scraper)

```
📋 Probate Lead: Smith Estate
━━━━━━━━━━━━━━━━━━━━━━━━
Case #: 2026-PR-04821
Filed: Feb 14, 2026 (34 days ago)
Property: 5522 Maple Dr, Denver CO 80220
Estimated Value: $485,000 | Mortgage Est: $110,000 | Equity: ~$375K (77%)
PR: Sarah Johnson (daughter, out-of-state — TX)
PR Phone: (512) 555-8821 | Email: sjohnson@email.com
Score: 85/100 🔴 HOT
Outreach: [Letter generated] [Call script ready]
```

## Legal Notes

- Probate records are public — searching them is legal
- Always be respectful and transparent in outreach
- Check state-specific probate laws (Colorado: 7-month creditor period)
- Some counties restrict when estate assets can be sold — verify with attorney
