# Permit Activity Monitor — Skill #22

## Description
Watch building permit filings in target neighborhoods to spot renovation activity, development trends, and competitor rehabs before they hit the market. Permits are a leading indicator — they show where investors are actively working weeks before properties relist.

## When to Use
- You want early warning of a competitor's rehab activity
- Evaluating a neighborhood's development trajectory
- Checking if a property you're considering has open permits (title/due diligence)
- Identifying value-add opportunities (properties with no recent permits = deferred maintenance)

## Inputs
- Target address, zip code, or neighborhood
- Permit type filter (all / residential / commercial / major renovations only)
- Date range (last 30 / 90 / 180 days)
- Optional: minimum permit valuation to filter out small jobs

## Outputs
- List of permits filed for target properties/area
- Permit type, value, contractor, date filed, date issued, status
- Flag: active investor rehabs (permits filed within 60 days of purchase)
- Neighborhood development score (high/medium/low based on permit volume trend)
- Open/expired permits on a specific property (due diligence use case)

## Steps

### Step 1 — Access County Permit Portal
Most counties have online permit databases. Access points:
- **OpenGov/Accela portals** (common in most US counties)
- **PermitPulse** (aggregated permit data, paid)
- **BuildZoom** (contractor + permit data, some free)
- **County-specific portals**: Google "[COUNTY NAME] building permits online"

Common permit portal URL patterns:
- `permits.[county].gov`
- `[county].permitportal.com`
- `etrakit.[city].org`

### Step 2 — Search for Permits
**By Address (Due Diligence):**
```
Look up all building permits for [ADDRESS] in [COUNTY/CITY]. Return:
- All active permits (open, not finaled)
- Any unpulled or expired permits
- Year of most recent major renovation permits
- Any permits for unpermitted work (flag these — liability risk)
```

**By Area (Market Intelligence):**
```
Pull all residential building permits filed in [ZIP CODE / NEIGHBORHOOD] in the last [TIMEFRAME]. 
Filter for: permit value > $[THRESHOLD], permit type = renovation/remodel/addition.
Return: address, owner, contractor, permit type, value, date filed, status.
```

### Step 3 — Identify Investor Rehab Activity
Cross-reference permits with recent cash purchases (from Competitor Flip Tracker):
- Match permit addresses to recent cash buyer purchase addresses
- Time lag analysis: permits filed 0-60 days after purchase = active investor flip
- High permit value ($30K+) on recently purchased property = major rehab underway

Prompt:
```
From this list of properties with recent permits [LIST], cross-reference with recent cash 
purchases in the same area. Flag any properties where:
1. Permit was filed within 60 days of a cash purchase
2. Permit value exceeds $25,000
3. The buyer is an LLC (not owner-occupied)
These are active investor flips.
```

### Step 4 — Neighborhood Development Scoring
Aggregate permit data to score neighborhood trajectory:
- **Rising**: Permit volume up 20%+ vs. prior year, avg permit value increasing
- **Stable**: Consistent permit volume, maintenance-level work
- **Declining**: Permit volume down, few renovation permits, mostly small repairs

Output:
```
NEIGHBORHOOD PERMIT ANALYSIS — [AREA] — Last 90 Days

Total Permits Filed:    XX
Renovation Permits:     XX  (avg value: $XX,XXX)
New Construction:       XX
Small Repairs (<$5K):   XX

ACTIVE INVESTOR REHABS:    X properties
TOP CONTRACTOR:            [NAME] (X active jobs)

DEVELOPMENT TRAJECTORY:    RISING / STABLE / DECLINING
SIGNAL:                    [Plain-English interpretation]
```

### Step 5 — Due Diligence Check (Single Property)
Before closing on any property, run this check:
```
Pull all permit history for [ADDRESS]. I need to know:
1. Are there any OPEN permits (not finaled)? Open permits = title risk.
2. Are there any EXPIRED permits (work started, never completed/inspected)?
3. When was the last major renovation (electrical, plumbing, HVAC permit)?
4. Any red flags (permits for work that was later done without permit, stop-work orders)?

Flag anything that could affect title transfer or require remediation before closing.
```

## Scripts

