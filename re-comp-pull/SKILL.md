# Comp Pull Bot — Skill #11

**Description:** Pull and analyze comparable sales (comps) for any property to support ARV estimation. Uses structured criteria to select, filter, and adjust comps by distance, square footage, age, condition, and bed/bath count. Outputs a formatted comp grid ready for underwriting.

## Inputs Required
- **Subject property address** (full address)
- **Property details:** beds, baths, square footage, year built, condition (A/B/C/D)
- **Target comp radius:** default 0.5 mile (expand to 1 mile if <3 comps)
- **Lookback period:** default 6 months (expand to 12 months if <3 comps)
- **Data source:** PropStream / MLS / Redfin / Zillow (user specifies or defaults to Redfin)

## Outputs
- Comp grid: address, sale price, $/sqft, beds/baths, sqft, year built, sale date, distance, adjustments
- Adjusted comp values with reasoning
- Suggested ARV range (low / mid / high)
- Confidence level (High / Medium / Low) based on comp quality

## Steps

### 1. Gather Subject Property Details
Ask user for all inputs listed above. If address only provided, use web search to find property details from Zillow, Redfin, or county assessor.

### 2. Pull Comps
Search for recent sales matching these criteria:
- **Distance:** Within 0.5 mile of subject (expand to 1 mile if needed)
- **Sale date:** Within 6 months (expand to 12 months if needed)
- **Size:** Within ±20% of subject square footage
- **Style:** Same property type (SFR, townhome, etc.)
- **Beds:** Within ±1 bed of subject
- **Condition:** Prefer similar condition; note and adjust if different

**Sources to search (in order of reliability):**
1. Redfin — `https://www.redfin.com/` (search sold homes, filter by date/distance)
2. Zillow — `https://www.zillow.com/` (sold tab)
3. Realtor.com — sold homes
4. County assessor/recorder website for the relevant county

Aim for **3-6 comps minimum**. Discard obvious outlier sales (REO distress, family transfer, partial interest).

### 3. Build Comp Grid
For each comp, record:
```
Address | Sale Price | $/sqft | Beds/Baths | Sqft | Year Built | Sale Date | Distance | Notes
```

### 4. Apply Adjustments
Apply adjustments for material differences from subject property:

| Factor | Adjustment Rule |
|--------|----------------|
| Square footage | $50-100/sqft for difference beyond ±10% |
| Beds/baths | $5,000-10,000 per bed/bath difference |
| Year built | $2,000-5,000 per decade difference |
| Condition | A: +10%, B: +5%, C: 0%, D: -10% vs subject |
| Garage | $10,000-20,000 for presence/absence |
| Pool | $5,000-15,000 depending on market |
| Lot size | Minimal in dense markets; $5,000-15,000/acre rural |

**Note:** These are starting points. Always defer to local market knowledge. Flag comps requiring >15% total adjustment as weak comps.

### 5. Calculate ARV Range
```
Adjusted comp values: [list each]
Average adjusted value: $X
Median adjusted value: $Y

ARV Range:
- Conservative (low): Use lowest 2-3 adjusted comps
- Mid: Weighted average of all adjusted comps
- Aggressive (high): Use highest 2-3 adjusted comps

Recommended ARV: [mid value, rounded to nearest $5,000]
Confidence: High (5+ strong comps) / Medium (3-4 comps, minor adjustments) / Low (<3 comps or large adjustments)
```

### 6. Output Comp Grid
Present as a clean table with:
- All comps listed
- Adjustments shown
- ARV range summary
- Confidence rating
- Key notes/flags

## Example Prompt
```
Pull comps for: 1234 Main St, Denver CO 80205
Subject: 3 bed / 2 bath, 1,450 sqft, built 1965, C condition (needs full rehab)
Use Redfin. 6 month lookback, 0.5 mile radius.
```

## Scripts

### comp-grid-formatter.md
Use this template for the output table:

