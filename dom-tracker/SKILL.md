---
name: dom-tracker
description: Track Days on Market (DOM) trends by submarket to gauge demand strength and identify pricing opportunities. Pulls DOM data by ZIP, property type, and price range from MLS-adjacent sources. Use when an investor needs to price a flip correctly, evaluate how fast a market moves, or identify submarkets where listings are sitting. Triggers on: days on market, DOM trends, how long are homes sitting, pricing strategy, absorption, how fast are homes selling, market speed by zip.
---

# DOM Tracker

Tracks Days on Market trends across submarkets to reveal where demand is strong, where it's softening, and how to price for maximum velocity. Essential for flippers timing exits and investors evaluating hold risk.

## Inputs

| Field | Required | Description |
|-------|----------|-------------|
| market | Yes | City, metro, or specific ZIP code(s) |
| property_type | No | SFR, condo, multi-family, all (default: SFR) |
| price_range | No | e.g., "$150k-$350k" — segment the analysis |
| lookback | No | 30, 60, or 90 days (default: 30) |

## Key Metrics Defined

| Metric | Definition | Why It Matters |
|--------|-----------|----------------|
| DOM | Days from list date to accepted offer | Demand signal — lower = hotter |
| CDOM | Cumulative DOM (including re-lists) | True market time — harder to manipulate |
| Avg DOM | Mean DOM across all sales in period | Overall market speed |
| Median DOM | Middle value (outlier-resistant) | Better measure than avg for skewed data |
| DOM Trend | Δ vs. prior period | Direction the market is moving |
| List-to-Pending Ratio | % of listings going pending per week | Absorption proxy |
| Price Reduction % | % of listings with at least 1 price cut | Seller desperation signal |

## Process

### Step 1 — Pull DOM Data from MLS-Adjacent Sources

**Redfin (best free source for DOM):**
```
web_fetch: https://www.redfin.com/zipcode/[ZIP]/housing-market
web_fetch: https://www.redfin.com/city/[city-id]/[state]/[city]/housing-market
```
Extract: "Median Days on Market" for current and prior periods

**Zillow Market Overview:**
```
web_fetch: https://www.zillow.com/[city]-[state]/home-values/
web_search: "[ZIP]" median days on market [current month year] zillow OR redfin
```

**Realtor.com Market Trends:**
```
web_fetch: https://www.realtor.com/realestateandhomes-search/[City_ST]/type-single-family-home/pg-1/sort-date-newest/
web_fetch: https://www.realtor.com/local/[City_ST]
```
Look for "Median days on market" in the local market stats section.

**Homes.com / HomesUSA.com DOM Reports:**
```
web_search: site:homesusa.com "[city state]" days on market [current year]
```
HomesUSA publishes weekly DOM reports by metro — excellent source.

**Altos Research (via web_search):**
```
web_search: "[city]" "days on market" "altos research" [current month]
web_search: altos research [city] market action index [current year]
```

### Step 2 — Break Down by ZIP Code

For each ZIP in the target market:
- Pull individual ZIP-level DOM from Redfin:
  `https://www.redfin.com/zipcode/[ZIP]/housing-market`
- Note: Redfin shows this as "Median Days on Market" with trend arrow
- Record: current DOM, prior period DOM, direction indicator

If Redfin doesn't have ZIP-level data, use:
```
web_search: "[ZIP code]" median days on market sold homes [current month year]
```

### Step 3 — Segment by Price Range (if requested)

Price-range segmentation requires looking at sold listings:
```
web_fetch: https://www.redfin.com/zipcode/[ZIP]/filter/min-price=[min],max-price=[max],include=sold-3mo
```

From the sold results, manually sample or estimate:
- Count listings with DOM < 14 (fast sales)
- Count listings with DOM 14-30 (normal)
- Count listings with DOM 30-60 (slow)
- Count listings with DOM > 60 (stale)
- Estimate weighted average

### Step 4 — Calculate Absorption Rate

```
Monthly Absorption Rate = Homes Sold / Active Listings × 100
```

Pull active listings count + monthly sales from Redfin market page.

Absorption by price range (if segmenting):
- Homes in price range pending/sold last 30 days ÷ active in price range = absorption rate

### Step 5 — Identify DOM Trends

Compare current period vs. prior period (Redfin shows both):
- **Falling DOM**: demand increasing, market heating
- **Rising DOM**: demand weakening, buyers pulling back
- **Flat DOM**: stable market conditions

Flag significant moves:
- DOM change > 7 days = meaningful shift
- DOM change > 14 days = significant trend change
- DOM doubling = market reversal signal

### Step 6 — Generate Pricing Recommendations

Based on DOM data and absorption:
```
If Avg DOM < 14 days:
  → Price at or above list. Market is absorbing fast. Don't underprice.

If Avg DOM 14-30 days:
  → Price at market. Standard pricing strategy. Slight room for negotiation.

If Avg DOM 30-60 days:
  → Price 2-5% below comparable actives. Need to stand out.

If Avg DOM > 60 days:
  → Price 5-10% below market. Competition is stale. Value positioning required.

If Avg DOM rising week-over-week:
  → Front-load your exit. Price slightly aggressive early rather than chasing market down.
```

## Data Sources

