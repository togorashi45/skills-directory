---
name: neighborhood-scoring
description: Score any neighborhood 1-100 for real estate investment potential. Evaluates schools, crime, income, population growth, job growth, permits, walkability, transit, and rent-to-price ratio. Produces a composite score with category breakdowns and an investment thesis. Use when an investor wants to evaluate a specific zip code or neighborhood before buying, or compare neighborhoods. Triggers on: neighborhood score, score this zip, investment potential, neighborhood analysis, is this a good neighborhood to invest, area analysis.
---

# Neighborhood Scoring

Produces a 1-100 investment potential score for any neighborhood or ZIP code, with detailed category breakdowns and a plain-English investment thesis.

## Inputs

| Field | Required | Description |
|-------|----------|-------------|
| location | Yes | Address, ZIP code, or neighborhood name + city |
| investor_type | No | flip, rental, BRRRR, short-term-rental (adjusts weights) |
| compare_to | No | Second ZIP/neighborhood to compare against |

## Scoring Categories & Weights

| Category | Default Weight | STR Weight | Flip Weight | Rental Weight |
|----------|---------------|------------|-------------|---------------|
| School Quality | 15% | 8% | 12% | 18% |
| Crime & Safety | 20% | 20% | 15% | 22% |
| Economic Health | 15% | 12% | 15% | 15% |
| Population Growth | 10% | 10% | 12% | 10% |
| Job Market | 10% | 8% | 10% | 12% |
| Permit Activity | 8% | 10% | 12% | 8% |
| Walkability/Transit | 7% | 15% | 5% | 7% |
| Rent-to-Price Ratio | 15% | 17% | 19% | 8% |

## Process

### Step 1 — School Quality (0-100)

**Source:** GreatSchools.org
```
web_fetch: https://www.greatschools.org/search/search.page?zip=[ZIP]
web_search: site:greatschools.org [ZIP] schools rating
```

Score schools in the ZIP:
- Average GreatSchools rating (1-10 scale × 10 = 0-100)
- Bonus: any 9-10 rated schools in area (+5 pts)
- Penalty: majority of schools rated 1-3 (-10 pts)

### Step 2 — Crime & Safety (0-100)

**Sources:**
```
web_fetch: https://crimegrade.org/safest-places-in-[city-state]/
web_fetch: https://www.neighborhoodscout.com/[state]/[city]/[zip]#rankings
web_search: "[ZIP code]" crime rate statistics
web_fetch: https://spotcrime.com/crimes#[lat],[lon],13
```

Score:
- CrimeGrade.org assigns A-F grades → convert: A+=95, A=88, B=75, C=60, D=40, F=20
- NeighborhoodScout crime index: lower = safer (invert: 100 - crime_index_percentile)
- Weight violent crime 2x vs property crime for rental; equal weight for flip

### Step 3 — Economic Health (0-100)

**Sources:**
```
web_fetch: https://www.census.gov/acs/www/data/data-tables-and-tools/
web_search: "[ZIP]" median household income census 2023
web_fetch: https://datausa.io/profile/geo/[zip]
```

Metrics:
- Median household income vs. national median ($74,755 as of 2023)
  - >150% national = 100 pts
  - 100-150% = 75 pts
  - 75-100% = 60 pts
  - 50-75% = 40 pts
  - <50% = 20 pts
- Poverty rate: <10% add 10pts, >20% subtract 10pts
- Income growth trend: +/- 5 pts based on 5-year trajectory

### Step 4 — Population Growth (0-100)

**Sources:**
```
web_fetch: https://datausa.io/profile/geo/[zip]
web_search: "[ZIP code]" population growth trend 2020 2023 census
web_fetch: https://www.bestplaces.net/zip-code/[full-zip-number]
```

Score:
- 5-year growth >5%: 90-100 pts
- 5-year growth 2-5%: 70-85 pts
- 5-year growth 0-2%: 50-65 pts
- Population decline: 10-40 pts (deeper decline = lower score)
- New apartment/condo developments announced: +5 pts (demand signal)

### Step 5 — Job Market (0-100)

**Sources:**
```
web_search: "[city]" unemployment rate [current year] bureau labor statistics
web_fetch: https://datausa.io/profile/geo/[zip]#economy
web_search: "[city] [county]" major employer announcements hiring 2024
```

Metrics:
- Local unemployment vs. national rate (4.1% benchmark)
  - 50%+ below national = 100 pts
  - At or near national = 60 pts
  - 50%+ above national = 20 pts
- Job diversity (multiple industries = more stable)
- Major employer announcements: +10 pts for each significant hiring announcement

### Step 6 — Permit Activity (0-100)

**Sources:**
```
web_search: "[city] building permits [current year] new construction"
web_fetch: https://www.census.gov/construction/bps/
web_search: "[city] permit portal" site:[city].gov
```

