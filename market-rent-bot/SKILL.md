---
name: market-rent-bot
description: Estimate market rent for a subject property by scraping Rentometer, Zillow rentals, and Craigslist. Outputs rent range (low/median/high), comparable rentals list, and rent-to-price ratio. Use when underwriting a rental, BRRRR, or buy-and-hold deal.
---

# Market Rent Bot (Skill: market-rent-bot)

Estimate the realistic monthly rent for a subject property based on current rental listings and recent rental comps in the area. Pulls data from Zillow rentals, Craigslist, and Rentometer to generate a low/median/high rent range and key ratios.

## Use Cases
- Underwrite a buy-and-hold or BRRRR deal
- Validate a property manager's rent estimate
- Check rent-to-price ratio before submitting an offer
- Build a rental income projection for an investor presentation

## Inputs Required

| Input | Required | Example |
|---|---|---|
| Subject address | Yes | 1234 Maple St, Phoenix AZ 85001 |
| Bedrooms | Yes | 3 |
| Bathrooms | Yes | 2 |
| Sqft | Yes | 1,400 sqft |
| Property type | No | SFR (default), condo, townhouse, duplex unit |
| Condition / amenities | No | Fully updated, washer/dryer, garage |
| Purchase price (for ratio calc) | No | $285,000 |

## Process

### Step 1 — Rentometer Search
Rentometer aggregates rental data by ZIP and bedroom count. Start here for a quick baseline.

```
web_fetch: https://www.rentometer.com/analysis/new?address=1234+Maple+St+Phoenix+AZ+85001&bedrooms=3&bathrooms=2&building_type=single_family
```

If direct fetch is blocked:
```
web_search: rentometer 3 bedroom Phoenix AZ 85001 average rent 2024
```

Extract: average rent, median rent, low/high range, sample size, percentile bands.

### Step 2 — Zillow Rentals Search
Search Zillow for active rental listings matching the subject profile.

```
web_fetch: https://www.zillow.com/phoenix-az/rentals/?beds=3&baths=2
web_search: site:zillow.com "for rent" "Phoenix AZ 85001" 3 bed 2 bath
```

For each listing extract:
- Address
- Monthly rent
- Beds/baths
- Sqft (if listed)
- Amenities (garage, laundry, AC, pets)
- Distance from subject (estimate)

Collect 5–10 active listings. Active listings show ceiling — what landlords are asking. Use for high-end of range.

### Step 3 — Craigslist Rental Search
Craigslist often shows lower-priced rentals and actual leased rates.

```
web_fetch: https://phoenix.craigslist.org/search/apa?bedrooms=3&bathrooms=2&postal=85001&search_distance=2
web_search: site:craigslist.org phoenix "3br" "2ba" rent 2024
```

Extract same fields as Zillow. Craigslist reflects the actual rental market floor.

### Step 4 — Facebook Marketplace (Optional)
```
web_search: facebook marketplace phoenix AZ 3 bedroom 2 bathroom for rent 2024
```

Useful for off-market rentals and smaller landlord pricing. Cross-reference with Zillow/Craigslist.

### Step 5 — Build Rental Comp Table
Compile all comps into a clean table. Remove outliers (>40% above or below median).

Calculate:
- **Median rent** = middle value of all comp rents
- **Average rent** = sum / count
- **Low (25th percentile)**
- **High (75th percentile)**
- **Rent per sqft** = rent / sqft (useful for sqft-adjusted estimates)

### Step 6 — Adjust for Subject Property
Make qualitative adjustments to the median based on subject's specific features:

| Feature vs. Comps | Adjustment |
|---|---|
| Subject fully updated vs. dated comps | +$50–$150/mo |
| Subject has garage, comps don't | +$75–$125/mo |
| Subject has W/D hookups or in-unit laundry | +$50–$100/mo |
| Subject is smaller than comp average | -$25–$75/mo per 100 sqft difference |
| Subject on busy road or unfavorable location | -$50–$100/mo |

### Step 7 — Calculate Rent-to-Price Ratio (if purchase price provided)
```
Gross Rent Multiplier (GRM) = Purchase Price / Annual Rent
Monthly Rent-to-Price Ratio = Monthly Rent / Purchase Price × 100
```

1% rule threshold: Monthly Rent ≥ 1% of Purchase Price (e.g., $2,850/mo on $285K)

### Step 8 — Summarize Estimate
Output the final rent range with confidence note.

## Output Format

### Market Rent Summary
- **Subject:** 1234 Maple St, Phoenix AZ 85001 | 3bd/2ba | 1,400 sqft | SFR
- **Search Date:** [date]
- **Comp Pool:** 8 active/recent rentals within 1-mile radius

### Rent Range
| Metric | Value |
|---|---|
| Low (25th pct) | $1,750/mo |
| Median | $1,950/mo |
| High (75th pct) | $2,150/mo |
| Average | $1,960/mo |
| Estimated Subject Rent | **$1,950–$2,000/mo** |

### Comparable Rentals

| # | Address | Rent/Mo | Beds/Baths | Sqft | $/Sqft | Source | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 1210 Maple St | $1,950 | 3/2 | 1,380 | $1.41 | Zillow | Updated kitchen |
| 2 | 901 Oak Ave | $1,800 | 3/2 | 1,300 | $1.38 | Craigslist | Original condition |
| 3 | 1600 Elm Dr | $2,100 | 3/2 | 1,450 | $1.45 | Zillow | Full remodel, garage |
| 4 | 740 Birch Ln | $1,950 | 3/2 | 1,420 | $1.37 | Rentometer | — |

### Rent-to-Price Analysis (if purchase price = $285,000)
| Metric | Value |
|---|---|
| Monthly Rent Estimate | $1,975/mo |
| Annual Gross Rent | $23,700 |
| Gross Rent Multiplier | 12.0x |
| Rent-to-Price Ratio | 0.69% |
| 1% Rule Threshold | $2,850/mo required |
| 1% Rule Met? | No — below threshold |

**Interpretation:** At $285K purchase, the 1% rule is not met. Property likely works as a buy-and-hold only with strong appreciation thesis or significant value-add to force higher rents.

## Error Handling

**Too few comps (< 4):**
- Expand search to 2-mile radius
- Loosen bed filter to ±1 bed
- Search adjacent ZIP codes
- Flag: "Thin rental data — estimate carries higher uncertainty"

**Rentometer blocked or no data:**
- Skip to Zillow + Craigslist as primary sources
- Note: "Rentometer data unavailable — estimate based on active listing comps only"

**Wide range (>$500 spread):**
- Investigate outliers — luxury unit in the pool? Distressed/undesirable unit?
- Remove outliers and restate range
- Flag: "High variance in rental market — subject rent depends heavily on finish level"

**Stale listings (listed >60 days):**
- Flag as "may not reflect cleared market" — landlords asking vs. what tenants pay
- Give preference to recently leased comps if available

## Notes
- Active listings show what landlords are asking. Actual leased rates are usually 3–7% lower in a balanced market.
- In a landlord's market (low vacancy), active listing prices may be achievable.
- Always note the condition of comps vs. the subject — condition drives rent more than sqft in many markets.
- For BRRRR analysis, use conservative rent (25th percentile) for DSCR calculation, median for IRR projections.
- Pass rent estimate to `quick-underwrite` or `cash-offer-analyzer` for full deal analysis.
