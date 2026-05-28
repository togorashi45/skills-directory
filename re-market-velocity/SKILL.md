# Market Velocity Report — Skill #24

## Description
Generate a weekly market velocity summary for any target market. Pulls together the key metrics — list/sale ratio, median price, DOM, active vs. pending inventory, and absorption rate — into a clean, client-ready briefing. Think of it as the weekly pulse check that keeps investors and clients informed without drowning them in data.

## When to Use
- Weekly market update for a client or investor
- Preparing a market overview for a listing presentation or buyer consultation
- Monitoring tracked acquisition markets for deal timing signals
- Feeding the Brookhaven portal market intelligence dashboard
- Building a track record of market intelligence for RE Reset authority positioning

## Inputs
- Target market (city, zip code, county, or metro)
- Property type (SFR default; condo; MFR)
- Price band filter (optional)
- Comparison period (current week vs. last 4 weeks, vs. same period last year)

## Outputs
- Active listings count + week-over-week change
- New listings (week)
- Pending listings count + ratio
- Closed sales count
- Median sale price + trend
- Median days on market
- List-to-sale price ratio
- Absorption rate (months of supply)
- Price cut percentage (% of active listings with reductions)
- Market velocity score (1–10 composite)
- One-paragraph narrative market summary
- Client-ready report card format

## Steps

### Step 1 — Pull Weekly Market Data
Primary data sources:
- **Redfin Market Tracker** (redfin.com/news/data-center/): Weekly/monthly data exports by city/zip — the gold standard for free data
- **Zillow Market Reports** (zillow.com/research/data): ZHVI, days on market, list-to-sale ratio
- **Realtor.com Market Trends**: Active, new, pending counts by zip
- **MLS/PropStream**: Weekly snapshot of active, new, pending, closed

Prompt to use:
```
I need a market velocity snapshot for [MARKET] covering [DATE RANGE]. Pull:
1. Active SFR listing count
2. New listings this week/month
3. Pending listings (contracts out)
4. Closed sales
5. Median list price and median sale price
6. Median days on market for closings
7. % of active listings with price reductions
Calculate: list-to-sale ratio, absorption rate (months of supply), pending ratio.
```

### Step 2 — Calculate Velocity Metrics

**Key ratios to calculate:**

- **Pending Ratio** = Pending ÷ Active × 100
  - >50%: strong seller's market
  - 30–50%: balanced
  - <30%: buyer's market

- **Absorption Rate** = Active ÷ Monthly Closed Sales
  - <3 months: seller's market
  - 3–6 months: balanced
  - >6 months: buyer's market

- **List-to-Sale Ratio** = Median Sale Price ÷ Median List Price × 100
  - >100%: overbidding (hot market)
  - 98–100%: balanced
  - <97%: buyer has negotiating room

- **Price Cut Frequency** = Listings with Reductions ÷ Active Listings × 100
  - <10%: strong demand
  - 10–20%: normal
  - >20%: softening demand

Prompt:
```
Given this market data [DATA], calculate:
- Pending ratio (pending ÷ active)
- Absorption rate (active ÷ monthly closed)
- List-to-sale ratio (median sale ÷ median list)
- Price cut frequency (# with reductions ÷ active)
Interpret each metric: what does it tell us about the current balance of power 
between buyers and sellers?
```

### Step 3 — Calculate Market Velocity Score
Composite 1–10 score based on weighted metrics:

```
Score Inputs (each 0–10, then weighted average):
  DOM Score:          10 = under 7 days; 1 = over 90 days
  Absorption Score:   10 = under 1 month; 1 = over 9 months
  Pending Ratio:      10 = above 60%; 1 = below 15%
  List/Sale Ratio:    10 = above 102%; 1 = below 93%
  Price Cut %:        10 = below 5%; 1 = above 30%

Weights: DOM (25%) + Absorption (25%) + Pending (20%) + L/S Ratio (20%) + Price Cuts (10%)
```

Score interpretation:
- 8–10: 🔥 Hyper-competitive — move fast, offer aggressively
- 6–7: 📈 Active market — normal urgency, competitive offers needed
- 4–5: ➡️ Balanced — standard approach works
- 2–3: 📉 Cooling — buyers have leverage
- 1: 🧊 Buyer's market — negotiate hard, take your time

### Step 4 — Generate Report

