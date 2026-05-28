---
name: arv-calculator
description: Calculate After Repair Value (ARV) using comparable sales with adjustments for sqft, beds/baths, condition, age, and lot size. Use after comp-pull to produce a defensible ARV estimate with confidence rating.
---

# ARV Calculator (Skill: arv-calculator)

Take raw comp data from `comp-pull` and apply systematic adjustments to produce a reliable After Repair Value estimate. Each comp is adjusted to match the subject property's characteristics. Output includes adjusted comp values, a weighted ARV, and a confidence level.

## Use Cases
- Calculate ARV before submitting a cash offer or LOI
- Validate a wholesaler's or agent's price claim
- Support hard money or private lender underwriting
- Back-calculate maximum allowable offer (MAO) using 70% rule

## Inputs Required

### Subject Property Details
| Input | Required | Example |
|---|---|---|
| Address | Yes | 1234 Maple St, Phoenix AZ 85001 |
| Sqft (heated/finished) | Yes | 1,400 sqft |
| Bedrooms | Yes | 3 |
| Bathrooms | Yes | 2 |
| Year built | Yes | 1987 |
| Lot size | No | 6,200 sqft |
| Property type | Yes | SFR |
| Condition after repair | Yes | Full rehab / Light rehab / Turnkey |
| Garage | No | 2-car attached |

### Comp Data (from comp-pull skill)
Minimum 3 comps, ideally 4–6. For each comp:
- Address, sale price, sqft, beds/baths, year built, sale date, distance, condition at sale

## Adjustment Grid

Use these dollar-per-unit adjustments to normalize each comp to the subject. These are starting defaults — adjust for local market conditions if known.

| Adjustment Factor | Method | Default Value |
|---|---|---|
| Sqft difference | $/sqft × diff | Use median $/sqft from comps |
| Extra bedroom | +/- per bed | +$8,000 / -$8,000 |
| Extra bathroom | +/- per bath | +$6,000 / -$6,000 |
| Half bath | +/- | +$3,000 / -$3,000 |
| Condition vs subject | % adjustment | See table below |
| Year built diff | $/year | $500/year (if >10yr gap) |
| Lot size diff | $/sqft land | $2–$5/sqft (market dependent) |
| Garage (add/remove) | Flat | +$10,000 / -$10,000 |

### Condition Adjustment Table
Subject property will be **fully rehabbed** (like-new retail condition). Adjust each comp based on its condition at time of sale:

| Comp Condition at Sale | Adjustment to Add |
|---|---|
| Fully updated / turnkey | $0 (no adjustment) |
| Light updates (kitchen/bath only) | +$10,000 – $20,000 |
| Original / dated (livable) | +$25,000 – $40,000 |
| Distressed / needs full work | +$50,000 – $80,000 |
| Foreclosure / estate sale | Exclude or heavily caveat |

## Process

### Step 1 — Load Comp Data
Pull from `comp-pull` output or accept user-provided comp table.

Confirm each comp has: sale price, sqft, beds, baths, year built, condition.

If year built or condition is missing:
```
web_search: "1240 Maple St Phoenix AZ" year built condition
web_fetch: https://www.zillow.com/homes/1240-Maple-St-Phoenix-AZ_rb/
```

### Step 2 — Calculate Gross Adjustment for Each Comp

For each comp, calculate adjustments line by line:

**Sqft Adjustment:**
- Difference = Subject sqft − Comp sqft
- Adjustment = Difference × Median $/sqft from comp pool
- Example: Subject 1,400 / Comp 1,520 = −120 sqft × $196 = −$23,520

**Bed/Bath Adjustment:**
- Subject 3bd/2ba, Comp 4bd/2ba → subtract $8,000 (comp has 1 extra bed)
- Subject 3bd/2ba, Comp 3bd/1ba → add $6,000 (comp has 1 fewer bath)

**Condition Adjustment:**
- If comp was dated/original condition and subject will be fully rehabbed → add $30,000 (mid-range)
- If comp was recently updated → $0

**Year Built Adjustment:**
- If gap > 10 years: Adjustment = Gap in years × $500
- Example: Subject 1987, Comp 1972 → +15 years × $500 = +$7,500 added to comp

