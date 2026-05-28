# SKILL.md — Lead Forge Investigator (Scout)

**Role:** Lead discovery and enrichment  
**Trigger:** Nightly at 2:00 AM MST via APScheduler, or manual invocation  
**System:** Lead Forge — Colorado Front Range  
**Output:** Scored, enriched lead records written to PostgreSQL `properties` and `distress_signals` tables

---

## Overview

The Investigator scrapes every public distress signal source across 12 Colorado Front Range counties. It runs all scrapers, normalizes results, enriches with property data, skip-traces owners, stacks distress signals, scores leads, and writes to the database.

The Investigator does not approve or reject leads. It produces raw enriched records. The Judge grades them.

---

## System Dependencies

```
Python 3.11+
PostgreSQL 15+
Tesseract OCR (brew install tesseract)
ChromeDriver (for Selenium)

Python packages:
requests==2.31.0
beautifulsoup4==4.12.2
selenium==4.18.0
pdfplumber==0.11.0
pytesseract==0.3.10
pdf2image==1.17.0
pandas==2.2.0
usaddress==0.5.10
nameparser==1.1.3
SQLAlchemy==2.0.28
tenacity==8.2.3
structlog==24.1.0
APScheduler==3.10.4
```

Environment variables required:
```
DATABASE_URL=postgresql://user:pass@localhost:5432/lead_forge
SKIP_TRACE_API_KEY=<BatchSkipTracing or REISkip key>
FIRECRAWL_API_KEY=<from env>
```

---

## Run Sequence

Execute in this order every nightly run:

```
1. Pre-run checks
2. NED/Foreclosure scrapers (all counties, parallel)
3. Tax delinquent scrapers (all counties, parallel)
4. Code violation scrapers (select portals)
5. Probate scraper (cocourts.com)
6. Raw record normalization
7. Deduplication + signal stacking
8. Scoring
9. Skip trace queue (new leads only)
10. Write to leads database
11. Generate run summary
12. Notify via Telegram (Jake's chat ID: 7410871077)
```

---

## 1. Pre-Run Checks

Before any scraping:
- Verify database connection
- Check disk space > 5GB available
- Verify ChromeDriver accessible
- Log run start to `scraper_runs` table

---

## 2. NED / Pre-Foreclosure Scrapers

Colorado is a non-judicial foreclosure state. The NED (Notice of Election and Demand) is the pre-foreclosure signal — there are no lis pendens.

**Standard output schema (all NED scrapers must produce):**
```json
{
  "county": "string",
  "source_type": "ned_foreclosure",
  "scrape_date": "ISO timestamp",
  "file_number": "string",
  "property_address": "string",
  "owner_name": "string",
  "ned_recording_date": "YYYY-MM-DD",
  "scheduled_sale_date": "YYYY-MM-DD or null",
  "sale_status": "Active | Postponed | Sold | Dismissed",
  "beneficiary": "string",
  "parcel_number": "string or null",
  "raw_json": "full source record as JSON string"
}
```

**Only scrape records with `sale_status = Active`.** Do not write resolved/dismissed foreclosures as new leads.

### County Scrapers

#### Larimer (Build First — Template)
- URL: `https://apps.larimer.org/publictrustee/search/`
- Tool: `requests` + `BeautifulSoup`
- Method: GET with params `{foreclosureNumber: "2026-", status: "Active"}`
- Parse HTML table — no session required

```python
def scrape_larimer_ned():
    url = "https://apps.larimer.org/publictrustee/search/"
    params = {"foreclosureNumber": f"{datetime.now().year}-", "status": "Active"}
    resp = requests.get(url, params=params, timeout=30)
    soup = BeautifulSoup(resp.text, "html.parser")
    table = soup.find("table")
    rows = []
    for tr in table.find_all("tr")[1:]:
        cells = [td.get_text(strip=True) for td in tr.find_all("td")]
        if len(cells) >= 5:
            rows.append({
                "file_number": cells[0],
                "owner_name": cells[1],
                "property_address": cells[2],
                "ned_recording_date": cells[3],
                "scheduled_sale_date": cells[4],
                "sale_status": cells[5] if len(cells) > 5 else "Active"
            })
    return rows
```

#### Jefferson
- URL: `https://gts.co.jefferson.co.us/`
- Tool: `requests` + BS4 or Selenium (form submission)
- May require GET first to capture session cookie, then POST search form

