# Market Trend Analyzer — Skill #21

## Description
Track local real estate market indicators — days on market, price trends, inventory levels, absorption rates — to time deals, set pricing strategy, and build market intelligence reports for clients and demos.

## When to Use
- Before making an offer (is the market heating up or cooling?)
- Building a market analysis for a client or investor presentation
- Supporting a portal demo with live market context (Brookhaven)
- Evaluating a new target market before deploying capital

## Inputs
- Target market (city, zip code, MSA, or neighborhood)
- Property type (SFR, condo, MFR, land)
- Date range for trend comparison (current vs. 3/6/12 months ago)
- Optional: price range or bedroom filters

## Outputs
- Median price trend (current vs. prior period, % change)
- Days on Market (DOM) trend
- Active inventory count + months of supply
- List-to-sale price ratio
- Absorption rate
- Market classification: Buyer / Balanced / Seller market
- Investor-specific signals: cash sale %, investor purchase %, DOM for rehabbed properties

## Steps

### Step 1 — Pull Market Data
**Free Sources:**
- Redfin Data Center: `https://www.redfin.com/news/data-center/` — download CSVs by zip
- Zillow Research: `https://www.zillow.com/research/data/` — ZHVI, inventory, DOM
- Realtor.com Market Trends: `https://www.realtor.com/research/data/`

**API Sources:**
- ATTOM Market Stats: `/avm/snapshot` and `/market/snapshot`
- RapidAPI Zillow endpoints for live data
- MLS direct feeds (if licensed access available)

Prompt:
```
Pull the current market stats for [ZIP/CITY] residential SFR market. I need:
- Median sale price (current month vs. 3 months ago vs. 12 months ago)
- Average days on market  
- Active listing count
- Months of supply (inventory / absorption rate)
- % of homes selling above list price
- Cash sale percentage if available
```

### Step 2 — Calculate Key Indicators

**Months of Supply** = Active Listings / Monthly Sales Volume
- < 3 months = strong seller's market
- 3-6 months = balanced
- > 6 months = buyer's market

**Absorption Rate** = Monthly Sales / Active Listings × 100%
- > 20% = fast market (favor speed in offers)
- < 10% = slow market (negotiate harder)

**List-to-Sale Ratio**
- > 100% = multiple offers common, price aggressively
- 95-100% = normal
- < 95% = room to negotiate below list

### Step 3 — Identify Trend Direction
Compare current period vs. 90 days ago and 12 months ago:
- Price trend: up/flat/down + velocity
- DOM trend: shortening = heating up; lengthening = cooling
- Inventory trend: shrinking = more competition; growing = more options

Prompt:
```
Given these market stats for [MARKET] across the last 3 time periods [DATA], 
classify the market trend as: Rapidly Appreciating / Appreciating / Stable / Declining / Rapid Decline.
Then give me 3 actionable insights for a real estate investor based on this data.
```

### Step 4 — Generate Market Report

Output format:
```
MARKET SNAPSHOT — [MARKET] — [DATE]

PRICE METRICS:
  Median Sale Price:        $XXX,XXX  (+X.X% vs. 90 days ago)
  Avg Price/SqFt:           $XXX      (+X.X% YoY)
  List-to-Sale Ratio:       XX.X%

VELOCITY:
  Avg Days on Market:       XX days   (was XX days 90 days ago)
  Absorption Rate:          XX.X%
  Homes Sold Above List:    XX%

INVENTORY:
  Active Listings:          XXX
  New Listings (30 days):   XXX
  Months of Supply:         X.X

MARKET CLASSIFICATION: [SELLER / BALANCED / BUYER]
TREND DIRECTION: [HEATING UP / STABLE / COOLING]

INVESTOR SIGNALS:
  Cash Sale %:              XX%
  Investor Purchase %:      XX%
  Avg DOM for Rehabbed SFR: XX days
  
KEY INSIGHT: [One sentence actionable takeaway]
```

## Scripts

