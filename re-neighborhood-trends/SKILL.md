# Neighborhood Price Trend Analyzer — Skill #21

## Description
Analyze price-per-square-foot trends over 6, 12, and 24-month periods for any zip code or submarket. Gives investors and clients a clear picture of appreciation velocity, entry timing, and neighborhood trajectory — essential for buy-box calibration and client presentations.

## When to Use
- Setting buy-box price ceilings for a target zip code
- Advising a client on market timing (buy now vs. wait)
- Building a market intelligence report or demo presentation
- Evaluating a specific deal against neighborhood trend lines
- Comparing multiple zip codes to prioritize acquisition focus

## Inputs
- Target zip code(s) or city/neighborhood name
- Time horizon (6, 12, or 24 months — default: all three)
- Property type filter (SFR, condo, MFR — default: SFR)
- Optional: price band filter (e.g., $100K–$300K only)

## Outputs
- Price-per-sqft trend over selected time horizons
- Appreciation rate (annualized %)
- Median sale price trajectory
- Comparison to county/metro average (if available)
- Signal classification: Hot / Appreciating / Stable / Cooling / Declining
- Narrative summary for client-ready reporting

## Steps

### Step 1 — Pull Historical Sale Data
Primary sources (in order of preference):
- **Redfin Data Center** (redfin.com/news/data-center) — free CSV downloads by zip, city, county
- **Zillow Research** (zillow.com/research/data) — median price, ZHVI, price cuts by zip
- **ATTOM API**: `/sale/snapshot` with date ranges, aggregate by month
- **MLS data** (via PropStream or local MLS access): sold data filtered by property type

Prompt to use with data:
```
I have [TIMEFRAME] of sold SFR data for zip code [ZIP]. The data includes: address, sqft, 
sale price, sale date. Calculate:
1. Median price-per-sqft for each of: last 6 months, 6-12 months ago, 12-24 months ago
2. Appreciation rate (annualized) for each period
3. Is the trend accelerating, steady, or slowing?
4. What would this imply for a property I'm analyzing at $[PRICE] and [SQFT] sqft?
```

### Step 2 — Segment the Analysis
Break down trends by:
- **Price band**: Under $150K / $150K–$300K / $300K+ separately (different dynamics)
- **Condition tier**: Distressed vs. retail (if data available via days-on-market proxy)
- **Micro-neighborhood**: If a zip spans multiple character areas, note where data concentrates

Prompt:
```
From this dataset [DATA], split the analysis by price band: under $[THRESHOLD] and above $[THRESHOLD].
Are the appreciation rates materially different between price bands? Which band has stronger momentum?
```

### Step 3 — Generate Trend Report

Output format:
```
PRICE TREND REPORT — ZIP [XXXXX] — [PROPERTY TYPE] — As of [DATE]

PRICE PER SQFT:
  Last 6 months:    $XXX/sqft  (median of X sales)
  6–12 months ago:  $XXX/sqft  (median of X sales)
  12–24 months ago: $XXX/sqft  (median of X sales)

APPRECIATION RATE:
  6-month annualized:  X.X%
  12-month annualized: X.X%
  24-month annualized: X.X%

MARKET SIGNAL: [Hot / Appreciating / Stable / Cooling / Declining]

WHAT THIS MEANS:
  [2-3 sentence plain-language interpretation for investor or client]

COMPARED TO METRO AVERAGE:
  Metro 12-month rate: X.X%
  This zip is [outperforming / in-line / underperforming] by [X.X]%

ENTRY TIMING SIGNAL: [Buy Now / Watch / Wait]
  [1-sentence rationale]
```

### Step 4 — Flag Inflection Points
Watch for:
- Appreciation rate **decelerating** (slowing even if still positive) = early warning
- Median sale price **above** list price = seller's market, low inventory
- Increasing days-on-market alongside rising prices = demand softening
- Price cuts rising above 15% of active listings = momentum shift