| Source | URL | DOM Coverage |
|--------|-----|-------------|
| Redfin Housing Market | https://www.redfin.com/[city]/housing-market | City + ZIP level |
| HomesUSA Weekly Reports | https://www.homesusa.com/blog/category/national-weekly-market-reports/ | Metro DOM weekly |
| Realtor.com Local | https://www.realtor.com/local/[City_ST] | Metro DOM |
| Zillow Home Values | https://www.zillow.com/[city]/home-values/ | Metro trend |
| Altos Research | https://www.altosresearch.com | ZIP + price tier (paid) |
| ShowingTime Insights | https://www.showingtime.com/blog/ | Showing demand proxy |

## Output Format

```
📅 DOM TRACKER REPORT
[Market/ZIPs] | [Property Type] | [Price Range if filtered]
Period: Last [X] Days | Generated [Date]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 MARKET OVERVIEW

                     Current Period   Prior Period    Trend
─────────────────────────────────────────────────────────────
Avg DOM:             [X] days         [X] days        [↑/→/↓] [+/-X]
Median DOM:          [X] days         [X] days        [↑/→/↓] [+/-X]
Absorption Rate:     [X]%             [X]%            [+/-X%]
Months Inventory:    [X.X]            [X.X]           [+/-X]
Price Reductions:    [X]% of active   [X]%            [+/-X%]
Active Listings:     [X]              [X]             [+/-X%]
Pending:             [X]              [X]             [+/-X%]
Sold:                [X]              [X]             [+/-X%]

Overall DOM Trend: [🔴 RISING / 🟡 FLAT / 🟢 FALLING]

📍 DOM BY ZIP CODE

ZIP     Avg DOM    Median DOM    Trend    Absorption    Classification
────────────────────────────────────────────────────────────────────
[ZIP]   [X] days   [X] days      [↓]      [X]%          🔥 Fast
[ZIP]   [X] days   [X] days      [→]      [X]%          ♨️ Normal
[ZIP]   [X] days   [X] days      [↑]      [X]%          🧊 Slow
[ZIP]   [X] days   [X] days      [↑]      [X]%          ⚠️ Stale

📊 DOM DISTRIBUTION (Current Period)

<7 days:     [X]% of sales   (instantly absorbed)
7-14 days:   [X]% of sales   (hot demand)
14-30 days:  [X]% of sales   (normal)
30-60 days:  [X]% of sales   (soft)
60-90 days:  [X]% of sales   (slow)
90+ days:    [X]% of sales   (stale — price problem or condition)

[PRICE RANGE BREAKDOWN if requested]

$[X]-$[X]:   Avg DOM [X] days | Absorption [X]% | [Hot/Normal/Slow]
$[X]-$[X]:   Avg DOM [X] days | Absorption [X]% | [Hot/Normal/Slow]
$[X]+:       Avg DOM [X] days | Absorption [X]% | [Hot/Normal/Slow]

Note: [Price range where demand is weakest — highest risk for flippers]

💰 PRICING RECOMMENDATIONS

Based on current DOM data for [Market]:

For listings in [fastest ZIP]:
→ [Specific pricing strategy — e.g., "Price at ask. Market clears in <14 days. 
   Do not leave money on table with below-market pricing."]

For listings in [slowest ZIP]:
→ [Specific pricing strategy — e.g., "Price 3-5% below recent comps. 
   DOM trending up. Buyers have options. Need to stand out."]

General Market Posture: [Aggressive / At-Market / Discounted]

⚡ DOM INTELLIGENCE SUMMARY
[3-4 sentences: Where is the market heating/cooling? Which price bands 
are moving vs sitting? What does rising/falling DOM mean for exit timing 
and hold risk? Any divergence between ZIPs worth noting?]

📅 WATCH LIST FOR NEXT REPORT
• [ZIP] — DOM rising 3 weeks straight. Monitor for trend break.
• [Price range] — absorption weakening. Adjust exit pricing if holding here.
• [Any ZIP showing unusually fast or slow movement vs prior reports]
```

## DOM Classification Reference

| Avg DOM | Classification | Market Condition | Investor Implication |
|---------|---------------|-----------------|---------------------|
| <7 days | 🔥 Hyper-fast | Extreme seller's market | Price at ask or above. Instant offers. |
| 7-14 | 🔥 Fast | Hot seller's market | Price at ask. Multiple offers likely. |
| 15-21 | ♨️ Active | Warm market | Price at market. Normal negotiation. |
| 22-30 | ♨️ Normal | Balanced | Price at market. Moderate negotiation. |
| 31-45 | 🌡️ Softening | Neutral to buyer | Price 2-3% below. Stage well. |
| 46-60 | 🌡️ Slow | Buyer's market | Price 3-5% below. Marketing matters. |
| 61-90 | 🧊 Stale | Weak demand | Price 5-8% below comps. Problem price tier. |
| 90+ | 🧊 Distressed | Broken market | Deep discount or hold. Re-evaluate exit. |

## Notes

- Redfin DOM is for accepted offer date, not list date — slightly understates true market time
- "New to Market" DOM resets when a listing is canceled and re-listed — CDOM is more accurate
- Price reductions >5% of asking typically signal a DOM problem developing before DOM data catches up
- Always compare DOM in the target price tier — luxury DOM and entry-level DOM diverge significantly
- Fastest way to get ZIP-level DOM: Redfin housing-market page for each ZIP (30 seconds each)
- If DOM is rising but prices are also rising, it's a mixed signal — inventory increasing with demand
