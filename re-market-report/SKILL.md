# Skill: Market Report Generator (#99)

## Description
Generate local real estate market reports for credibility, marketing, and investment timing. Reports can be shared with sellers (builds authority), sent to investors (shows market expertise), or used internally for acquisition strategy.

## Trigger Phrases
- "market report"
- "generate market report"
- "local market update"
- "what's the market doing"
- "market analysis for [city]"
- "real estate market report"
- "neighborhood report"

## What This Skill Does
1. **Researches current market data** via web search
2. **Structures a professional market report** for the target area
3. **Tailors content** for the intended audience (seller, investor, internal)
4. **Formats with RE Reset branding** and uploads to Drive

## Market Data Sources (Free/Available)
1. **Zillow Research** — zillow.com/research (median prices, days on market, inventory)
2. **Realtor.com Market Trends** — realtor.com/research/data
3. **Redfin Data Center** — redfin.com/news/data-center
4. **Federal Reserve Economic Data (FRED)** — fred.stlouisfed.org (interest rates, housing starts)
5. **Local MLS data** — ask Jake if he has access
6. **Web search** — use web_search tool for recent news and stats

## Report Formats

### Format A: Seller-Facing Market Report
**Purpose:** Build credibility with motivated sellers. Show you know the market.
**Audience:** Homeowners considering selling
**Tone:** Educational, not salesy

Structure:
1. Market Snapshot (1-2 paragraphs — what's happening locally)
2. Key Stats (median price, days on market, list-to-sale ratio, inventory months)
3. What This Means for Sellers (their options in this market)
4. Why Working with an Investor Makes Sense (if market is slow/distressed)
5. RE Reset intro (brief — who we are, how we help)
6. Call to action (get a no-obligation offer)

### Format B: Investor-Facing Market Report
**Purpose:** Demonstrate market expertise to JV partners and private lenders
**Audience:** Capital partners evaluating opportunities
**Tone:** Data-driven, analytical

Structure:
1. Executive Summary (investment thesis for this market)
2. Market Overview (geography, economy, population trends)
3. Real Estate Metrics (prices, rents, cap rates, vacancy rates)
4. Supply & Demand Dynamics (permits, inventory, absorption rate)
5. Investment Strategy Fit (why flips/rentals/wholesale works here now)
6. Risk Factors (honest assessment)
7. Opportunity Areas (specific neighborhoods or property types)
8. Data Sources

### Format C: Internal Market Brief
**Purpose:** Quick internal reference for acquisition decisions
**Audience:** Jake and team
**Tone:** Concise, direct

Structure:
1. Market: [City, State]
2. Strategy fit: [Flip / Rental / Wholesale — and why]
3. Key metrics: median price, avg DOM, avg rent, cap rate estimate
4. Recent trend: [Up / Down / Flat] + brief note
5. Watch zones: [Neighborhoods or zip codes to focus on]
6. Red flags: [Any concerning trends]
7. Sources + Date

## Market Metrics Template

```
MARKET: [City, County, State]
REPORT DATE: [Date]
DATA PERIOD: [Month/Quarter/Year]

PRICE DATA
  Median Home Price:          $________
  Price Change (YoY):         ±____%
  Median Price/SqFt:          $________
  Price Range (typical):      $_____ – $_____

ACTIVITY
  Days on Market (avg):       ____
  Days on Market (change):    ±____ days YoY
  Homes Sold (monthly):       ____
  List-to-Sale Price Ratio:   ____%

INVENTORY
  Active Listings:            ____
  Months of Supply:           ____ months
  New Listings (monthly):     ____
  Change in Inventory:        ±____%

RENTAL MARKET
  Median Rent (SFR):          $____/mo
  Median Rent (MF):           $____/mo
  Vacancy Rate:               ____%
  Rent Growth (YoY):          ±____%

ECONOMIC INDICATORS
  Population Trend:           Growing / Stable / Declining
  Major Employers:            ____________
  Unemployment Rate:          ____%
  New Construction Permits:   ____
```

## Data Gathering Steps

1. **Search for recent data:**
```
web_search: "[city] real estate market report [year]"
web_search: "[city] median home price [month year]"
web_search: "[city] days on market homes [year]"
web_search: "[county] rental market statistics [year]"
```

2. **Check Zillow/Redfin directly:**
```
web_fetch: https://www.zillow.com/[city]-[state]/home-values/
web_fetch: https://www.redfin.com/city/[id]/[state]/[city]/housing-market
```

3. **Fill in what's available.** Flag any data points that couldn't be verified.

## Usage Instructions

**Step 1: Identify scope**
Ask: "Which market? What's this report for — seller outreach, investor pitch, or internal use?"

**Step 2: Research**
Use web_search and web_fetch to pull current stats. Focus on recency — data should be <90 days old when possible.

**Step 3: Draft report**
Use the appropriate format template. Lead with a compelling narrative, support with data.

**Step 4: Add RE Reset positioning (for external reports)**
Include 1 paragraph positioning RE Reset as local experts who can move fast in any market condition.

**Step 5: Format and deliver**
- RE Reset branding (terracotta headings, dark green accents)
- Save as `.docx`
- Upload to Drive → Clawd Output
- Share link

## Notes
- Always cite data sources with dates — credibility depends on accuracy
- If data is unavailable, say "data unavailable as of [date]" — don't fabricate numbers
- Seller-facing reports: keep it simple, avoid jargon
- Investor-facing reports: go deeper, show analytical rigor
- Refresh quarterly at minimum — stale market data damages credibility
- If Jake gives you a specific market, check if we've done one before (search Drive/workspace first)
