# Competitor Flip Tracker — Skill #20

## Description
Monitor local flippers' activity — purchases, active permits, and recent sales — to identify who's buying in your market, what they're paying, and where the action is. Gives investors a competitive intelligence edge for pricing, market timing, and deal sourcing.

## When to Use
- You want to know who the active investors are in a target zip code
- You need to benchmark your offers against what competitors are paying
- You're building a market intelligence report for a client or demo (Brookhaven portal)
- You want to spot where competitors are buying before inventory hits the market

## Inputs
- Target market (city, zip code, or county)
- Date range (e.g., last 90 days, last 6 months)
- Property type filter (SFR, MFR, mixed)
- Optional: investor name or LLC to track specifically

## Outputs
- List of recent cash/investor purchases with buyer names/LLCs
- Purchase price, ARV estimate, flip timeline (purchase → relist/sale)
- Profit spread estimates where resale data is available
- Map-ready address list for heatmap visualization
- Summary report: top active buyers, average buy price, average spread

## Steps

### Step 1 — Pull Recent Cash Sales Data
Use public county recorder / MLS data sources:
- **PropStream** (recommended): Filter by cash transactions, investor-type buyers, non-owner-occupied
- **ATTOM Data** API: `/property/saleshistory` with `saleTransType=CashSale`
- **County Assessor/Recorder** websites: Search by grantor/grantee for LLC names
- **Zillow/Redfin** sold data: Filter by sold price, no mortgage contingency

Prompt to use:
```
I need to identify active house flippers in [MARKET]. Pull all cash purchases in the last [TIMEFRAME] 
for [PROPERTY TYPE] properties priced between $[MIN] and $[MAX]. Return: buyer name/entity, 
address, purchase price, purchase date. Flag any buyers who appear more than 2x (likely active investors).
```

### Step 2 — Enrich with Permit Data
Cross-reference purchases with building permit activity:
- Search county permit portal for the purchased addresses
- Look for permits filed within 30-90 days of purchase (renovation signal)
- Flag properties with multiple trade permits (GC, electrical, plumbing) = active rehab

Prompt:
```
For this list of investor-purchased properties [LIST], check which ones have active building permits 
filed since purchase. Return: address, permit type, permit date, estimated value. 
This tells us which are being actively rehabbed vs. held.
```

### Step 3 — Track Resales (Flip Completion)
For completed flips, pull resale data:
- Match original purchase address to recent MLS listings/sales
- Calculate: flip timeline (days from purchase to relist), gross spread (resale minus purchase)
- Estimate net profit (subtract ~15% for rehab/holding/selling costs from gross spread)

Prompt:
```
For these investor purchases [LIST], check if any have been relisted or sold within [TIMEFRAME]. 
Calculate: days to relist, list price, sale price (if closed), gross spread. 
Flag any that sold above list price — those are hot properties in underpriced pockets.
```