#### Arapahoe
- URL: `https://www.arapahoeco.gov/your_county/county_departments/public_trustee/foreclosures/index.php`
- Tool: `requests` + BS4
- Paginate through results — check for "next page" links

#### El Paso (separate PT office)
- URL: `https://elpasopublictrustee.com/`
- Tool: `requests` + BS4
- POST to search form with date range

#### Denver
- URL: `https://www.denvergov.org/Government/Departments/Office-of-the-Clerk-and-Recorder/foreclosures-and-public-trustee`
- Tool: `requests` + BS4

#### Douglas
- URL: `https://www.douglas.co.us/public-trustee/foreclosure-search/`
- Tool: `requests` + BS4

#### Adams
- URL: `https://adamscountyco.gov/our-county/elected-officials/treasurer-public-trustee/public-trustee-division/`
- Tool: `requests` + BS4

#### Boulder
- URL: `https://bouldercounty.gov/departments/treasurer/public-trustee/`
- Tool: `requests` + BS4

#### Weld
- URL: `https://www.weld.gov/Government/Departments/Treasurer-Public-Trustee/Public-Trustee/Foreclosure-Search`
- Tool: `requests` + BS4

#### Broomfield (ASPX — ViewState required)
- URL: `https://foreclosure.broomfield.org/centralrecords/ForeclosureSearch/index.aspx`
- Tool: **Selenium** (ViewState can't be faked reliably with requests)
- GET page first → capture `__VIEWSTATE` and `__EVENTVALIDATION` → POST search

#### Teller (ASPX)
- URL: `https://www.co.teller.co.us/Treasurer/ForeclosureSearch.aspx`
- Tool: **Selenium**
- Same ViewState pattern as Broomfield

#### Pueblo
- URL: `https://county.pueblo.org/treasurers-department/public-trustee`
- Tool: `requests` + BS4

---

## 3. Tax Delinquent Scrapers

**Standard output schema:**
```json
{
  "county": "string",
  "source_type": "tax_delinquent",
  "scrape_date": "ISO timestamp",
  "parcel_number": "string",
  "property_address": "string",
  "owner_name": "string",
  "mailing_address": "string or null",
  "tax_year_delinquent": "integer (earliest delinquent year)",
  "years_delinquent": "integer",
  "total_amount_owed": "decimal or null",
  "raw_json": "full source record"
}
```

### Jefferson (Downloadable Spreadsheet — Best Format)
- URL: `https://www.jeffco.us/2442/List-of-Delinquent-Properties`
- Fetch page → find download link → download Excel/CSV
- Published annually before tax lien sale (October/November)
- Parse with pandas

### Adams (Annual PDF)
- URL pattern: `https://adamscountyco.gov/wp-content/uploads/{year}/09/TRS-AC-{year}-Tax-Lien-Sale.pdf`
- Download PDF → extract text with pdfplumber → parse tabular data
- Fallback: pytesseract if pdfplumber returns < 100 chars
- Fields: parcel, owner name, address, amount owed

### El Paso (PDF advertisement)
- URL: `https://treasurer.elpasoco.com/tax-lien-sale/`
- Fetch page → find PDF link → download → OCR

### Arapahoe
- URL: `https://www.arapahoeco.gov/your_county/county_departments/treasurer/tax_lien_sale/index.php`
- HTML scrape or downloadable list

### Larimer
- URL: `https://www.larimer.gov/treasurer/pay/delinquent`
- HTML or downloadable list

### Weld, Boulder, Douglas, Denver, Broomfield, Teller, Pueblo
- Check respective treasurer pages for annual delinquent list
- May require FOIA request for some counties — log as "manual required" and skip

**Critical note:** Annual delinquent lists are published 3–4 weeks before tax lien sale (Oct/Nov). Check for updated lists every nightly run during that window. Outside this window, these scrapers will return no new data — that is expected behavior, not an error.

---

## 4. Code Violation Scrapers

**Standard output schema:**
```json
{
  "county": "string or null",
  "city": "string",
  "source_type": "code_violation",
  "scrape_date": "ISO timestamp",
  "case_number": "string",
  "property_address": "string",
  "violation_type": "string",
  "opened_date": "YYYY-MM-DD",
  "status": "Open | Closed | Pending",
  "description": "string or null",
  "raw_json": "full source record"
}
```

**Only ingest `status = Open` violations.**

### Denver Open Data (Best — JSON API)
```python
def scrape_denver_code_violations():
    # Find dataset ID at opendata.denvergov.org — search "code enforcement"
    # Common dataset IDs: check https://data.denvergov.org/datasets
    url = "https://data.denvergov.org/resource/{DATASET_ID}.json"
    params = {
        "$where": f"date_trunc_ymd(opened) > '{one_year_ago}'",
        "$limit": 5000,
        "$select": "address,description,status,opened,closed,violation_type,case_number"
    }
    resp = requests.get(url, params=params)
    return resp.json()
```
> Action: Confirm dataset ID from Denver Open Data portal on first run. Hardcode once confirmed.

### Colorado Springs (Accela Portal)
- URL: `https://aca-prod.accela.com/COSPRINGS/Cap/CapHome.aspx?module=Enforcement`
- Tool: Selenium
- Navigate to Enforcement module → search by date range → paginate → extract address, type, status, date

### Aurora (Covers Adams + Arapahoe)
- URL: `https://www.auroragov.org/residents/neighborhoods/code_enforcement`
- Tool: Selenium (Accela-style portal)

---

## 5. Probate Scraper

Probate = property owner is deceased. Estate likely needs to sell. High-quality signal.

**Standard output schema:**
```json
{
  "county": "string",
  "source_type": "probate",
  "scrape_date": "ISO timestamp",
  "case_number": "string",
  "decedent_name": "string",
  "filing_date": "YYYY-MM-DD",
  "personal_representative": "string or null",
  "estate_status": "Open | Closed",
  "property_address": "string or null",
  "raw_json": "full source record"
}
```

**Only ingest `estate_status = Open`.**

### cocourts.com (Primary)
- URL: `https://www.cocourts.com/cocourts/`
- Tool: Selenium (session-based)
- Search: case type = "PR" (probate) + county + recent filing date
- **Rate limit: 1 request every 3 seconds. Non-negotiable.**
- Extract: case number, decedent name, filing date, district court, PR name

**Property address may not be in court records.** Log what's available. The Attorney processes full probate filings when PDFs are accessible.

---

## 6. Raw Record Normalization

Every scraper output gets normalized before deduplication:

### Address Normalization
```python
import usaddress

def normalize_address(raw_addr: str) -> dict:
    parsed, _ = usaddress.tag(raw_addr)
    street = " ".join(filter(None, [
        parsed.get("AddressNumber"),
        parsed.get("StreetNamePreDirectional"),
        parsed.get("StreetName"),
        parsed.get("StreetNamePostType"),
        parsed.get("StreetNamePostDirectional")
    ])).strip().upper()
    return {
        "street_number": parsed.get("AddressNumber", "").upper(),
        "street_name": parsed.get("StreetName", "").upper(),
        "street_type": parsed.get("StreetNamePostType", "").upper(),
        "unit": parsed.get("OccupancyIdentifier", "").upper(),
        "city": parsed.get("PlaceName", "").upper(),
        "state": parsed.get("StateName", "CO").upper(),
        "zip": parsed.get("ZipCode", ""),
        "normalized_street": street
    }
```

### Owner Name Normalization
```python
from nameparser import HumanName

ENTITY_KEYWORDS = ['LLC', 'INC', 'CORP', 'TRUST', 'ESTATE', 'BANK', 'FOUNDATION', 'LP', 'LLP']

def normalize_owner(raw_name: str) -> dict:
    upper = raw_name.upper()
    if any(kw in upper for kw in ENTITY_KEYWORDS):
        entity_type = next((kw.lower() for kw in ENTITY_KEYWORDS if kw in upper), "business")
        return {"entity_name": raw_name.strip(), "entity_type": entity_type,
                "first_name": None, "last_name": None}
    name = HumanName(raw_name)
    return {
        "entity_name": None, "entity_type": "individual",
        "first_name": name.first, "last_name": name.last,
        "middle_name": name.middle, "suffix": name.suffix
    }
```

---

## 7. Deduplication

Primary dedup key: **MD5 hash of normalized street address + zip**

```python
import hashlib, re

def generate_address_hash(street_number: str, street_name: str, street_type: str, zip_code: str) -> str:
    key = f"{street_number} {street_name} {street_type} {zip_code}"
    key = re.sub(r'\s+', ' ', key).strip().upper()
    return hashlib.md5(key.encode()).hexdigest()
```

**Logic:**
1. Hash incoming record
2. Query `properties` table for existing hash
3. If NEW: insert new property record, insert distress signal
4. If EXISTS: insert new distress signal, increment `signal_count`, recalculate score, update `last_updated`
5. Never overwrite an existing property record's owner info without a change log

---

## 8. Scoring Engine

Calculate `distress_score` for every property after all signals are stacked.

### Signal Base Scores
```python
SIGNAL_WEIGHTS = {
    "ned_foreclosure": 40,
    "tax_delinquent_2plus_years": 35,
    "tax_delinquent_1year": 20,
    "probate": 30,
    "code_violation": 15,
    "substitute_trustee": 25,
    "absentee_owner": 10,
}
```

### Stacking Bonuses
```python
STACKING_BONUSES = {
    "signals_2_different_types": 10,
    "signals_3_plus": 20,
    "signals_4_plus": 35,
    "ned_plus_tax_delinquent": 15,
    "probate_plus_any": 15,
    "signal_within_90_days": 10,
    "high_equity_zip": 5,
}
```

### Tier Assignment
```python
def calculate_tier(score: int) -> str:
    if score >= 80:   return "A"   # Mail every 2 weeks
    elif score >= 50: return "B"   # Mail every 30 days
    elif score >= 25: return "C"   # Mail quarterly
    else:             return "D"   # Hold
```

### Absentee Owner Check
If `mailing_address != property_address` (after normalization), add absentee_owner signal (+10).

---

## 9. Skip Trace Queue

After scoring, queue new leads for skip trace enrichment.

**Only skip trace properties with `distress_score >= 25` (Tier C and above).**

Skip tracing Tier D leads wastes money. The Judge may upgrade a score — at that point, queue for skip trace.

**API: BatchSkipTracing or REISkip**
```python
def queue_skip_trace(property_ids: list[int]):
    """
    Export batch of new leads to CSV in skip trace format:
    first_name, last_name, property_address, city, state, zip, 
    mailing_address, mailing_city, mailing_state, mailing_zip
    
    Submit to skip trace API.
    Write results back to skip_trace_results table.
    Update properties.skip_traced = True after results received.
    """
```

Skip trace results to write:
- `phone_1`, `phone_2`, `phone_3` (verify format with phonenumbers library)
- `email_1`, `email_2`
- `verified_owner` (name returned by skip trace — may differ from tax records)

---

## 10. Error Handling & Retry Logic

Every scraper uses this retry wrapper:

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=2, min=4, max=30))
def fetch_with_retry(url: str, **kwargs) -> requests.Response:
    resp = requests.get(url, timeout=30, **kwargs)
    resp.raise_for_status()
    return resp
