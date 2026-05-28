# Days on Market Tracker — Skill #22

## Description
Track and analyze Days on Market (DOM) by zip code, price range, and condition tier. DOM is the market's real-time pulse — it reveals demand shifts before prices move, making it one of the highest-signal inputs for offer strategy, pricing, and client advising.

## When to Use
- Calibrating how aggressive to be on offers in a given market
- Advising a client on how fast they need to move
- Monitoring a target zip for demand shifts week-over-week
- Comparing multiple markets for acquisition priority
- Building a market intelligence dashboard or demo for a client (Brookhaven portal)

## Inputs
- Target zip code(s) or city
- Property type (SFR, condo, MFR — default: SFR)
- Price band filter (optional — e.g., $150K–$350K)
- Time window (current month, last 30/60/90 days)
- Condition tier (optional — retail, light rehab, distressed — proxy via original list price vs. sale price)

## Outputs
- Median DOM for the market/period
- DOM by price band (comparison)
- DOM trend over time (is it tightening or loosening?)
- Absorption rate (months of supply)
- List-to-sale ratio (are properties selling above/below list?)
- Signal: Seller's / Balanced / Buyer's market classification
- Offer strategy recommendation based on DOM data

## Steps

### Step 1 — Pull Active + Sold DOM Data
Data sources:
- **Redfin**: Market Tracker → filter by zip → export median DOM for active listings and closed sales
- **Zillow Research**: Days on Market data by city/zip (zillow.com/research/data)
- **MLS/PropStream**: Run a "sold" report filtered by zip, property type, date range — DOM is a standard field
- **Realtor.com**: Market Trends section shows median DOM by zip

Prompt to use:
```
I need Days on Market data for [ZIP CODE] covering [TIMEFRAME]. Specifically:
1. Median DOM for closed SFR sales in the last 30/60/90 days
2. Median DOM for currently active listings
3. How does current DOM compare to 6 months ago and 12 months ago?
4. What percentage of properties sold in under 14 days? Under 7 days?
Pull from [DATA SOURCE] and format as a table.
```

### Step 2 — Segment by Price Band and Condition
Different price bands often have very different DOM dynamics:
- Under $200K may be ultra-competitive (investors and first-time buyers competing)
- $400K+ may be slower even in hot markets

Prompt:
```
From this sold data [DATA], break DOM analysis into three price bands: 
under $[LOW], $[LOW]–$[MID], and $[MID]+. 
For each band: median DOM, % sold in under 14 days, list-to-sale ratio.
Which band has the tightest demand?
```

### Step 3 — Calculate Absorption Rate
Absorption rate = active listings ÷ monthly closed sales
- **Under 3 months**: Strong seller's market
- **3–6 months**: Balanced market
- **Over 6 months**: Buyer's market

Prompt:
```
In [ZIP CODE], there are currently [X] active SFR listings and [Y] homes closed last month. 
Calculate the absorption rate (months of supply). What does this tell us about market conditions?
```

### Step 4 — Generate DOM Report

Output format:
```
DAYS ON MARKET REPORT — ZIP [XXXXX] — [DATE]
{'='*55}

CURRENT MARKET CONDITIONS:
  Median DOM (active listings):     XX days
  Median DOM (closed, last 30d):    XX days
  Median DOM (closed, last 90d):    XX days
  % Sold in under 14 days:          XX%
  % Sold above list price:          XX%

ABSORPTION RATE: X.X months of supply
MARKET TYPE: [🔴 Strong Seller's / 🟡 Balanced / 🟢 Buyer's]

DOM BY PRICE BAND:
  Under $[LOW]:    XX days (n=XX)
  $[LOW]–$[MID]:   XX days (n=XX)
  $[MID]+:         XX days (n=XX)

TREND (vs. 6 months ago):
  DOM has [decreased / increased / stayed flat] by [X] days
  Signal: Demand is [strengthening / weakening / stable]

OFFER STRATEGY RECOMMENDATION:
  [Aggressive (at/above ask, fast close, few contingencies) /
   Standard (at ask, normal contingencies) /
   Patient (below ask, negotiate terms)]
  
  Rationale: [1–2 sentences based on DOM + absorption data]
```

### Step 5 — Set DOM Alerts (Optional)
For tracked markets, define alert thresholds:
- DOM drops below 10 days → send Telegram alert "Market heating up in [ZIP]"
- DOM rises above 45 days → send alert "Market softening in [ZIP]"
- Absorption rate crosses 6 months → flag as buyer's market

