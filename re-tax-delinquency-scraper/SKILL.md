# Tax Delinquency Scraper — Skill #8

**Skill ID:** tax-delinquency-scraper  
**Version:** 1.0  
**Category:** Lead Gen  
**RE Reset Skill #8**

## Description

Pull tax-delinquent property lists from county treasurer/tax assessor websites. Owners who haven't paid property taxes are often motivated sellers — they face liens, penalties, and eventual foreclosure. This skill scrapes or downloads delinquent tax rolls and formats them as a ready-to-use lead list.

**Use when:** You want to find distressed property owners who are behind on taxes.  
**Triggers on:** "tax delinquent leads", "pull tax delinquency list", "find tax delinquent properties", "county tax roll", "delinquent property owners", "tax lien leads", "overdue taxes"

---

## Inputs

| Input | Format | Required |
|-------|--------|----------|
| County | County name + state (e.g., "Lubbock County, TX") | Yes |
| Year | Tax year(s) to search (e.g., 2024, or 2022–2024) | Optional (defaults to current) |
| Min delinquency | Minimum amount owed (e.g., $2,000) | Optional |
| Property type | SFR / multi-family / land / all | Optional (defaults to SFR) |
| Output format | CSV / Notion / ClickUp | Optional (defaults to CSV) |

---

## County Sources by State

### Texas (Primary — RSPUR focus)
Texas counties publish delinquent tax rolls publicly. Key sources:

| County | Source | URL Pattern |
|--------|--------|-------------|
| Lubbock | Lubbock CAD | https://www.lubbockcad.org |
| Harris | Harris County Tax Office | https://www.hctax.net/Property/PropertyTax |
| Dallas | Dallas CAD | https://www.dallascad.org |
| Tarrant | Tarrant CAD | https://www.tad.org |
| Travis | Travis CAD | https://www.traviscad.org |
| Bexar | Bexar CAD | https://www.bcad.org |

**Texas-specific:** All county appraisal districts (CADs) are public. Delinquent rolls often published as PDFs or accessible via the tax office portal.

### National Resources
| Source | URL | Notes |
|--------|-----|-------|
| ATTOM Data | https://www.attomdata.com | Paid API, bulk data |
| NETR Online | https://www.netronline.com | County-by-county public records index |
| PropStream | https://app.propstream.com | Paid, includes tax delinquency filter |
| County Clerk websites | varies | Direct — free, manual |

---

## Execution

### Method 1: Direct County Download (Preferred)

**Step 1: Identify the county's tax delinquency source**
```python
# County tax delinquency URL lookup
county_sources = {
    "lubbock_tx": "https://www.lubbockcad.org/Appraisals/TaxOffice/DelinquentTaxRoll",
    "harris_tx": "https://www.hctax.net/Property/PropertyTax/DelinquentList",
    # Add more as discovered
}
```

**Step 2: Download/scrape the list**
```python
import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_tax_delinquent(county_url):
    headers = {"User-Agent": "Mozilla/5.0 (compatible; REResearch/1.0)"}
    response = requests.get(county_url, headers=headers, timeout=30)
    
    # Try PDF download first
    if "pdf" in response.headers.get("Content-Type", ""):
        return extract_from_pdf(response.content)
    
    # Otherwise parse HTML table
    soup = BeautifulSoup(response.content, "html.parser")
    tables = soup.find_all("table")
    
    for table in tables:
        df = pd.read_html(str(table))[0]
        if any(col in str(df.columns).lower() for col in ["owner", "address", "amount"]):
            return df
    
    return None
```

**Step 3: Standardize output**
```python
def standardize_delinquent_list(df):
    """Normalize column names across different county formats"""
    column_map = {
        "owner_name": ["owner", "taxpayer", "property owner", "name"],
        "situs_address": ["address", "property address", "situs", "location"],
        "amount_owed": ["amount", "delinquent amount", "total due", "balance"],
        "tax_year": ["year", "tax year", "period"],
        "account_number": ["account", "parcel", "account number", "parcel id"],
        "legal_description": ["legal", "description", "legal description"]
    }
    
    for standard_col, variants in column_map.items():
        for col in df.columns:
            if col.lower().strip() in variants:
                df = df.rename(columns={col: standard_col})
                break
    
    return df
```