```
COMP ANALYSIS — [Subject Address]
Generated: [Date]
Subject: [Beds]BR/[Baths]BA | [Sqft] sqft | Built [Year] | [Condition] Condition

COMPARABLE SALES:
#  | Address                 | Sale Date | Sale $ | $/sqft | Beds/Ba | Sqft  | Dist   | Adj $    | Notes
1  | 456 Oak Ave             | 01/15/26  | 285,000| $197   | 3/2     | 1,450 | 0.3 mi | 285,000  | Near match
2  | 789 Elm St              | 11/20/25  | 310,000| $207   | 3/2     | 1,500 | 0.4 mi | 302,500  | +50 sqft adj
3  | 321 Pine Rd             | 12/01/25  | 265,000| $187   | 3/1.5   | 1,420 | 0.5 mi | 272,000  | +.5ba adj

ADJUSTED VALUES: $285,000 | $302,500 | $272,000
Average: $286,500
Median: $285,000

ARV RANGE:
Conservative: $272,000
Mid (Recommended): $285,000
Aggressive: $302,500

Confidence: MEDIUM (3 comps, minor adjustments)
```

### adjustment-calculator.py
```python
def calculate_adjustment(subject, comp):
    """Calculate comp adjustment vs subject property."""
    adj = 0
    notes = []
    
    # Square footage adjustment
    sqft_diff = subject['sqft'] - comp['sqft']
    if abs(sqft_diff) > subject['sqft'] * 0.1:
        sqft_adj = sqft_diff * 75  # $75/sqft midpoint
        adj += sqft_adj
        notes.append(f"Sqft adj: ${sqft_adj:,.0f}")
    
    # Bed adjustment
    bed_diff = subject['beds'] - comp['beds']
    if bed_diff != 0:
        bed_adj = bed_diff * 7500
        adj += bed_adj
        notes.append(f"Bed adj: ${bed_adj:,.0f}")
    
    # Bath adjustment
    bath_diff = subject['baths'] - comp['baths']
    if bath_diff != 0:
        bath_adj = bath_diff * 5000
        adj += bath_adj
        notes.append(f"Bath adj: ${bath_adj:,.0f}")
    
    # Condition adjustment
    condition_map = {'A': 0.10, 'B': 0.05, 'C': 0.0, 'D': -0.10}
    cond_adj = (condition_map[subject['condition']] - condition_map[comp['condition']]) * comp['price']
    adj += cond_adj
    if cond_adj != 0:
        notes.append(f"Condition adj: ${cond_adj:,.0f}")
    
    adjusted_price = comp['price'] + adj
    return adjusted_price, notes

# Example usage:
# subject = {'sqft': 1450, 'beds': 3, 'baths': 2, 'condition': 'C'}
# comp = {'price': 310000, 'sqft': 1500, 'beds': 3, 'baths': 2, 'condition': 'B'}
# adj_price, notes = calculate_adjustment(subject, comp)
```

## MAO Calculator (from comp-pull)

When repairs are known:
```
MAO = (ARV × 0.70) - Repairs - Assignment Fee

Example:
  ARV:          $185,000
  × 70%:        $129,500
  - Repairs:    - $45,000
  - Assign Fee: -  $5,000
  = MAO:         $79,500
```

## Example Prompts

**Basic:**
> "Pull comps for 1842 Sycamore Ave, Lubbock TX 79404 — 3/2, 1,200 sqft"

**With offer context:**
> "Pull comps for this address and tell me what offer I should make if repairs are $45k"

**Wholesaler version:**
> "What's the ARV on this house? I need to set my MAO."

## Integration Notes
- Works with **GHL CRM** — paste comp report into deal notes field
- Works with **AI ARV Calculator** skill (#12) — feed comps into it for deeper analysis
- Works with **Scope of Work Generator** (#48) — pair with rehab estimate to auto-calc MAO

## Notes
- Always note the data source for each comp
- Flag comps with >15% total adjustment as "weak" — use with caution
- In thin markets, expand radius before expanding time window
- Distressed sales (REO, probate, family transfer) should be excluded unless subject is also distressed
- When in doubt, use the conservative ARV for offer calculations