## Scripts

### `scripts/dom-analyzer.py`
```python
#!/usr/bin/env python3
"""
Days on Market Analyzer
Input: CSV with columns: address, list_price, sale_price, list_date, close_date, zip
Output: DOM report with absorption rate and offer strategy
"""
import csv
import sys
import statistics
from datetime import datetime, timedelta

def load_sales(csv_file: str) -> list:
    """Load sold listings data."""
    sales = []
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                list_date = datetime.strptime(row['list_date'], '%Y-%m-%d')
                close_date = datetime.strptime(row['close_date'], '%Y-%m-%d')
                dom = (close_date - list_date).days
                list_price = float(row.get('list_price', 0) or 0)
                sale_price = float(row.get('sale_price', 0) or 0)
                
                if dom >= 0 and list_price > 0 and sale_price > 0:
                    sales.append({
                        'address': row.get('address', ''),
                        'zip': row.get('zip', ''),
                        'list_price': list_price,
                        'sale_price': sale_price,
                        'dom': dom,
                        'list_to_sale': sale_price / list_price,
                        'close_date': close_date
                    })
            except (ValueError, KeyError):
                continue
    return sales

def filter_by_period(sales: list, days: int = 90) -> list:
    """Filter to sales within last N days."""
    cutoff = datetime.now() - timedelta(days=days)
    return [s for s in sales if s['close_date'] >= cutoff]

def segment_by_price(sales: list, thresholds: list) -> dict:
    """Segment sales by price bands."""
    bands = {}
    thresholds = sorted(thresholds)
    
    # Build band labels
    band_labels = [f"Under ${thresholds[0]:,}"]
    for i in range(len(thresholds) - 1):
        band_labels.append(f"${thresholds[i]:,}–${thresholds[i+1]:,}")
    band_labels.append(f"${thresholds[-1]:,}+")
    
    for label in band_labels:
        bands[label] = []
    
    for sale in sales:
        price = sale['sale_price']
        if price < thresholds[0]:
            bands[f"Under ${thresholds[0]:,}"].append(sale)
        elif price >= thresholds[-1]:
            bands[f"${thresholds[-1]:,}+"].append(sale)
        else:
            for i in range(len(thresholds) - 1):
                if thresholds[i] <= price < thresholds[i + 1]:
                    bands[f"${thresholds[i]:,}–${thresholds[i+1]:,}"].append(sale)
                    break
    
    return bands

def calculate_absorption(active_count: int, monthly_sales: int) -> float:
    """Calculate months of supply."""
    if monthly_sales == 0:
        return float('inf')
    return round(active_count / monthly_sales, 1)

def classify_market(absorption: float, median_dom: float) -> str:
    """Classify market type."""
    if absorption < 3 or median_dom < 14:
        return "🔴 Strong Seller's Market"
    elif absorption < 6 or median_dom < 30:
        return "🟡 Balanced Market"
    else:
        return "🟢 Buyer's Market"

def offer_strategy(market_type: str) -> str:
    """Recommend offer strategy based on market type."""
    strategies = {
        "🔴 Strong Seller's Market": "Aggressive — offer at or above ask, escalation clause, fast close (14-21 days), minimize contingencies",
        "🟡 Balanced Market": "Standard — offer at or slightly below ask, normal contingencies, 30-day close",
        "🟢 Buyer's Market": "Patient — start 5-10% below ask, full contingencies, negotiate credits/repairs"
    }
    for key, strategy in strategies.items():
        if key in market_type:
            return strategy
    return "Standard approach"

def generate_report(zip_code: str, sales: list, active_count: int = 0) -> str:
    """Generate full DOM report."""
    if not sales:
        return f"No sales data found for ZIP {zip_code}"
    
    doms = [s['dom'] for s in sales]
    list_to_sale_ratios = [s['list_to_sale'] for s in sales]
    
    median_dom = statistics.median(doms)
    pct_under_14 = sum(1 for d in doms if d < 14) / len(doms) * 100
    pct_above_list = sum(1 for r in list_to_sale_ratios if r >= 1.0) / len(list_to_sale_ratios) * 100
    median_list_sale = statistics.median(list_to_sale_ratios) * 100
    
    # Monthly sales (approximate)
    monthly_sales = max(1, len(sales) // 3)  # Assuming ~90 day window
    absorption = calculate_absorption(active_count, monthly_sales) if active_count > 0 else "N/A"
    
    market_type = classify_market(
        float(absorption) if absorption != "N/A" else 4,
        median_dom
    )
    strategy = offer_strategy(market_type)
    
    # Price band breakdown
    bands = segment_by_price(sales, [200000, 350000])
    band_lines = []
    for band_label, band_sales in bands.items():
        if band_sales:
            band_dom = statistics.median([s['dom'] for s in band_sales])
            band_lines.append(f"  {band_label:<20} {band_dom:.0f} days  (n={len(band_sales)})")
    
    return f"""
DAYS ON MARKET REPORT — ZIP {zip_code} — {datetime.now().strftime('%Y-%m-%d')}
{'='*55}

CURRENT MARKET CONDITIONS:
  Median DOM (closed sales):        {median_dom:.0f} days
  % Sold in under 14 days:          {pct_under_14:.0f}%
  % Sold at or above list:          {pct_above_list:.0f}%
  Median list-to-sale ratio:        {median_list_sale:.1f}%
  Active listings analyzed:         {active_count if active_count else 'N/A'}
  Absorption rate:                  {absorption} months

MARKET TYPE: {market_type}

DOM BY PRICE BAND:
{chr(10).join(band_lines)}

OFFER STRATEGY:
  {strategy}
"""

if __name__ == '__main__':
    csv_file = sys.argv[1] if len(sys.argv) > 1 else 'sales.csv'
    zip_code = sys.argv[2] if len(sys.argv) > 2 else 'XXXXX'
    active_count = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    
    all_sales = load_sales(csv_file)
    recent_sales = filter_by_period(all_sales, 90)
    print(f"Analyzing {len(recent_sales)} sales from the last 90 days...")
    report = generate_report(zip_code, recent_sales, active_count)
    print(report)
```