**Lot Size Adjustment (optional):**
- Only apply if lot size difference > 2,000 sqft
- Adjustment = Lot diff sqft × $3 (conservative)

### Step 3 — Calculate Adjusted Sale Price Per Comp

```
Adjusted Price = Comp Sale Price + Sum of All Adjustments
```

Then calculate **Adjusted $/Sqft = Adjusted Price / Subject Sqft**

### Step 4 — Weight the Comps

Assign weights based on quality:

| Factor | Weight Boost |
|---|---|
| Sold within 90 days | +High |
| Sold 91–180 days | +Medium |
| Sold 181–365 days | +Low |
| Distance < 0.25 mi | +High |
| Distance 0.25–0.5 mi | +Medium |
| Distance 0.5–1.0 mi | +Low |
| Same beds/baths as subject | +High |
| Gross adjustment < 10% of sale price | +High (clean comp) |
| Gross adjustment > 20% of sale price | −Low (stretched comp) |

Sum the weights and calculate **Weighted Average Adjusted Price**.

### Step 5 — ARV Estimate and Confidence Level

**ARV = Weighted Average of Adjusted Comp Prices**

**Confidence Level:**

| Condition | Confidence |
|---|---|
| 4+ comps, all within 0.5 mi, sold <6 months, adjustments <15% | HIGH |
| 3+ comps, mixed proximity, adjustments <20% | MEDIUM |
| <3 comps, or adjustments >20%, or comp age >9 months | LOW |

## Output Format

### Subject Property Summary
- Address: 1234 Maple St, Phoenix AZ 85001
- Size: 1,400 sqft | 3bd/2ba | Built 1987 | SFR
- After-repair condition: Full retail rehab

### Comp Adjustment Table

| Comp | Sale Price | Sqft Adj | Bed Adj | Bath Adj | Condition Adj | Age Adj | Lot Adj | **Adjusted Price** | Adj $/Sqft |
|---|---|---|---|---|---|---|---|---|---|
| 1240 Maple St | $285,000 | +$23,520 | $0 | $0 | $0 | $0 | $0 | **$308,520** | $220.37 |
| 892 Oak Ave | $271,000 | +$3,920 | $0 | +$6,000 | +$25,000 | +$7,500 | $0 | **$313,420** | $223.87 |
| 1501 Elm Dr | $295,000 | -$23,520 | -$8,000 | $0 | $0 | $0 | $0 | **$263,480** | $188.20 |

### ARV Summary
- **Weighted ARV Estimate:** $302,000
- **ARV Range:** $263,000 – $313,000
- **Suggested ARV:** $300,000 (round down for conservatism)
- **Confidence Level:** MEDIUM
- **Reason:** 3 comps, one outlier after adjustment (Elm Dr, flagged)

### MAO Calculations (70% Rule)
- **70% ARV:** $210,000
- **70% ARV − Estimated Rehab:** $210,000 − $45,000 = **$165,000 max offer**

## Error Handling

**Gross adjustment exceeds 25% of sale price:**
- Flag comp as "stretched" — use with caution or exclude
- Note: "Comp 3 required $32K adjustment (>25% of sale price) — ARV may be unreliable"

**All comps have same condition as distressed subject:**
- Cannot accurately estimate ARV without at least 1 fully rehabbed comp
- Flag: "No retail comps found — ARV estimate is speculative. Recommend driving for comparable rehabbed sales."

**Wide ARV range (>$50K spread):**
- Note uncertainty: "High variance in comp pool — conservative ARV recommended for offer pricing"
- Use the lower quartile for MAO calculation

**Missing year built / condition:**
- Estimate from Zillow/Redfin listing description
- If unknown, skip that adjustment factor and note it in output

## Notes
- Always document your adjustment rationale. Lenders and partners will ask.
- When in doubt, be conservative. A wrong ARV costs more than a missed deal.
- Re-run this skill if market conditions shift significantly between offer and close.
- Pass ARV output directly to `cash-offer-analyzer` or `assignment-fee-calculator` for deal math.
