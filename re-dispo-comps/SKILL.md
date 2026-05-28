# Skill: Dispo Comp Analysis (#33)

## Description
Pull and analyze comparables specifically for wholesale disposition — not for ARV alone, but to understand what retail buyers, fix-and-flip investors, and landlords will actually pay for a property. Helps you price deals for fast movement at maximum spread.

## When to Use
- Setting your wholesale asking price on a deal
- Validating your ARV before making an offer
- Responding to buyer pushback on price
- Deciding whether to retail list vs. wholesale a deal
- Checking if your deal is priced competitively vs. other wholesalers

## Inputs
- Subject property address
- Property details (bed/bath, sqft, lot, year built, condition)
- Target exit strategy: flip / rental / retail sale
- Access to MLS data, Zillow, Redfin, PropStream, or county records

## Outputs
- ARV estimate (weighted comp analysis)
- Wholesale asking price range
- Rental income estimate (if hold strategy)
- Price validation for buyer conversations
- Comp summary table

## Steps

### Step 1: Pull Comps for ARV
Criteria for solid ARV comps:
- Within 0.5 miles (urban) or 1 mile (suburban) or 3 miles (rural)
- Sold in last 90 days (6 months max in slow markets)
- Similar sqft (±15–20%)
- Same property type (SFR, MF, etc.)
- Similar bed/bath count
- Similar condition (if possible — use "renovated" comps if subject needs full rehab)

**Prompt:**
```
I need ARV comps for: [address], [bed/bath], [sqft], [year built], [condition]

From the following comparable sales, help me:
1. Select the 3 most relevant comps
2. Make condition/size adjustments
3. Calculate a weighted ARV
4. Give me a price range (conservative / midpoint / aggressive)

Comparable sales I found:
[Comp 1]: [address], [bed/bath], [sqft], sold $[X], [date], [condition/notes]
[Comp 2]: [address], [bed/bath], [sqft], sold $[X], [date], [condition/notes]
[Comp 3]: ...
```

### Step 2: Determine Wholesale Asking Price
Apply the MAO formula for buyer perspective:
```
MAO = ARV × 0.70 – Repair Costs

Your wholesale asking price should be at or below MAO for most buyers.
Tight deals (low rehab) can support higher % of ARV.
```

**Prompt:**
```
Given:
ARV: $[Y]
Estimated Rehab: $[Z]
My contract price: $[W]

What should I price this deal at for wholesale?
Calculate MAO for a flipper (70% rule) and a landlord (cash flow breakeven at 8% cap rate).
What's the max I can ask and still leave meaningful profit for the buyer?
```

### Step 3: Analyze Rental Comp (For Buy-and-Hold Buyers)
If targeting landlord buyers, add rental income analysis:

**Prompt:**
```
What is the market rent for a [bed/bath] property at [address] or in [zip code]?

Sources to check: Rentometer, Zillow Rent Zestimate, local PM companies, Craigslist rentals.

Given a purchase at $[X] + $[Z] rehab = $[total], what is the:
- Gross rent yield
- Cash-on-cash return (assume 20% down, 7% rate, 30yr amortization)
- Cap rate
- Monthly cash flow estimate

Is this a better flip or hold deal for a buyer?
```

### Step 4: Competitive Wholesale Pricing Check
Check what other wholesalers are asking in your market:
- Search PropStream, DealMachine, or Facebook groups for similar deals
- Check auction sites (Hubzu, Auction.com) for similar properties
- Look at Craigslist "real estate for sale by owner" in your market

**Prompt:**
```
I'm pricing a wholesale deal in [city/market] at $[X].
ARV is $[Y], estimated rehab is $[Z].
This is a [condition] property.

Compare this pricing to typical wholesale margins in this market.
Is my spread ($[X] below ARV after repairs) competitive to attract buyers?
What price point would generate the most interest while protecting my assignment fee?
```

### Step 5: Build the Comp Summary Table
Structure your final comp analysis:

```
COMP ANALYSIS — [Property Address]
=====================================

SUBJECT PROPERTY:
- Bed/Bath: X/X | Sqft: X | Year Built: X
- Condition: [Turnkey / Cosmetic / Gut]
- Contract Price: $[W]

COMPARABLE SALES:
Comp 1: [Address] | X/X | Xsqft | Sold $X | [Date] | [Condition/Notes]
Comp 2: [Address] | X/X | Xsqft | Sold $X | [Date] | [Condition/Notes]  
Comp 3: [Address] | X/X | Xsqft | Sold $X | [Date] | [Condition/Notes]

ARV ESTIMATE:
- Conservative: $[low]
- Midpoint: $[mid]
- Aggressive: $[high]
- Recommended ARV: $[X]

WHOLESALE PRICING:
- MAO (70% Rule): $[X]
- My Contract Price: $[W]
- Assignment Fee: $[A]
- Buyer's Entry Point: $[W + A]
- Buyer's Max Profit Potential: $[Y - (W+A) - Z]

RENTAL INCOME (if hold):
- Est. Market Rent: $[R]/mo
- Cap Rate at Entry: X%
- Cash Flow Est.: $[CF]/mo

VERDICT: [Good deal / Tight deal / Priced right for [flip/hold/both]]
```

## Adjustment Guidelines (Quick Reference)
| Factor | Adjustment |
|--------|-----------|
| Each bed difference | ±$5,000–$10,000 |
| Each bath difference | ±$3,000–$6,000 |
| Per sqft (±100 sqft) | ±$3,000–$8,000 |
| Fully renovated vs. gut | +15–25% |
| Larger lot (±5,000 sqft) | ±$5,000–$15,000 (market-dependent) |
| Garage present/absent | ±$5,000–$15,000 |
| Pool present | ±$10,000–$30,000 (market-dependent) |

## Example Prompts
- "Analyze these comps and give me an ARV for [address]"
- "What should I price this deal at to move it in 7 days?"
- "Is my wholesale deal priced right? Here are the details: [paste]"
- "Build me a comp summary table for [address] using these sales: [paste]"
- "Is this a better flip or hold deal? Run both scenarios."

## Notes
- ARV for wholesale ≠ ARV for retail listing — dial it to what buyers will pay
- When in doubt, price slightly below market — speed of close = more deals
- Always validate ARV with a buyer or agent before locking your contract price
- High rehab = price conservatively; buyers overestimate costs and walk
- Track which prices actually close → refine your pricing model over time