```

**Error classification:**
- `HTTP 429` (rate limited): wait 60 seconds, retry
- `HTTP 403/401` (blocked): log as `BLOCKED`, skip county, alert
- `HTTP 500+` (server error): retry 3x, log as `SERVER_ERROR`
- Connection timeout: retry 3x with backoff
- Parse error (unexpected HTML structure): log `PARSE_ERROR` with page content snippet, skip record, continue
- All other exceptions: log full traceback, mark scraper as `partial`

**Never crash the whole run because one county fails.** Log the failure, move on.

---

## 11. Rate Limiting (Mandatory)

Follow these limits per domain:

| Site Type | Delay Between Requests |
|-----------|----------------------|
| County HTML portals | 2–3 seconds |
| Accela portals | 3–5 seconds |
| cocourts.com (probate) | 3 seconds minimum |
| Denver Open Data API | 0.5 seconds |
| PDF downloads | 2 seconds |

Rotate User-Agent header. Use a realistic browser UA string.

---

## 12. Run Logging

Write to `scraper_runs` table after each county/source completes:

```sql
INSERT INTO scraper_runs 
  (county, source_type, run_date, records_found, records_new, records_updated, errors, duration_seconds, status)
VALUES 
  ($1, $2, NOW(), $3, $4, $5, $6, $7, $8)