Score:
- New construction permits up YoY: 70-100 pts (supply coming = demand exists)
- Renovation permits high: 60-80 pts (investors active, area improving)
- Demolition heavy: 20-40 pts (area in transition — could be opp or decline)
- Little permit activity: 30-50 pts (stable but stagnant)

### Step 7 — Walkability & Transit (0-100)

**Sources:**
```
web_fetch: https://www.walkscore.com/score/[full-address-url-encoded]
web_search: site:walkscore.com "[city]" "[zip]" walk score transit score
```

Score directly from Walk Score (0-100 scale) and Transit Score (0-100):
- Final score = (Walk Score × 0.6) + (Transit Score × 0.4)

### Step 8 — Rent-to-Price Ratio (0-100)

**Sources:**
```
web_fetch: https://www.zillow.com/rental-manager/price-my-rental/
web_search: "[ZIP]" average rent 1 bedroom 2 bedroom 2024
web_fetch: https://www.apartments.com/[city]-[state]/[zip]/
web_fetch: https://www.rentometer.com
```

Calculate gross rent multiplier (GRM) and rent-to-price:
```
Monthly Rent / Home Price × 100 = Rent-to-Price %
```

Score:
- >1.0% (1% rule met) = 90-100 pts
- 0.8-1.0% = 70-85 pts
- 0.6-0.8% = 50-65 pts
- 0.4-0.6% = 30-45 pts
- <0.4% = 10-25 pts

### Step 9 — Composite Score

Apply weights per investor type, sum all category scores × weights.

Round to nearest whole number. Final score is 1-100.

## Output Format

```
🏘️ NEIGHBORHOOD SCORE REPORT
Location: [ZIP / Neighborhood, City, State]
Investor Type: [Flip / Rental / BRRRR / STR]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏆 COMPOSITE SCORE: [X]/100 — [GRADE]

Grade Scale: 85-100 = A (Prime) | 70-84 = B (Strong) | 
             55-69 = C (Decent) | 40-54 = D (Marginal) | <40 = F (Avoid)

📊 CATEGORY BREAKDOWN

Category              Score    Weight    Weighted
─────────────────────────────────────────────────
School Quality        [X]/100  15%       [X]
Crime & Safety        [X]/100  20%       [X]
Economic Health       [X]/100  15%       [X]
Population Growth     [X]/100  10%       [X]
Job Market            [X]/100  10%       [X]
Permit Activity       [X]/100   8%       [X]
Walkability/Transit   [X]/100   7%       [X]
Rent-to-Price         [X]/100  15%       [X]
─────────────────────────────────────────────────
COMPOSITE SCORE                         [X]/100

📍 KEY STATS
• Median Home Price: $[X]
• Median Rent (2BR): $[X]/mo
• Rent-to-Price Ratio: [X]%
• Median Household Income: $[X]
• Population Trend: [+/-X]% over 5 years
• Unemployment Rate: [X]%
• Walk Score: [X] | Transit Score: [X]
• Top School Rating: [X]/10 (GreatSchools)
• Crime Grade: [Letter]

✅ STRENGTHS
• [Top 2-3 things this neighborhood has going for it]

⚠️ RISKS
• [Top 1-2 concerns or weaknesses]

💡 INVESTMENT THESIS
[3-5 sentences answering: Is this a good investment neighborhood for 
this investor type? What strategy works best here? What's the exit? 
What should they watch out for?]

📊 COMPARISON (if requested)
[ZIP A] vs [ZIP B]
[Side-by-side key metrics]
Winner: [ZIP] — [one sentence why]
```

## Grade Interpretations

| Score | Grade | Investor Action |
|-------|-------|-----------------|
| 85-100 | A — Prime | Buy with confidence. Multiple exit strategies available. |
| 70-84 | B — Strong | Good fundamentals. Ideal for buy-and-hold. |
| 55-69 | C — Decent | Acceptable. Deal must be priced right. Know the risks. |
| 40-54 | D — Marginal | Proceed with caution. Flip-only or deep discount required. |
| <40 | F — Avoid | High risk. Exit strategy unclear. Pass unless exceptional deal. |

## Notes

- Data freshness: Census data can be 1-2 years old. Flag when using older data.
- Crime data varies by reporting agency — always cross-reference 2 sources
- Walk Score API: https://api.walkscore.com/score?format=json&address=[addr]&lat=[lat]&lon=[lon]&wsapikey=[key] (free tier available)
- GreatSchools data can be fetched via their API: https://www.greatschools.org/api/docs/ (free with registration)
- DataUSA.io is the fastest all-in-one Census source — always start there
- STR investors should weight walkability/transit heavily and verify local STR ordinances separately
