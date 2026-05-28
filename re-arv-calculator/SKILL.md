# Skill: AI ARV Calculator (#12)

## Description
Calculate After Repair Value (ARV) from a set of comps or property details. Goes beyond a simple median — applies adjustments for size, condition, location, and amenities to deliver a defensible ARV investors can take to lenders and partners.

**Use when:** Underwriting a flip or wholesale deal, presenting to a hard money lender, setting your MAO, or stress-testing an existing offer.

## Inputs
- Subject property: address, beds/baths, sqft, year built, condition
- Comps (paste in raw data from Comp Pull skill or Zillow/Redfin)
- Rehab scope (light / medium / full gut) — for condition adjustment
- Target market (buyer pool: retail, investor, rental)

## Outputs
- Adjusted ARV (primary number)
- Confidence band (low / mid / high)
- Adjustment breakdown (what added or subtracted value)
- Lender-ready ARV summary paragraph
- MAO at 65%, 70%, 75% LTV

## Steps

### Step 1 — Input Collection
Collect subject property details:
```
Address: ___________
Beds/Baths: ___ / ___
Sqft: ___
Year Built: ___
Garage: Y/N
Basement: Y/N / Finished
Pool: Y/N
Lot Size: ___ sqft
Current Condition: [Distressed / Fair / Good / Renovated]
After Rehab Condition: [Good / Excellent]
```

### Step 2 — Comp Normalization
For each comp, calculate base $/sqft and flag outliers:
```
Comp $/sqft = Sold Price ÷ Sqft

Flag as outlier if:
  - More than 20% above or below median $/sqft
  - Sold more than 12 months ago (discount by 0.5%/month in appreciating market)
  - Significantly different sqft (>25% variance)
  - Different property type (condo vs SFR)
```

### Step 3 — Adjustments (per comp vs subject)
Apply standard adjustment grid:

| Feature | Adjustment |
|---------|------------|
| Each 100 sqft difference | ±$3,000–$6,000 (market dependent) |
| Garage (subject has, comp doesn't) | +$5,000–$8,000 |
| Extra bathroom | +$4,000–$6,000 |
| Pool | +$8,000–$15,000 (sunbelt), less in Midwest |
| Year built (each decade newer) | +$2,000–$5,000 |
| Finished basement per 100 sqft | +$25–$50/sqft |
| Corner lot premium | +$3,000–$5,000 |
| Busy road discount | -$5,000–$15,000 |

### Step 4 — Adjusted ARV Calculation
```
For each comp:
  Adjusted Sale Price = Sold Price ± Adjustments

Adjusted ARV = Weighted average of adjusted comps
  (Weight recent sales more heavily: 6mo = 1.0x, 7-12mo = 0.8x)
```

### Step 5 — Deliver ARV Report

```
🏠 ARV ANALYSIS — [Address]

SUBJECT PROPERTY:
  [Beds]/[Baths] | [Sqft] sqft | Built [Year] | [Features]
  Post-Rehab Condition: [Good/Excellent]

COMP ADJUSTMENTS:
  Comp 1 ([Address]): $[Sold] → Adjusted $[X] (+/- [adjustments])
  Comp 2 ([Address]): $[Sold] → Adjusted $[X] (+/- [adjustments])
  Comp 3 ([Address]): $[Sold] → Adjusted $[X] (+/- [adjustments])

ARV ESTIMATE:
  Conservative: $[X]
  Primary ARV:  $[X]   ← Use this
  Optimistic:   $[X]

OFFER THRESHOLDS (post-repair):
  65% LTV (fix & flip / lender): $[X]
  70% LTV (wholesale MAO):       $[X]
  75% LTV (retail buyer max):    $[X]

LENDER SUMMARY:
  "Based on [N] comparable sales within [X] miles sold in the last 
  [X] months, the estimated After Repair Value of [Address] is 
  approximately $[X]. The subject property, upon completion of 
  planned renovations, is expected to be in [Good/Excellent] 
  condition comparable to the cited sales."
```

## Example Prompts

**Standard ARV:**
> "Here are 4 comps I pulled. Calculate my ARV for 2201 32nd St, Lubbock TX — 3/1, 1,100 sqft, no garage."

**Lender-ready:**
> "I need an ARV report I can send to my hard money lender. Subject is 3/2, 1,400 sqft. Comps below."

**Quick MAO:**
> "ARV is $185k, repairs are $40k. What's my MAO at 70%?"

## Quick MAO Formula
```
MAO = (ARV × 0.70) - Repairs - Your Profit/Fee

Conservative flip:  (ARV × 0.65) - Repairs
Wholesale standard: (ARV × 0.70) - Repairs - Assignment Fee ($5k-$15k)
Aggressive retail:  (ARV × 0.75) - Repairs
```

## Integration Notes
- Feeds into: **Purchase Agreement Generator** (#34), **LOI Writer** (#35)
- Uses output from: **Comp Pull** (#11)
- Works with: **Rehab Budget Tracker** (#50) — plug in actual repair bids
- GHL: Paste ARV into custom deal field in your pipeline