Output format:
```
MARKET VELOCITY REPORT — [MARKET] — Week of [DATE]
{'='*60}

INVENTORY SNAPSHOT:
  Active Listings:      XXX  ([+/-X] vs. last week)
  New This Week:        XXX
  Pending (Under Contract): XXX
  Closed (Last 30d):    XXX

KEY METRICS:
  Median Sale Price:    $XXX,XXX  ([+/-X%] YoY)
  Median Days on Mkt:   XX days
  List-to-Sale Ratio:   XX.X%
  Absorption Rate:      X.X months
  Pending Ratio:        XX%
  Listings with Price Cuts: XX%

VELOCITY SCORE: X.X / 10  [🔥 / 📈 / ➡️ / 📉 / 🧊]

MARKET SUMMARY:
  [2–3 sentence plain-language narrative]
  Current market conditions favor [buyers / sellers / neither].
  [Action implication for investors or clients.]

COMPARED TO LAST MONTH:
  [1–2 sentences on trend direction]

DATA SOURCES: [List sources used]
GENERATED: [Date/time]
```

### Step 5 — Deliver and Archive
- Post to Slack #daily-brief or Telegram if automated
- Save to Notion: Market Intelligence database (one page per report per market)
- Archive locally: `reports/market-velocity/[MARKET]-[YYYY-WW].md`

## Scripts

### `scripts/velocity-score-calculator.py`
```python
#!/usr/bin/env python3
"""
Market Velocity Score Calculator
Inputs: DOM, absorption_months, pending_ratio (%), list_sale_ratio (%), price_cut_pct (%)
Output: Weighted velocity score 1-10 with interpretation
"""
import sys

def score_dom(dom_days: float) -> float:
    """Score days on market: 7=10, 90=1"""
    if dom_days <= 7: return 10.0
    if dom_days >= 90: return 1.0
    return round(10 - (dom_days - 7) * (9 / 83), 1)

def score_absorption(months: float) -> float:
    """Score absorption rate: 1=10, 9=1"""
    if months <= 1: return 10.0
    if months >= 9: return 1.0
    return round(10 - (months - 1) * (9 / 8), 1)

def score_pending_ratio(ratio_pct: float) -> float:
    """Score pending ratio: 60%+=10, 15%-=1"""
    if ratio_pct >= 60: return 10.0
    if ratio_pct <= 15: return 1.0
    return round(1 + (ratio_pct - 15) * (9 / 45), 1)

def score_list_sale(ratio_pct: float) -> float:
    """Score list/sale ratio: 102%+=10, 93%-=1"""
    if ratio_pct >= 102: return 10.0
    if ratio_pct <= 93: return 1.0
    return round(1 + (ratio_pct - 93) * (9 / 9), 1)

def score_price_cuts(cut_pct: float) -> float:
    """Score price cut frequency: 5%-=10, 30%+=1"""
    if cut_pct <= 5: return 10.0
    if cut_pct >= 30: return 1.0
    return round(10 - (cut_pct - 5) * (9 / 25), 1)

def calculate_velocity_score(
    dom_days: float,
    absorption_months: float,
    pending_ratio_pct: float,
    list_sale_ratio_pct: float,
    price_cut_pct: float
) -> dict:
    scores = {
        'dom': (score_dom(dom_days), 0.25),
        'absorption': (score_absorption(absorption_months), 0.25),
        'pending': (score_pending_ratio(pending_ratio_pct), 0.20),
        'list_sale': (score_list_sale(list_sale_ratio_pct), 0.20),
        'price_cuts': (score_price_cuts(price_cut_pct), 0.10),
    }
    
    weighted_score = sum(score * weight for score, weight in scores.values())
    weighted_score = round(weighted_score, 1)
    
    if weighted_score >= 8:
        signal = "🔥 Hyper-competitive — move fast, offer aggressively"
    elif weighted_score >= 6:
        signal = "📈 Active market — competitive offers needed"
    elif weighted_score >= 4:
        signal = "➡️ Balanced — standard approach works"
    elif weighted_score >= 2:
        signal = "📉 Cooling — buyers have leverage"
    else:
        signal = "🧊 Buyer's market — negotiate hard"
    
    return {
        'velocity_score': weighted_score,
        'signal': signal,
        'component_scores': {k: v[0] for k, v in scores.items()}
    }

def format_score_report(result: dict, inputs: dict) -> str:
    comps = result['component_scores']
    return f"""
MARKET VELOCITY SCORE
{'='*40}
INPUTS:
  Days on Market:       {inputs.get('dom', 'N/A')} days
  Absorption Rate:      {inputs.get('absorption', 'N/A')} months
  Pending Ratio:        {inputs.get('pending', 'N/A')}%
  List-to-Sale Ratio:   {inputs.get('list_sale', 'N/A')}%
  Price Cut Frequency:  {inputs.get('price_cuts', 'N/A')}%

COMPONENT SCORES (out of 10):
  DOM Score:            {comps['dom']} × 25%
  Absorption Score:     {comps['absorption']} × 25%
  Pending Ratio Score:  {comps['pending']} × 20%
  List/Sale Score:      {comps['list_sale']} × 20%
  Price Cut Score:      {comps['price_cuts']} × 10%

VELOCITY SCORE: {result['velocity_score']} / 10
SIGNAL: {result['signal']}
"""

if __name__ == '__main__':
    if len(sys.argv) < 6:
        print("Usage: python velocity-score-calculator.py <dom_days> <absorption_months> <pending_ratio_pct> <list_sale_ratio_pct> <price_cut_pct>")
        print("Example: python velocity-score-calculator.py 12 2.5 48 99.2 11")
        sys.exit(1)
    
    dom = float(sys.argv[1])
    absorption = float(sys.argv[2])
    pending = float(sys.argv[3])
    list_sale = float(sys.argv[4])
    price_cuts = float(sys.argv[5])
    
    inputs = {
        'dom': dom, 'absorption': absorption, 
        'pending': pending, 'list_sale': list_sale, 'price_cuts': price_cuts
    }
    result = calculate_velocity_score(dom, absorption, pending, list_sale, price_cuts)
    print(format_score_report(result, inputs))
```

