---
name: market-velocity-report
description: Generate a weekly market velocity analysis showing how fast a real estate market is moving. Tracks new listings, pending, sold, price changes, DOM trends, absorption rate, and months of inventory. Outputs a velocity score (hot/warm/cool/cold) with week-over-week deltas. Use when an investor asks how hot the market is, wants market velocity data, or needs to know if conditions are improving or worsening. Triggers on: market velocity, how hot is the market, absorption rate, months of inventory, market speed, market conditions.
---

# Market Velocity Report

Weekly snapshot of how fast a market is moving — inventory, demand, pricing momentum, and a single velocity score to cut through the noise.

## Inputs

| Field | Required | Description |
|-------|----------|-------------|
| market | Yes | City, county, or ZIP code(s) |
| property_type | No | SFR, multi-family, condo, all (default: SFR) |
| price_range | No | e.g., "$100k-$300k" — filters analysis to segment |
| comparison_period | No | "week" or "month" (default: week) |

## Process

### Step 1 — Pull Current Inventory Data

**Redfin (primary source):**
```
web_fetch: https://www.redfin.com/city/[city-id]/[state]/[city]/housing-market
web_fetch: https://www.redfin.com/zipcode/[zip]/housing-market
```

Key metrics to extract:
- Median sale price
- Homes sold (last 30 days)
- New listings (last 30 days)
- Median days on market
- Sale-to-list price ratio
- Homes sold above list price %

**Realtor.com (secondary/cross-check):**
```
web_fetch: https://www.realtor.com/realestateandhomes-search/[City_ST]/type-single-family-home
web_fetch: https://www.realtor.com/local/[City_ST]
```

**Zillow Research Data:**
```
web_fetch: https://www.zillow.com/research/data/
```
Download: Market Heat Index CSV (free, public)

### Step 2 — Calculate Core Metrics

**Absorption Rate:**
```
Absorption Rate = Homes Sold Per Month / Current Active Listings × 100
```
- >20% = hot market
- 15-20% = warm
- 10-15% = balanced
- <10% = cool/cold

**Months of Inventory:**
```
MOI = Active Listings / Monthly Sales Rate
```
- <3 months = seller's market (hot)
- 3-6 months = balanced
- >6 months = buyer's market (cool)

**Price Momentum:**
```
Price Momentum = (Current Median - Prior Period Median) / Prior Period Median × 100
```

**List-to-Sale Ratio:**
- >100% = bidding wars, hot
- 98-100% = competitive
- 95-98% = balanced
- <95% = buyer has leverage

### Step 3 — Velocity Score Calculation

Score each metric 1-4 (1=cold, 4=hot) and average:

| Metric | Cold (1) | Cool (2) | Warm (3) | Hot (4) |
|--------|----------|----------|----------|---------|
| MOI | >6 mo | 4-6 mo | 2-4 mo | <2 mo |
| DOM | >60 days | 30-60 | 15-30 | <15 |
| Absorption | <10% | 10-15% | 15-20% | >20% |
| Price Δ | Declining | Flat | +1-3% | +3%+ |
| List/Sale | <95% | 95-98% | 98-100% | >100% |

**Final Score:**
- 3.5-4.0 = 🔥 HOT
- 2.5-3.4 = ♨️ WARM
- 1.5-2.4 = 🌡️ COOL
- 1.0-1.4 = 🧊 COLD

### Step 4 — Week-over-Week Delta

Compare current week to prior week (or same week prior month):
- Pull prior period data from same sources
- Calculate % change for each metric
- Flag metrics moving more than 10% in either direction

### Data Sources

| Source | URL | Metrics |
|--------|-----|---------|
| Redfin Data Center | https://www.redfin.com/news/data-center | National + local stats |
| Realtor.com Trends | https://www.realtor.com/research/data/ | Monthly market reports |
| Zillow Research | https://www.zillow.com/research/data/ | Heat index, DOM, prices |
| HUD User | https://www.huduser.gov/portal/datasets/pdrdatas.html | Housing supply data |
| Census Building Permits | https://www.census.gov/construction/bps/ | Supply pipeline |

## Output Format

```
📈 MARKET VELOCITY REPORT
[Market Name] | Week of [Date] | [Property Type]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🌡️ VELOCITY SCORE: [HOT / WARM / COOL / COLD]
[Score: X.X/4.0] | Trend: [↑ Heating Up / → Stable / ↓ Cooling]

📊 CORE METRICS

                     This Week    Prior Week    Δ
Median Sale Price:   $[X]         $[X]          [+/-X%]
Active Listings:     [X]          [X]           [+/-X%]
New Listings:        [X]          [X]           [+/-X%]
Pending Sales:       [X]          [X]           [+/-X%]
Closed Sales:        [X]          [X]           [+/-X%]
Avg DOM:             [X] days     [X] days      [+/-X]
List/Sale Ratio:     [X]%         [X]%          [+/-X%]
Absorption Rate:     [X]%         [X]%          [+/-X%]
Months Inventory:    [X]          [X]           [+/-X]

🔴 RED FLAGS (if any)
• [Any metric moving significantly in negative direction]

🟢 GREEN FLAGS (if any)
• [Any metric showing strong positive momentum]

📍 SEGMENT BREAKDOWN (if price range specified)
[Price Range] — [X] active | [X] pending | Avg DOM [X] | MOI [X]

⚡ VELOCITY INTERPRETATION
[2-3 sentences explaining what the data means for an investor right now —
should they act aggressively, patiently, or pull back? Be specific.]

📅 SIGNALS TO WATCH NEXT WEEK
• [Leading indicator 1 to monitor]
• [Leading indicator 2 to monitor]
```

## Velocity Score Reference

| Score | Label | What It Means for Investors |
|-------|-------|-----------------------------|
| 🔥 HOT | 3.5-4.0 | Act fast. Multiple offers common. Tighten offers, reduce contingencies. |
| ♨️ WARM | 2.5-3.4 | Competitive but manageable. Standard contingencies OK. |
| 🌡️ COOL | 1.5-2.4 | Buyer has leverage. Negotiate hard. Longer holds ahead. |
| 🧊 COLD | 1.0-1.4 | Distress plays only. Deep discounts required. Exit strategy critical. |

## Example

**Input:** Denver CO, SFR, $200k-$400k

**Trigger queries:**
```
web_fetch: https://www.redfin.com/city/16163/CO/Denver/housing-market
web_fetch: https://www.realtor.com/local/Denver_CO
web_search: Denver Colorado real estate market stats weeks inventory 2024
```

## Notes

- Redfin housing-market pages update weekly — best scraped Monday morning
- If Redfin blocks scraping, use web_search for "[City] real estate market stats [current month year]" and synthesize from news/broker reports
- For ZIP-level analysis, Redfin ZIP pages (redfin.com/zipcode/[zip]/housing-market) are more precise than city-level
- Months of inventory below 1.5 is essentially a feeding frenzy — flag immediately
- Always note if the data is lagged (most public sources are 30-60 days behind)