### `scripts/market-data-fetcher.py`
```python
#!/usr/bin/env python3
"""
Market Trend Analyzer — Data Fetcher
Pulls Zillow/Redfin market data and calculates key indicators.
"""
import os
import json
import requests
from datetime import datetime

def fetch_zillow_market_data(zip_code: str) -> dict:
    """
    Fetch market data from Zillow Research (CSV download approach).
    For production: use Zillow API or RapidAPI Zillow endpoint.
    """
    # Zillow Research Data Center URLs (public CSVs)
    zhvi_url = f"https://files.zillowstatic.com/research/public_csvs/zhvi/Zip_zhvi_uc_sfrcondo_tier_0.33_0.67_sm_sa_month.csv"
    
    # Note: For real implementation, download and parse these CSVs
    # This is the structure to return
    return {
        'zip': zip_code,
        'median_price': None,
        'price_change_90d': None,
        'price_change_1yr': None,
        'source': 'zillow_zhvi'
    }

def calculate_months_of_supply(active_listings: int, monthly_sales: int) -> float:
    """Calculate months of supply (inventory health indicator)."""
    if monthly_sales == 0:
        return float('inf')
    return round(active_listings / monthly_sales, 1)

def calculate_absorption_rate(monthly_sales: int, active_listings: int) -> float:
    """Calculate absorption rate as percentage."""
    if active_listings == 0:
        return 100.0
    return round((monthly_sales / active_listings) * 100, 1)

def classify_market(months_of_supply: float, dom: int, list_to_sale_ratio: float) -> str:
    """Classify market conditions for investors."""
    if months_of_supply < 2 or dom < 15 or list_to_sale_ratio > 102:
        return "STRONG SELLER'S MARKET — Act fast, price offers competitively"
    elif months_of_supply < 4 and dom < 30:
        return "SELLER'S MARKET — Limited negotiation room, move quickly"
    elif months_of_supply < 6:
        return "BALANCED MARKET — Normal negotiation, standard timelines"
    elif months_of_supply < 9:
        return "BUYER'S MARKET — Negotiate price and terms, take your time"
    else:
        return "STRONG BUYER'S MARKET — Significant negotiation leverage"

def generate_market_report(market_data: dict) -> str:
    """Generate formatted market report from data dict."""
    mos = calculate_months_of_supply(
        market_data.get('active_listings', 0),
        market_data.get('monthly_sales', 1)
    )
    absorption = calculate_absorption_rate(
        market_data.get('monthly_sales', 0),
        market_data.get('active_listings', 1)
    )
    classification = classify_market(
        mos,
        market_data.get('avg_dom', 30),
        market_data.get('list_to_sale_ratio', 100)
    )
    
    report = f"""
MARKET SNAPSHOT — {market_data.get('market', 'UNKNOWN')} — {datetime.now().strftime('%B %d, %Y')}
{'='*60}

PRICE METRICS:
  Median Sale Price:        ${market_data.get('median_price', 0):>10,.0f}
  Price Change (90 days):   {market_data.get('price_change_90d', 0):>+8.1f}%
  Price Change (1 Year):    {market_data.get('price_change_1yr', 0):>+8.1f}%
  List-to-Sale Ratio:       {market_data.get('list_to_sale_ratio', 100):>8.1f}%

VELOCITY:
  Avg Days on Market:       {market_data.get('avg_dom', 0):>6} days
  Absorption Rate:          {absorption:>8.1f}%
  Sold Above List:          {market_data.get('pct_above_list', 0):>8.1f}%

INVENTORY:
  Active Listings:          {market_data.get('active_listings', 0):>6}
  Monthly Sales:            {market_data.get('monthly_sales', 0):>6}
  Months of Supply:         {mos:>6.1f}

MARKET STATUS: {classification}
"""
    return report

if __name__ == '__main__':
    # Example usage with sample data
    sample_data = {
        'market': 'Atlanta Metro (30303)',
        'median_price': 285000,
        'price_change_90d': 2.3,
        'price_change_1yr': 8.7,
        'list_to_sale_ratio': 98.5,
        'avg_dom': 22,
        'pct_above_list': 31.2,
        'active_listings': 1847,
        'monthly_sales': 412
    }
    print(generate_market_report(sample_data))
```

## Example Prompts

**Quick Market Check:**
```
Give me a market health check for [ZIP CODE / CITY]. Using publicly available data from 
Zillow, Redfin, or Realtor.com, tell me: current median price and trend, days on market, 
and whether it's a buyer or seller's market right now. Keep it to a 5-bullet executive summary.
```

**Investor-Focused Analysis:**
```
Analyze the [MARKET] real estate market from an investor's perspective. I flip houses in the 
$[MIN]-$[MAX] range. What's the current velocity (DOM), price trend, and inventory situation? 
Is this a good time to be aggressive on acquisitions, or should I hold offers tighter? 
Give me a buy/hold/pause recommendation with reasoning.
```

**Comparative Market Report:**
```
Compare these 3 markets for real estate investment: [MARKET 1], [MARKET 2], [MARKET 3]. 
For each: median price, YoY appreciation, DOM, months of supply, cash sale %. 
Rank them 1-3 by investment opportunity for a fix-and-flip strategy.
```

## Data Source Guide
| Source | Data | Cost | Update Freq |
|--------|------|------|-------------|
| Zillow Research | Median prices, inventory, DOM | Free | Monthly |
| Redfin Data Center | Sales, price/sqft, DOM | Free | Weekly |
| Realtor.com Research | Listing data, trends | Free | Weekly |
| ATTOM API | Comprehensive property + market | Paid | Daily |
| MLS Direct | Most accurate local data | Licensed | Real-time |

## Related Skills
- #20 Competitor Flip Tracker — adds investor-specific activity layer
- #22 Permit Activity Monitor — adds development signal
- #23 Neighborhood Scoring — drills down to sub-market level
- #12 ARV Calculator — uses market data for accurate ARV
