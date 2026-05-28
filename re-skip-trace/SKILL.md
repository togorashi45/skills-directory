# Skip Trace Bot

**Skill ID:** skip-trace-bot  
**Version:** 1.0  
**Category:** Lead Gen  
**RE Reset Skill #1**

## Description

Automate bulk skip tracing to find phone numbers and emails for real estate leads from address or name lists. Connects to BatchSkipTracing, REISkip, or similar APIs. Outputs enriched contact lists ready for outreach.

**Use when:** You have a list of property addresses or owner names and need contact info.  
**Triggers on:** "skip trace these leads", "find contact info for", "batch skip trace", "run skip trace on this list"

---

## Inputs

| Input | Format | Required |
|-------|--------|----------|
| Lead list | CSV with columns: `address`, `city`, `state`, `zip`, `owner_name` | Yes |
| API service | BatchSkipTracing / REISkip / PropStream (default: BatchSkipTracing) | Optional |
| Output format | CSV / JSON (default: CSV) | Optional |

**CSV Example:**
```
address,city,state,zip,owner_name
123 Main St,Denver,CO,80202,John Smith
456 Oak Ave,Aurora,CO,80010,Mary Johnson
```

---

## Outputs

- Enriched CSV with: `phone_1`, `phone_2`, `phone_3`, `email_1`, `email_2`, `confidence_score`, `do_not_call`
- Summary report: total records, match rate, high-confidence leads
- Filtered list: only high-confidence matches (confidence ≥ 70)

---

## Steps

### Step 1 — Prepare the Lead List

**Prompt Marcus:**
> "Clean and deduplicate my lead list. Remove entries with missing addresses. Standardize state abbreviations. Flag any addresses that look like PO boxes or commercial properties."

**Script: `scripts/prep_leads.py`**
```python
import csv, re, sys

def prep_leads(input_file, output_file):
    """Clean and standardize lead list for skip tracing."""
    seen = set()
    clean_rows = []
    
    with open(input_file) as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Deduplicate on address
            key = f"{row.get('address','').strip().lower()}_{row.get('zip','').strip()}"
            if key in seen:
                continue
            seen.add(key)
            
            # Skip PO boxes
            addr = row.get('address', '')
            if re.search(r'\bP\.?O\.?\s*BOX\b', addr, re.IGNORECASE):
                continue
            
            # Standardize state
            row['state'] = row.get('state', '').upper().strip()
            clean_rows.append(row)
    
    if clean_rows:
        with open(output_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=clean_rows[0].keys())
            writer.writeheader()
            writer.writerows(clean_rows)
    
    print(f"Input: {len(clean_rows) + len(seen) - len(clean_rows)} rows → Output: {len(clean_rows)} clean rows")

if __name__ == '__main__':
    prep_leads(sys.argv[1], sys.argv[2])
```

**Usage:** `python3 scripts/prep_leads.py leads_raw.csv leads_clean.csv`

---

### Step 2 — Run Skip Trace via API

#### Option A: BatchSkipTracing API

**Endpoint:** `POST https://api.batchskiptracing.com/api/batch`  
**Auth:** API key in header `x-api-key`

**Prompt Marcus:**
> "Submit my clean lead list to BatchSkipTracing. Process in batches of 100. Track costs (typically $0.12-0.18/record). Return the enriched results."

**Script: `scripts/skip_trace_batch.py`**
```python
import csv, json, requests, time, os, sys

BST_API_KEY = os.environ.get('BATCH_SKIP_TRACING_KEY', '')
BST_BASE = 'https://api.batchskiptracing.com/api'

def submit_batch(records):
    """Submit a batch of records to BatchSkipTracing."""
    payload = {
        "list": [
            {
                "propertyAddress": r.get('address', ''),
                "propertyCity": r.get('city', ''),
                "propertyState": r.get('state', ''),
                "propertyZip": r.get('zip', ''),
                "firstName": r.get('owner_name', '').split()[0] if r.get('owner_name') else '',
                "lastName": ' '.join(r.get('owner_name', '').split()[1:]) if r.get('owner_name') else ''
            }
            for r in records
        ]
    }
    resp = requests.post(
        f'{BST_BASE}/batch',
        headers={'x-api-key': BST_API_KEY, 'Content-Type': 'application/json'},
        json=payload
    )
    resp.raise_for_status()
    return resp.json()

def run_skip_trace(input_file, output_file, batch_size=100):
    with open(input_file) as f:
        rows = list(csv.DictReader(f))
    
    all_results = []
    for i in range(0, len(rows), batch_size):
        batch = rows[i:i+batch_size]
        print(f"Processing batch {i//batch_size + 1} ({len(batch)} records)...")
        result = submit_batch(batch)
        all_results.extend(result.get('results', []))
        time.sleep(1)  # Rate limit courtesy
    
    # Write enriched output
    with open(output_file, 'w', newline='') as f:
        if all_results:
            writer = csv.DictWriter(f, fieldnames=all_results[0].keys())
            writer.writeheader()
            writer.writerows(all_results)
    
    print(f"Done. {len(all_results)} records enriched → {output_file}")

if __name__ == '__main__':
    run_skip_trace(sys.argv[1], sys.argv[2])
```

**Usage:** `BATCH_SKIP_TRACING_KEY=your_key python3 scripts/skip_trace_batch.py leads_clean.csv leads_enriched.csv`

#### Option B: REISkip API