Prompt:
```
Given this trend data, identify any inflection points in the last 6 months. 
Are there signs the appreciation rate is accelerating or decelerating? 
What does the list-to-sale ratio and price cut frequency tell us about demand?
```

## Scripts

### `scripts/trend-calculator.py`
```python
#!/usr/bin/env python3
"""
Neighborhood Price Trend Calculator
Input: CSV with columns: address, sqft, sale_price, sale_date
Output: Trend report with appreciation rates by period
"""
import csv
import sys
from datetime import datetime, timedelta
from collections import defaultdict
import statistics

def load_sales(csv_file: str) -> list:
    """Load sales data from CSV."""
    sales = []
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                sqft = float(row.get('sqft', 0) or 0)
                price = float(row.get('sale_price', 0) or 0)
                date_str = row.get('sale_date', '')
                if sqft > 0 and price > 0 and date_str:
                    sale_date = datetime.strptime(date_str, '%Y-%m-%d')
                    sales.append({
                        'address': row.get('address', ''),
                        'sqft': sqft,
                        'sale_price': price,
                        'price_per_sqft': price / sqft,
                        'sale_date': sale_date
                    })
            except (ValueError, ZeroDivisionError):
                continue
    return sales

def segment_by_period(sales: list) -> dict:
    """Segment sales into 6-month windows."""
    now = datetime.now()
    periods = {
        'last_6mo': (now - timedelta(days=180), now),
        '6_to_12mo': (now - timedelta(days=365), now - timedelta(days=180)),
        '12_to_24mo': (now - timedelta(days=730), now - timedelta(days=365)),
    }
    
    segmented = {}
    for period_name, (start, end) in periods.items():
        period_sales = [s for s in sales if start <= s['sale_date'] <= end]
        if period_sales:
            prices_per_sqft = [s['price_per_sqft'] for s in period_sales]
            sale_prices = [s['sale_price'] for s in period_sales]
            segmented[period_name] = {
                'count': len(period_sales),
                'median_ppsf': statistics.median(prices_per_sqft),
                'median_price': statistics.median(sale_prices),
                'avg_ppsf': sum(prices_per_sqft) / len(prices_per_sqft)
            }
        else:
            segmented[period_name] = None
    
    return segmented

def calculate_appreciation(segments: dict) -> dict:
    """Calculate appreciation rates between periods."""
    rates = {}
    
    if segments.get('last_6mo') and segments.get('6_to_12mo'):
        current = segments['last_6mo']['median_ppsf']
        prior = segments['6_to_12mo']['median_ppsf']
        # Annualize: 6-month change × 2
        rate_6mo = ((current - prior) / prior) * 2 * 100
        rates['annualized_6mo'] = round(rate_6mo, 1)
    
    if segments.get('last_6mo') and segments.get('12_to_24mo'):
        current = segments['last_6mo']['median_ppsf']
        prior = segments['12_to_24mo']['median_ppsf']
        # Annualize: approximately a 12-18 month average delta
        rate_12mo = ((current - prior) / prior) * 100
        rates['annualized_12mo'] = round(rate_12mo, 1)
    
    return rates

def classify_signal(rates: dict) -> str:
    """Classify market signal based on appreciation rates."""
    r6 = rates.get('annualized_6mo', 0)
    r12 = rates.get('annualized_12mo', 0)
    
    if r6 > 10 and r12 > 8:
        return "🔥 Hot"
    elif r6 > 5 or r12 > 5:
        return "📈 Appreciating"
    elif r6 >= 0 and r12 >= 0:
        return "➡️ Stable"
    elif r6 < 0 and r12 >= 0:
        return "📉 Cooling"
    else:
        return "🔻 Declining"

def generate_report(zip_code: str, segments: dict, rates: dict) -> str:
    """Generate formatted trend report."""
    signal = classify_signal(rates)
    
    def fmt_ppsf(seg_key):
        seg = segments.get(seg_key)
        if seg:
            return f"${seg['median_ppsf']:,.0f}/sqft  (n={seg['count']})"
        return "N/A (insufficient data)"
    
    report = f"""
PRICE TREND REPORT — ZIP {zip_code} — SFR — Generated {datetime.now().strftime('%Y-%m-%d')}
{'='*65}

PRICE PER SQFT:
  Last 6 months:    {fmt_ppsf('last_6mo')}
  6–12 months ago:  {fmt_ppsf('6_to_12mo')}
  12–24 months ago: {fmt_ppsf('12_to_24mo')}

APPRECIATION RATE:
  6-month annualized:  {rates.get('annualized_6mo', 'N/A')}%
  12-month annualized: {rates.get('annualized_12mo', 'N/A')}%

MARKET SIGNAL: {signal}

ENTRY TIMING: {'Buy Now' if '🔥' in signal or '📈' in signal else 'Watch' if '➡️' in signal else 'Wait'}
"""
    return report

if __name__ == '__main__':
    csv_file = sys.argv[1] if len(sys.argv) > 1 else 'sales.csv'
    zip_code = sys.argv[2] if len(sys.argv) > 2 else 'XXXXX'
    
    sales = load_sales(csv_file)
    print(f"Loaded {len(sales)} qualifying sales")
    
    segments = segment_by_period(sales)
    rates = calculate_appreciation(segments)
    report = generate_report(zip_code, segments, rates)
    print(report)
```