---

### Method 2: PropStream API (Paid)

```python
import requests

PROPSTREAM_KEY = "your_api_key"

def pull_propstream_delinquent(county_fips, min_amount=2000):
    url = "https://api.propstream.com/v1/leads"
    headers = {"Authorization": f"Bearer {PROPSTREAM_KEY}"}
    payload = {
        "filters": {
            "tax_delinquent": True,
            "county_fips": county_fips,
            "tax_amount_owed_min": min_amount,
            "property_type": ["SFR", "MFR"]
        },
        "fields": ["address", "owner_name", "tax_amount_owed", "years_delinquent", 
                   "estimated_value", "equity_percent", "phone", "mailing_address"]
    }
    return requests.post(url, json=payload, headers=headers).json()
```

---

### Method 3: Manual Download + Parse

Many counties publish downloadable Excel/CSV files. If scraping fails:

1. Navigate to county tax office website
2. Download delinquent tax roll (usually updated monthly)
3. Upload file and run parsing script:

```python
def parse_uploaded_delinquent(file_path):
    if file_path.endswith(".pdf"):
        return parse_pdf_tax_roll(file_path)
    elif file_path.endswith((".csv", ".xlsx")):
        df = pd.read_csv(file_path) if file_path.endswith(".csv") else pd.read_excel(file_path)
        return standardize_delinquent_list(df)
```

---

## Lead Scoring for Delinquent Tax Leads

| Factor | Score |
|--------|-------|
| 2+ years delinquent | +4 |
| Amount owed > $5,000 | +3 |
| Amount owed > $10,000 | +5 |
| Owner out-of-state mailing address | +3 |
| Multiple properties delinquent | +2 |
| High equity property | +3 |
| Vacant (cross-reference) | +4 |
| SFR (vs land or commercial) | +2 |

**Score 8+:** Priority — immediate outreach  
**Score 4–7:** Secondary — include in next campaign  
**Score 1–3:** Tertiary — add to long-term list

---

## Output Format

```
📊 TAX DELINQUENCY LEADS — Lubbock County, TX
Pulled: March 20, 2026 | Tax Year: 2023–2024

Total properties found: 847
Filtered (SFR, $2k+ owed): 234

🔥 HIGH PRIORITY (Score 8+): 31 leads
⚠️  MEDIUM (Score 4-7): 89 leads
❄️  LOW (Score 1-3): 114 leads

Sample High-Priority Leads:
1. 4521 Oak Ave | Owner: John Smith (Dallas, TX — out of state)
   Amount Owed: $8,400 | Years Delinquent: 3 | Est. Value: $145k
   
2. 901 Cedar Blvd | Owner: Mary Johnson Estate
   Amount Owed: $12,200 | Years Delinquent: 4 | Est. Value: $198k

Export: ~/tax-delinquent-lubbock-2026-03-20.csv
Next: Run skip trace on 31 high-priority leads
```

---

## CSV Export Columns

```
address, city, state, zip, owner_name, mailing_address, amount_owed, 
tax_year, years_delinquent, account_number, estimated_value, equity_estimate,
delinquency_score, tier, skip_trace_status, notes
```

---

## Integration Map

| Connects To | How |
|-------------|-----|
| Skip Trace Bot (#1) | Feed delinquent list for contact enrichment |
| Lead Data Stack (#9) | Push scored leads to central database |
| ARV Calculator (#12) | Pull ARV on high-priority leads |
| Comp Pull Bot (#11) | Validate property value |
| Campaign mailer tools | Export for direct mail campaign |

---

## Quick Start

```
Marcus, pull tax delinquent leads for Lubbock County, TX. 
Minimum $3,000 owed. Single family only.
```

```
Marcus, I downloaded the Lubbock County delinquent tax roll (lubbock-delinquent-2024.csv). 
Parse it, score the leads, and export the top 50 to ClickUp.
```

---

## Notes

- Texas counties update delinquent rolls monthly/quarterly — scrape timing matters
- Some counties require CAPTCHA bypass or login — manual download may be required
- ATTOM Data and PropStream include delinquency data via API (paid) for bulk nationwide pulls
- Always verify property type before outreach — some "SFR" entries may be commercial
- Tax lien investors may already be working these — move fast on 3+ year delinquencies