Similar pattern. Endpoint: `POST https://app.reiskip.com/api/v1/skip-trace`  
Auth: Bearer token. Refer to REISkip docs for exact field mapping.

---

### Step 3 — Filter and Score Results

**Prompt Marcus:**
> "Filter the enriched results. Keep only records with at least one phone number. Score confidence: HIGH (score ≥ 70, has phone + email), MEDIUM (has phone, no email), LOW (has email only). Sort by confidence descending."

**Script: `scripts/filter_results.py`**
```python
import csv, sys

def score_record(row):
    score = 0
    if row.get('phone_1'): score += 40
    if row.get('phone_2'): score += 10
    if row.get('email_1'): score += 30
    if row.get('email_2'): score += 10
    # Penalize DNC
    if row.get('do_not_call', '').lower() == 'true': score -= 20
    return score

def filter_results(input_file, output_file, min_score=30):
    with open(input_file) as f:
        rows = list(csv.DictReader(f))
    
    scored = [(score_record(r), r) for r in rows]
    filtered = [(s, r) for s, r in scored if s >= min_score and r.get('phone_1')]
    filtered.sort(key=lambda x: x[0], reverse=True)
    
    high = sum(1 for s, _ in filtered if s >= 70)
    med = sum(1 for s, _ in filtered if 40 <= s < 70)
    low = sum(1 for s, _ in filtered if s < 40)
    
    print(f"Results: {len(filtered)} actionable leads")
    print(f"  HIGH confidence: {high}")
    print(f"  MEDIUM confidence: {med}")
    print(f"  LOW confidence: {low}")
    
    with open(output_file, 'w', newline='') as f:
        if filtered:
            fieldnames = list(filtered[0][1].keys()) + ['confidence_score']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for score, row in filtered:
                row['confidence_score'] = score
                writer.writerow(row)

if __name__ == '__main__':
    filter_results(sys.argv[1], sys.argv[2])
```

**Usage:** `python3 scripts/filter_results.py leads_enriched.csv leads_final.csv`

---

### Step 4 — Output Formatter

**Prompt Marcus:**
> "Format the final leads for CRM import. Include: owner name, property address, best phone number, email, confidence score. Export as CSV ready for GHL / FollowUp Boss / Podio import."

**Script: `scripts/format_for_crm.py`**
```python
import csv, sys

CRM_FIELDS = ['owner_name', 'address', 'city', 'state', 'zip', 
              'best_phone', 'best_email', 'confidence_score', 'source']

def format_for_crm(input_file, output_file):
    with open(input_file) as f:
        rows = list(csv.DictReader(f))
    
    with open(output_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=CRM_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({
                'owner_name': row.get('owner_name', ''),
                'address': row.get('address', ''),
                'city': row.get('city', ''),
                'state': row.get('state', ''),
                'zip': row.get('zip', ''),
                'best_phone': row.get('phone_1', ''),
                'best_email': row.get('email_1', ''),
                'confidence_score': row.get('confidence_score', ''),
                'source': 'BatchSkipTracing'
            })
    print(f"CRM-ready export: {output_file}")

if __name__ == '__main__':
    format_for_crm(sys.argv[1], sys.argv[2])
```

---

## Example Prompts

**Basic run:**
> "Skip trace this list of 200 addresses. Use BatchSkipTracing. Give me only high-confidence contacts."

**With filtering:**
> "I have a list of pre-foreclosures. Run skip trace, filter out DNC numbers, give me the top 50 sorted by confidence."

**Cost estimate:**
> "How much will it cost to skip trace 500 records on BatchSkipTracing?"
> *Answer: ~$60-90 at $0.12-0.18/record*

---

## API Options & Pricing (as of 2026)

| Service | Cost/Record | Batch Size | Notes |
|---------|-------------|------------|-------|
| BatchSkipTracing | $0.12-0.18 | Up to 1,000 | High match rates |
| REISkip | $0.10-0.15 | Up to 500 | Good for wholesalers |
| PropStream | Bundled | Varies | If already subscribed |
| IDI Data | $0.08-0.12 | Up to 5,000 | Best for large volumes |

---

## CRM Push (ClickUp) — from skip-trace-enricher

After enrichment, create ClickUp task for each lead:
```bash
curl -X POST "https://api.clickup.com/api/v2/list/{list_id}/task" \
  -H "Authorization: [YOUR_CLICKUP_API_TOKEN]" \
  -H "Content-Type: application/json" \
  -d '{"name": "Lead: [Owner] — [Address]", "description": "[enriched data]"}'
```

**Confidence threshold:** Only flag contacts with >60% confidence as "primary."
**Cost tracking:** Log credits used per run to `logs/skip-trace-usage.json`.
**TCPA compliance:** Always honor opt-outs, don't call numbers on DNC registry.
**Batch size:** Keep under 100/request to avoid rate limits.

## Tips

- Always clean and dedup before submitting (saves money)
- Run distressed lists first — higher motivation = higher ROI per trace
- DNC scrub after skip trace before dialing (legal requirement)
- Refresh old leads every 90 days — phone numbers change
- Combine with **Lead Auto-Qualifier (#4)** to prioritize outreach

---

## Full Workflow

```
leads_raw.csv → prep_leads.py → leads_clean.csv → skip_trace_batch.py → leads_enriched.csv → filter_results.py → leads_final.csv → format_for_crm.py → crm_import.csv
```
