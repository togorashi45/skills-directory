# New Construction Impact Analyzer — Skill #23

## Description
Assess how new construction activity affects ARV, rental rates, and competitive positioning in a target submarket. New builds create both opportunity (rising area perception) and risk (rental supply glut, buyer preference shifts) — this skill quantifies the impact so investors make informed decisions.

## When to Use
- Evaluating a deal in a zip code with heavy new construction nearby
- Advising a client on rental rate sustainability (will new apartments tank rents?)
- Calibrating ARV assumptions when new construction comps are pulling prices up or down
- Market selection — identifying submarkets with healthy new build activity vs. oversupply risk
- Client reporting and Brookhaven portal market intelligence

## Inputs
- Target zip code, city, or specific neighborhood
- Property type of concern (SFR, MFR/apartments, both)
- Analysis goal: ARV impact, rental rate impact, or full overview
- Optional: specific property address to evaluate against nearby construction

## Outputs
- Permit volume trend (# new permits filed vs. 12 months prior)
- New construction pipeline (units permitted, under construction, completed)
- Impact assessment: ARV effect (positive / neutral / negative)
- Rental supply analysis: is new inventory a rental rate risk?
- Comparable adjustment guidance (how to adjust for new builds in comps)
- Signal: Green / Yellow / Red for investment confidence

## Steps

### Step 1 — Pull Permit Data
Primary data sources:
- **County Permit Portal** (search "[COUNTY] building permits portal"): Filter for residential new construction
- **ATTOM Building Permits API**: `/permit/detail` — filter by `permitType: new construction`, `propertyType: residential`
- **Zillow Research**: New Construction data by metro
- **Census Building Permits Survey** (census.gov/construction/bps): Monthly permit data by metro area
- **Permit.place or BuildZoom**: Aggregated permit data, searchable by zip

Prompt to use:
```
Pull all residential new construction building permits filed in [ZIP CODE / CITY] 
in the last 12 months. Separate by property type: SFR, duplex/triplex, and multifamily 5+ units. 
Compare to the prior 12-month period. Is supply increasing or decreasing?
```

### Step 2 — Map Proximity to Subject Property (if applicable)
For deal-specific analysis:
- Identify new builds within 0.5 miles of subject property
- Assess: same buyer pool or different segment?
- New SFR construction nearby: typically raises ARV (area desirability signal)
- New apartment construction within 1 mile: can suppress rental rates

Prompt:
```
I have a property at [ADDRESS]. Are there any new construction projects 
(permitted or under construction) within 0.5 miles? Specifically:
1. New SFR builds (comps risk or rising neighborhood signal?)
2. New MFR/apartment projects (rental rate supply risk?)
3. Approximate completion timelines for active projects
```

### Step 3 — Assess ARV Impact
Framework for adjusting ARV based on new construction:

**Positive signals (new builds raising the market):**
- Active SFR development in same price band = comparable support for ARV
- National/regional builder entering market = area validation
- New builds are selling at or above projections

**Negative signals (new builds capping the market):**
- Builders offering aggressive incentives / price cuts to move inventory
- New builds significantly above your intended sale price (different buyer pool)
- Oversupply of similar product type in the same price range

Prompt:
```
New construction SFR homes in [ZIP] are selling at $[PRICE] for [SQFT] sqft (new build finishes).
My subject property is a [CONDITION] home at [SQFT] sqft. 
What adjustment should I make to account for the new construction premium?
Assume buyers will accept [DISCOUNT]% discount for resale vs. new build condition/finishes.
```

### Step 4 — Assess Rental Rate Risk
For buy-and-hold investors:
- New apartment deliveries within 1 mile are the primary risk factor
- High vacancy in new builds = rental concessions = downward pressure on all rents
- SFR rental market is more insulated from apartment construction than MFR

Prompt:
```
In [ZIP/NEIGHBORHOOD], there are [X] new apartment units coming online in the next 12 months.
Current average rent for [PROPERTY TYPE] is $[RENT]. Current market vacancy is [VACANCY%].
Model the rental rate impact: best case, base case, and stress case.
When do we expect rental rates to stabilize post-delivery?
```

### Step 5 — Generate Impact Report

Output format:
```
NEW CONSTRUCTION IMPACT REPORT — [ZIP/MARKET] — [DATE]
{'='*60}

PERMIT ACTIVITY:
  SFR permits filed (last 12 mo):   XXX  (vs. XXX prior year — [+/-X%])
  MFR permits filed (last 12 mo):   XXX  ([X,XXX] units)
  Trend: [Accelerating / Steady / Declining]

PIPELINE (Under Construction + Approved):
  SFR pipeline:  XXX units  est. completion [TIMEFRAME]
  MFR pipeline:  XXX units / X,XXX apartments  est. completion [TIMEFRAME]

ARV IMPACT ASSESSMENT:
  Signal: [🟢 Positive / 🟡 Neutral / 🔴 Negative]
  Rationale: [2–3 sentences on how new builds affect comparable pricing]
  Recommended ARV adjustment: [+X% / No adjustment / -X%]

RENTAL RATE RISK:
  Signal: [🟢 Low / 🟡 Moderate / 🔴 High]
  Current avg rent: $X,XXX/mo
  Projected impact: [None / -5% to -10% in next 12 months / -10%+]
  Recovery timeline: [Immediate / 6–12 months / 12–24 months]

INVESTMENT CONFIDENCE: [🟢 Buy / 🟡 Watch / 🔴 Avoid]
  [1–2 sentence summary for client or investment memo]
```

## Scripts

### `scripts/permit-pull-workflow.md`
```markdown
# Permit Pull Workflow — New Construction Impact

## Manual Pull (No API)

### Step 1: County Assessor/Permit Portal
1. Google: "[COUNTY NAME] county building permits search"
2. Filter for: 
   - Permit Type: New Construction / New Residential
   - Date Range: Last 12 months
   - Location: [ZIP CODE]
3. Export to CSV or copy to spreadsheet

### Step 2: Organize by Property Type
Columns needed:
- Permit number
- Address / ZIP
- Permit type (SFR, Duplex, Apartment)
- Units (1 for SFR, X for MFR)
- Permit date
- Estimated value / sqft
- Status (issued, approved, finaled)

### Step 3: Calculate Pipeline
- Count issued + approved (not yet finaled) = units in pipeline
- Estimate completion: typically 6-18 months from permit issue date for SFR
- For MFR: 12-24 months typical

### Step 4: Compare to Prior Year
- Pull same zip, same date range, 1 year prior
- Calculate % change in permit volume
- Flag: >20% increase = supply surge risk; >20% decrease = undersupply signal
```

### `scripts/comparable-adjustment-guide.py`
```python
#!/usr/bin/env python3
"""
New Construction Comparable Adjustment Guide
Helps investors quantify the new build premium to adjust ARV correctly.
"""

def new_build_adjustment(
    new_build_price: float,
    new_build_sqft: float,
    subject_sqft: float,
    condition_discount_pct: float = 0.08,
    finish_discount_pct: float = 0.05
) -> dict:
    """
    Calculate adjusted ARV accounting for new build premium.
    
    condition_discount: % discount buyers accept for resale vs. new (default 8%)
    finish_discount: additional discount for older finishes vs. new (default 5%)
    """
    new_build_ppsf = new_build_price / new_build_sqft
    
    # Apply discounts for resale vs. new construction
    adjusted_ppsf = new_build_ppsf * (1 - condition_discount_pct - finish_discount_pct)
    
    adjusted_arv = adjusted_ppsf * subject_sqft
    
    return {
        'new_build_ppsf': round(new_build_ppsf, 2),
        'new_build_price': new_build_price,
        'condition_discount_pct': condition_discount_pct * 100,
        'finish_discount_pct': finish_discount_pct * 100,
        'total_discount_pct': (condition_discount_pct + finish_discount_pct) * 100,
        'adjusted_ppsf': round(adjusted_ppsf, 2),
        'adjusted_arv': round(adjusted_arv, -3),  # Round to nearest $1K
    }

def format_adjustment_report(result: dict, subject_sqft: float) -> str:
    return f"""
NEW CONSTRUCTION COMP ADJUSTMENT:

New Build Comp:      ${result['new_build_price']:>10,.0f}  (${result['new_build_ppsf']:.2f}/sqft)

Adjustments Applied:
  Condition (resale vs. new):   -{result['condition_discount_pct']:.0f}%
  Finishes (older vs. new):     -{result['finish_discount_pct']:.0f}%
  Total Discount:               -{result['total_discount_pct']:.0f}%

Adjusted Price/Sqft:   ${result['adjusted_ppsf']:.2f}/sqft
Subject Property Sqft: {subject_sqft:,.0f} sqft

ADJUSTED ARV:          ${result['adjusted_arv']:>10,.0f}

Note: These are starting adjustments. Add back value for any updated finishes,
renovations, or features that narrow the gap with new construction.
"""

if __name__ == '__main__':
    import sys
    # Example: new build at $350K for 1,800 sqft; subject is 1,600 sqft
    new_build_price = float(sys.argv[1]) if len(sys.argv) > 1 else 350000
    new_build_sqft = float(sys.argv[2]) if len(sys.argv) > 2 else 1800
    subject_sqft = float(sys.argv[3]) if len(sys.argv) > 3 else 1600
    
    result = new_build_adjustment(new_build_price, new_build_sqft, subject_sqft)
    print(format_adjustment_report(result, subject_sqft))
```

## Example Prompts

**Quick Area Check:**
```
How much new construction is happening in [ZIP CODE]? Pull permit data for the last 12 months.
Is supply increasing or decreasing? Should I be concerned about resale competition 
or rental rate compression?
```

**Deal-Specific ARV Impact:**
```
I'm buying a 1,450 sqft SFR in [ZIP]. New construction comps in the area are selling at $[PRICE] 
for similar square footage with new finishes. My property will be fully renovated but resale finishes.
Help me determine the appropriate ARV adjustment for the new construction premium.
```

**Rental Market Assessment:**
```
There are 250 new apartment units coming online within 1 mile of my [CITY] rental property 
in the next 18 months. Current market rent is $1,400/mo. Vacancy is 6%.
What's the likely impact on my rents? When should I expect stabilization?
```

## Integration Notes
- **Data Sources**: County permit portals (free), ATTOM Permits API, BuildZoom, Census BPS
- **Frequency**: Quarterly audit for tracked markets; ad-hoc for specific deals
- **Dashboard Integration**: Permit volume feeds into Brookhaven market intelligence cards
- **Comp Adjustment Script**: Use `comparable-adjustment-guide.py` during ARV calculation (#12)

## Related Skills
- #12 ARV Calculator — apply new construction adjustment during underwriting
- #21 Neighborhood Price Trend Analyzer — broader context for construction impact on prices
- #22 Days on Market Tracker — new builds often move faster, distorting DOM stats
- #13 Market Rent Research Bot — validate rental rates against new supply pipeline