### Step 4 — Identify Top Competitors
Rank active investors by:
1. Volume (most purchases in period)
2. Speed (fastest flip timelines)
3. Spread (highest profit margins)
4. Zip code concentration (where they're focused)

Output format:
```
COMPETITOR SUMMARY — [MARKET] — Last [TIMEFRAME]

TOP ACTIVE BUYERS:
1. [Entity Name] — X purchases, avg buy: $XXX,XXX, avg spread: $XX,XXX
2. [Entity Name] — X purchases, avg buy: $XXX,XXX, avg spread: $XX,XXX

HOT ZIP CODES (by investor activity):
- XXXXX: X flips, avg spread: $XX,XXX
- XXXXX: X flips, avg spread: $XX,XXX

MARKET SIGNALS:
- Average days on market for flipped properties: X days
- Average rehab timeline: X days
- Months of inventory for rehabbed SFRs: X.X months
```

### Step 5 — Build the Heatmap Feed
Export a CSV for mapping:
```csv
address,lat,lng,buyer,purchase_price,purchase_date,permit_status,resale_price
```
Use Google Maps, Datawrapper, or Mapbox to visualize investor activity concentration.

## Scripts

### `scripts/competitor-data-pull.py`
```python
#!/usr/bin/env python3
"""
Competitor Flip Tracker — Data Pull Script
Pulls cash sales from ATTOM API and formats for analysis.
Requires: ATTOM_API_KEY env var
"""
import os
import json
import requests
import csv
from datetime import datetime, timedelta

ATTOM_API_KEY = os.environ.get('ATTOM_API_KEY', '')
ATTOM_BASE = 'https://api.gateway.attomdata.com/propertyapi/v1.0.0'

def pull_cash_sales(zip_code: str, days_back: int = 90) -> list:
    """Pull recent cash sales from ATTOM for a given zip."""
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=days_back)).strftime('%Y-%m-%d')
    
    headers = {'apikey': ATTOM_API_KEY, 'Accept': 'application/json'}
    params = {
        'postalcode': zip_code,
        'startsalesearchdate': start_date,
        'endsalesearchdate': end_date,
        'salestransactiontype': 'resale',
        'pagesize': 100
    }
    
    response = requests.get(f'{ATTOM_BASE}/sale/snapshot', headers=headers, params=params)
    if response.status_code == 200:
        return response.json().get('property', [])
    return []

def identify_investors(sales: list, min_purchases: int = 2) -> dict:
    """Flag buyers with multiple purchases (likely investors)."""
    buyer_counts = {}
    for sale in sales:
        buyer = sale.get('sale', {}).get('sellerName1', 'UNKNOWN')
        if buyer not in buyer_counts:
            buyer_counts[buyer] = []
        buyer_counts[buyer].append(sale)
    
    # Return buyers with min_purchases or more
    return {buyer: sales for buyer, sales in buyer_counts.items() 
            if len(sales) >= min_purchases}

def export_to_csv(investors: dict, output_file: str = 'competitor_flips.csv'):
    """Export investor activity to CSV for mapping."""
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['buyer', 'address', 'purchase_price', 'purchase_date', 'zip'])
        for buyer, purchases in investors.items():
            for p in purchases:
                addr = p.get('address', {})
                sale = p.get('sale', {})
                writer.writerow([
                    buyer,
                    f"{addr.get('line1', '')} {addr.get('city', '')} {addr.get('state', '')}",
                    sale.get('amount', {}).get('saleamt', 0),
                    sale.get('salesearchdate', ''),
                    addr.get('postal1', '')
                ])
    print(f"Exported to {output_file}")

if __name__ == '__main__':
    import sys
    zip_code = sys.argv[1] if len(sys.argv) > 1 else '30303'
    days_back = int(sys.argv[2]) if len(sys.argv) > 2 else 90
    
    print(f"Pulling cash sales for {zip_code}, last {days_back} days...")
    sales = pull_cash_sales(zip_code, days_back)
    investors = identify_investors(sales)
    
    print(f"Found {len(investors)} active investors out of {len(sales)} total sales")
    for investor, purchases in sorted(investors.items(), key=lambda x: len(x[1]), reverse=True)[:10]:
        print(f"  {investor}: {len(purchases)} purchases")
    
    export_to_csv(investors)
```

### `scripts/flip-spread-calculator.py`
```python
#!/usr/bin/env python3
"""
Flip Spread Calculator
Estimates gross and net profit margins for identified flips.
"""

def calculate_flip_metrics(purchase_price: float, resale_price: float, 
                             rehab_estimate: float = None) -> dict:
    """Calculate flip profitability metrics."""
    gross_spread = resale_price - purchase_price
    
    # Default rehab estimate: 15% of purchase price if not provided
    if rehab_estimate is None:
        rehab_estimate = purchase_price * 0.15
    
    # Holding/selling costs: ~8% of resale (agent commissions, closing, carrying)
    holding_selling = resale_price * 0.08
    
    net_profit = gross_spread - rehab_estimate - holding_selling
    roi = (net_profit / (purchase_price + rehab_estimate)) * 100
    
    return {
        'purchase_price': purchase_price,
        'resale_price': resale_price,
        'gross_spread': gross_spread,
        'rehab_estimate': rehab_estimate,
        'holding_selling_costs': holding_selling,
        'net_profit': net_profit,
        'roi_percent': round(roi, 1),
        'gross_margin_percent': round((gross_spread / resale_price) * 100, 1)
    }

def format_flip_report(metrics: dict) -> str:
    """Format flip metrics as readable report."""
    return f"""
FLIP ANALYSIS:
  Purchase Price:     ${metrics['purchase_price']:>10,.0f}
  + Rehab Estimate:   ${metrics['rehab_estimate']:>10,.0f}
  Total In:          ${metrics['purchase_price'] + metrics['rehab_estimate']:>10,.0f}
  
  Resale Price:       ${metrics['resale_price']:>10,.0f}
  - Gross Spread:     ${metrics['gross_spread']:>10,.0f}
  - Holding/Selling:  ${metrics['holding_selling_costs']:>10,.0f}
  
  NET PROFIT:         ${metrics['net_profit']:>10,.0f}
  ROI:                {metrics['roi_percent']:>9.1f}%
  Gross Margin:       {metrics['gross_margin_percent']:>9.1f}%
"""

if __name__ == '__main__':
    # Example
    metrics = calculate_flip_metrics(175000, 295000, 45000)
    print(format_flip_report(metrics))
```

## Example Prompts

**Quick Market Scan:**
```
I'm analyzing the [ZIP CODE] market in [CITY]. Using PropStream/county records, pull all cash 
purchases of SFR properties between $[MIN]-$[MAX] in the last 90 days. I want to know: 
who's buying, what they're paying, and whether they've relisted yet. Flag anyone buying 2+ properties.
```

**Competitor Deep Dive:**
```
I want to track a specific investor: [NAME/LLC]. Pull all their real estate transactions 
in [COUNTY] over the last 12 months. Show me: every property purchased, what they paid, 
permit activity, and any resales. Calculate their average profit per flip.
```

**Market Intelligence Summary for Demo:**
```
Generate a Competitor Intelligence Summary for the [MARKET] market. Format it as a professional 
report showing: top 5 active buyers, average flip spread, hottest zip codes by investor activity, 
and market velocity (avg days from purchase to flip). Make it look like a data dashboard output.
```

## Integration Notes
- **Data Sources**: PropStream (best for residential), ATTOM API (programmatic), County Recorder (free, manual)
- **Mapping**: Export to CSV → import to Google My Maps or Mapbox GL JS for heatmap
- **Automation**: Can be scheduled via cron to pull weekly and post to Notion/Slack
- **Portal Integration**: Output JSON feed compatible with Brookhaven dashboard card format

## Related Skills
- #12 ARV Calculator — estimate resale values for competitor properties
- #21 Market Trend Analyzer — broader market context for competitor data
- #22 Permit Activity Monitor — enrich competitor data with rehab signals