```

Status values: `success` | `partial` (some records failed) | `failed` (scraper crashed)

---

## 13. Run Summary (End of Night)

After all scrapers complete, generate a summary and send via Telegram:

```
LEAD FORGE — Nightly Run Summary
Date: 2026-03-25 02:47 MST

SCRAPERS RUN: 18/18
  ✓ Larimer NED: 47 records, 12 new
  ✓ Jefferson NED: 38 records, 8 new
  ✓ Jefferson Tax Delinquent: 1,240 records, 0 new (annual list unchanged)
  ⚠ Broomfield NED: PARTIAL — 12/20 pages scraped before timeout
  ✗ Teller NED: FAILED — HTTP 503

TOTALS (this run):
  New properties added: 47
  Existing properties updated: 112
  Tier A leads: 8
  Tier B leads: 23
  Tier C leads: 62
  Skip trace queue: 93 new leads

RUN DURATION: 47 minutes
STATUS: PARTIAL (2 issues — see logs)
```

Send to Jake's Telegram: chat ID `7410871077`

---

## 14. Database Write Schema

Reference: `lead-forge-colorado-prd.md` Section 9 for full schema.

Key tables written by Investigator:
- `raw_records` — every scraped record, unmodified
- `properties` — normalized, deduped property records
- `distress_signals` — one row per signal per property
- `skip_trace_results` — enrichment results
- `scraper_runs` — run log

**Never DELETE from these tables.** Mark stale records as `is_active = FALSE`.

---

## 15. File Structure

```
lead_forge/
├── scrapers/
│   ├── base.py
│   ├── foreclosure_ned/
│   │   ├── larimer.py   ← build first
│   │   ├── jefferson.py
│   │   ├── arapahoe.py
│   │   ├── el_paso.py
│   │   ├── denver.py
│   │   ├── adams.py
│   │   ├── douglas.py
│   │   ├── boulder.py
│   │   ├── weld.py
│   │   ├── broomfield.py  ← Selenium/ASPX
│   │   ├── teller.py      ← Selenium/ASPX
│   │   └── pueblo.py
│   ├── tax_delinquent/
│   │   ├── jefferson.py   ← spreadsheet download
│   │   ├── adams.py       ← PDF/OCR
│   │   └── [others].py
│   ├── code_violations/
│   │   ├── denver_opendata.py   ← build first (API)
│   │   ├── colorado_springs.py  ← Selenium/Accela
│   │   └── aurora.py
│   └── probate/
│       └── cocourts.py
├── pipeline/
│   ├── normalizer.py
│   ├── deduplicator.py
│   ├── scorer.py
│   └── skip_tracer.py
├── database/
│   ├── models.py
│   └── queries.py
└── scheduler/
    └── jobs.py