### `scripts/report-generator.sh`
```bash
#!/bin/bash
# Market Velocity Report Generator
# Usage: ./report-generator.sh [ZIP_CODE] [MARKET_NAME]
# Pulls data from Redfin and generates weekly report

ZIP=${1:-"30303"}
MARKET=${2:-"Target Market"}
DATE=$(date +%Y-%m-%d)
WEEK=$(date +%Y-W%V)
OUTPUT_DIR="reports/market-velocity"
OUTPUT_FILE="$OUTPUT_DIR/${ZIP}-${WEEK}.md"

mkdir -p "$OUTPUT_DIR"

echo "Generating Market Velocity Report for $MARKET ($ZIP) — Week $WEEK"
echo ""
echo "DATA SOURCES TO CHECK:"
echo "  1. Redfin: https://www.redfin.com/zipcode/$ZIP/housing-market"
echo "  2. Zillow: https://www.zillow.com/home-values/city/$ZIP/"
echo "  3. Realtor.com: https://www.realtor.com/local/$ZIP"
echo ""
echo "After collecting data, run:"
echo "  python3 scripts/velocity-score-calculator.py <dom> <absorption> <pending_pct> <list_sale_pct> <price_cut_pct>"
echo ""
echo "Save output to: $OUTPUT_FILE"
```

## Example Prompts

**Weekly Market Briefing:**
```
Generate a Market Velocity Report for [CITY/ZIP] for the week of [DATE].
Use Redfin and Zillow data. Calculate velocity score and give me a 2-sentence 
summary I can send to a client. Is this a good time to be aggressive with offers?
```

**Multi-Market Comparison:**
```
Compare market velocity for these three zip codes: [ZIP1], [ZIP2], [ZIP3].
Score each on a 1-10 scale using DOM, absorption, pending ratio, and list/sale ratio.
Which market has the best buy timing for an investor looking for deals?
```

**Client-Ready Update:**
```
Write a brief market velocity update for [CITY] that I can share with my buyer client.
Keep it under 150 words, plain language, no jargon. Tell them: how fast things are moving,
whether they need to act urgently, and one piece of action advice.
```

## Integration Notes
- **Automation**: Schedule weekly via cron → post to Slack #daily-brief + save to Notion
- **Data Sources**: Redfin Data Center (primary), Zillow Research, Realtor.com
- **Dashboard**: Output JSON feeds Brookhaven portal market intelligence card
- **Archive**: Save each report to `reports/market-velocity/[ZIP]-[YYYY-WW].md`
- **Frequency**: Weekly for tracked markets; on-demand for deal evaluation

## Related Skills
- #21 Neighborhood Price Trend Analyzer — price trend context for velocity data
- #22 Days on Market Tracker — detailed DOM breakdown beyond the summary stat
- #23 New Construction Impact Analyzer — supply side context for velocity signals
- #20 Competitor Flip Tracker — investor activity driving velocity in a market