### `scripts/appreciation-rate-calc.py`
```python
#!/usr/bin/env python3
"""
Quick Appreciation Rate Calculator
Usage: python appreciation-rate-calc.py <price_then> <price_now> <months>
Returns annualized appreciation rate.
"""
import sys

def annualized_rate(price_then: float, price_now: float, months: int) -> float:
    """Calculate annualized appreciation from two price points."""
    total_return = (price_now - price_then) / price_then
    annualized = ((1 + total_return) ** (12 / months) - 1) * 100
    return round(annualized, 2)

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("Usage: python appreciation-rate-calc.py <price_then> <price_now> <months>")
        print("Example: python appreciation-rate-calc.py 185000 215000 12")
        sys.exit(1)
    
    price_then = float(sys.argv[1])
    price_now = float(sys.argv[2])
    months = int(sys.argv[3])
    
    rate = annualized_rate(price_then, price_now, months)
    direction = "appreciation" if rate > 0 else "depreciation"
    print(f"Annualized {direction} rate: {rate:+.2f}%")
    print(f"From ${price_then:,.0f} → ${price_now:,.0f} over {months} months")
```

## Example Prompts

**Quick Trend Snapshot:**
```
Pull the last 24 months of SFR sales data for zip code [XXXXX]. 
Calculate the median price-per-sqft for each 6-month window and give me 
the annualized appreciation rate. Is this market hot, cooling, or stable?
```

**Multi-Zip Comparison:**
```
Compare price-per-sqft appreciation in these three zip codes over the last 12 months: 
[ZIP1], [ZIP2], [ZIP3]. Which market has the strongest momentum? 
Which has the best entry timing right now?
```

**Deal Validation:**
```
I'm looking at a property in [ZIP] — 1,400 sqft, asking $[PRICE]. 
Based on the last 12 months of trend data for this zip, is this priced 
at, below, or above the market median price-per-sqft? How does it look 
against 6-month and 12-month trend lines?
```

## Integration Notes
- **Data Sources**: Redfin Data Center (free CSVs), Zillow Research (ZHVI), ATTOM API, PropStream
- **Output Format**: Plain text report or JSON feed for dashboard cards
- **Frequency**: Run quarterly for tracked markets, ad-hoc for deal analysis
- **Automation**: Schedule via cron to pull fresh Zillow/Redfin data monthly, update Notion

## Related Skills
- #20 Competitor Flip Tracker — understand who's driving the appreciation
- #22 Days on Market Tracker — demand signal that reinforces price trends
- #12 ARV Calculator — use trend data to calibrate after-repair value
- #24 Market Velocity Report — weekly roll-up including price trends