### `scripts/absorption-rate-calc.py`
```python
#!/usr/bin/env python3
"""
Quick Absorption Rate Calculator
Usage: python absorption-rate-calc.py <active_listings> <monthly_closed_sales>
"""
import sys

def absorption_rate(active: int, monthly_closed: int) -> dict:
    if monthly_closed == 0:
        return {'months': float('inf'), 'signal': 'No recent sales — check data'}
    
    months = round(active / monthly_closed, 1)
    if months < 3:
        signal = "🔴 Strong Seller's Market — under 3 months of supply"
    elif months < 6:
        signal = "🟡 Balanced Market — 3–6 months of supply"
    else:
        signal = "🟢 Buyer's Market — over 6 months of supply"
    
    return {'months': months, 'signal': signal}

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python absorption-rate-calc.py <active_listings> <monthly_closed>")
        sys.exit(1)
    
    active = int(sys.argv[1])
    monthly = int(sys.argv[2])
    result = absorption_rate(active, monthly)
    print(f"Absorption Rate: {result['months']} months of supply")
    print(f"Signal: {result['signal']}")
```

## Example Prompts

**Quick DOM Check:**
```
What's the current median days on market for SFR homes in zip [XXXXX]? 
Pull the last 90 days of closed sales and tell me: median DOM, % sold in under 14 days, 
and whether this is a seller's or buyer's market right now.
```

**Offer Strategy:**
```
I'm about to make an offer in [ZIP CODE]. The house has been sitting for [X] days. 
Based on current market DOM data for this zip, tell me: is [X] days normal, fast, or slow? 
How aggressive should my offer be?
```

**Market Monitoring:**
```
Compare DOM in these three zip codes over the last 30 days: [ZIP1], [ZIP2], [ZIP3].
Which market is tightest? Which has the most room to negotiate? 
Give me an absorption rate for each and a one-line offer strategy.
```

## Integration Notes
- **Data Sources**: Redfin Market Tracker, Zillow Research, MLS/PropStream exports
- **Alert Thresholds**: DOM < 10 days = heat alert; DOM > 45 days = softening alert
- **Dashboard Card**: Feeds into Brookhaven portal market intelligence section
- **Update Frequency**: Weekly for tracked markets; ad-hoc for specific deals

## Related Skills
- #21 Neighborhood Price Trend Analyzer — price velocity context for DOM signals
- #20 Competitor Flip Tracker — investor demand driving down DOM
- #24 Market Velocity Report — weekly roll-up including DOM stats
- #12 ARV Calculator — use tight DOM to justify aggressive ARV assumptions