### `scripts/permit-lookup.py`
```python
#!/usr/bin/env python3
"""
Permit Activity Monitor — Lookup Script
Queries BuildZoom API for permit data by address or zip.
Requires: BUILDZOOM_API_KEY env var (or use county-specific scraper)
"""
import os
import json
import requests
from typing import Optional

BUILDZOOM_KEY = os.environ.get('BUILDZOOM_API_KEY', '')

def lookup_permits_by_address(address: str, city: str, state: str) -> dict:
    """Look up permit history for a specific address via BuildZoom."""
    url = f"https://www.buildzoom.com/api/permits"
    params = {
        'address': address,
        'city': city,
        'state': state,
        'api_key': BUILDZOOM_KEY
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    return {}

def flag_open_permits(permits: list) -> list:
    """Flag permits that are open/not finaled — title risk."""
    open_statuses = ['issued', 'active', 'in review', 'pending', 'open']
    return [p for p in permits if p.get('status', '').lower() in open_statuses]

def flag_investor_permits(permits: list, purchase_date: str, 
                           threshold_days: int = 60, min_value: int = 25000) -> list:
    """
    Flag permits that indicate investor rehab activity.
    Criteria: Filed within threshold_days of purchase, value > min_value.
    """
    from datetime import datetime, timedelta
    
    try:
        purchase_dt = datetime.strptime(purchase_date, '%Y-%m-%d')
    except ValueError:
        return []
    
    cutoff = purchase_dt + timedelta(days=threshold_days)
    investor_permits = []
    
    for permit in permits:
        filed_date = permit.get('filed_date', '')
        value = permit.get('value', 0) or 0
        
        try:
            filed_dt = datetime.strptime(filed_date, '%Y-%m-%d')
            if filed_dt <= cutoff and value >= min_value:
                investor_permits.append(permit)
        except ValueError:
            continue
    
    return investor_permits

def format_due_diligence_report(address: str, permits: list) -> str:
    """Format permit data as due diligence summary."""
    open_permits = flag_open_permits(permits)
    
    risk_level = "LOW"
    if len(open_permits) > 0:
        risk_level = "HIGH — OPEN PERMITS FOUND"
    
    report = f"""
PERMIT DUE DILIGENCE — {address}
{'='*50}
Total Permits on Record:  {len(permits)}
Open/Active Permits:      {len(open_permits)}  ← Title Risk!
RISK LEVEL:               {risk_level}

"""
    if open_permits:
        report += "OPEN PERMITS (action required before closing):\n"
        for p in open_permits:
            report += f"  - {p.get('permit_type', 'Unknown')} | Filed: {p.get('filed_date', 'N/A')} | Value: ${p.get('value', 0):,}\n"
    
    if permits:
        report += "\nFULL PERMIT HISTORY:\n"
        for p in sorted(permits, key=lambda x: x.get('filed_date', ''), reverse=True)[:10]:
            status_flag = " ⚠️ OPEN" if p in open_permits else ""
            report += f"  {p.get('filed_date', 'N/A')}: {p.get('permit_type', 'Unknown')} — ${p.get('value', 0):,} [{p.get('status', 'unknown')}]{status_flag}\n"
    
    return report

if __name__ == '__main__':
    import sys
    if len(sys.argv) >= 4:
        address, city, state = sys.argv[1], sys.argv[2], sys.argv[3]
        data = lookup_permits_by_address(address, city, state)
        permits = data.get('permits', [])
        print(format_due_diligence_report(f"{address}, {city}, {state}", permits))
    else:
        print("Usage: permit-lookup.py <address> <city> <state>")
        print("Example: permit-lookup.py '123 Main St' Atlanta GA")
```

## Example Prompts

**Due Diligence Check:**
```
Before I close on [ADDRESS], run a permit check. I need to know if there are any open permits, 
expired permits, or unpermitted work that could affect title. Also tell me the last time this 
property had major work done (electrical, plumbing, HVAC, roof) based on permit history.
```

**Neighborhood Development Check:**
```
Pull all renovation permits over $20,000 filed in [ZIP CODE / NEIGHBORHOOD] in the last 6 months. 
Are permits trending up or down vs. last year? Who are the most active contractors? 
Is this neighborhood seeing increasing investment activity? Give me a 1-paragraph neighborhood 
development assessment.
```

**Competitor Rehab Alert:**
```
I know [INVESTOR/LLC] recently bought [ADDRESS]. Have they pulled any permits? 
What type of work are they doing and what's the estimated permit value? 
This tells me how deep the rehab is and roughly what they expect to spend.
```

## County Permit Portal Directory
Common access methods by region:
- **Georgia**: Most counties use `permits.accela.com/[COUNTY]` or county GIS portals
- **Texas**: City-level portals, often at `devservices.[city].gov`
- **Florida**: `myfloridalicense.com` for contractors, county-level for permits
- **California**: `aca.[county].govermmax.com` pattern
- **General**: `[city/county name] building permit search` → look for "e-Permits" or "Online Permitting"

## Related Skills
- #20 Competitor Flip Tracker — see who bought before permit was filed
- #21 Market Trend Analyzer — broader development context
- #48 Scope of Work Generator — use permit data to estimate rehab scope