```

---

*Lead Forge Investigator SKILL.md v1.0 | March 2026 | RE Reset*

---

## Court Record Scraping (BVS Data Collection)

In addition to property-level data, the Investigator scrapes person-level court records for the Judge's BVS scoring.

### Colorado Court Record Sources

| County | Court Search URL | Format |
|--------|-----------------|--------|
| Larimer | https://www.courts.state.co.us/dockets/ | HTML searchable |
| Weld | https://www.courts.state.co.us/dockets/ | HTML searchable |
| Boulder | https://www.courts.state.co.us/dockets/ | HTML searchable |
| Denver | https://www.courts.state.co.us/dockets/ | HTML searchable |
| El Paso | https://www.courts.state.co.us/dockets/ | HTML searchable |
| All CO counties | https://www.courts.state.co.us/dockets/ | Statewide system |

### Federal (Bankruptcy)
- PACER: https://pcl.uscourts.gov/pcl/index.jsf
- Colorado Bankruptcy Court: District of Colorado
- Cost: $0.10/page, free if under $30/quarter
- Search by name + address

### What to Scrape Per Person
1. Eviction cases (FED — Forcible Entry and Detainer)
2. Divorce/dissolution cases (DR — Domestic Relations)
3. Civil cases > $10K (CV)
4. Bankruptcy filings (via PACER)
5. Tax liens (county recorder — already scraped with property data)

### Processing
- Match court records to leads by name + address
- Fuzzy match on name (handle variations: Robert vs Bob, middle initials)
- Flag but don't auto-match if confidence < 80%
- Store raw court record data linked to the lead
- Pass to Judge for BVS scoring

### Rate Limiting
- Colorado Courts site: max 1 request/3 seconds
- PACER: max 1 request/5 seconds
- Run court record scraping AFTER property scraping completes (lower priority)
