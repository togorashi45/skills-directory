# Lease-Option Structurer — Skill #73

## Description
Structure lease-option (rent-to-own) deals with proper rent credits, option fees, option price, and term length. Works for both the investor/seller side (structuring a deal to maximize yield and protection) and the buyer/tenant side (structuring favorable terms). Outputs a complete deal term sheet.

## When to Use
- Seller won't accept cash offer but open to creative terms
- Buyer has income but not enough down payment or credit for a mortgage
- You want to control a property with a small option deposit and lock in a buy price
- Sandwich lease-option: lease from seller, sublease to tenant-buyer
- Generating monthly spread income on a lease-option wrap

## Inputs
```
Property:
- Address
- Current market value / ARV
- Monthly market rent

Seller / Option Agreement:
- Option strike price (agreed purchase price)
- Monthly rent to seller
- Option fee paid to seller
- Option term (months/years)
- Rent credit (if any) applied to purchase

Tenant-Buyer (if sandwich):
- Option price to tenant-buyer (higher than seller)
- Monthly rent from tenant-buyer (higher than to seller)
- Option fee from tenant-buyer
- Rent credit to tenant-buyer
- Term
```

## Outputs
- Monthly cash flow spread (sandwich)
- Total option fee spread (if sandwich)
- Equity capture (buy price vs. sell price locked in)
- Total projected profit (cash flow + equity spread + option fee spread)
- Break-even point
- Risk analysis (what if tenant-buyer doesn't exercise)
- Deal term sheet (ready to share)

## Steps

### Step 1 — Structure Seller Side (Lease from Seller)
```
Monthly rent to seller = market rent or slightly below
Option fee to seller = 1-3% of option price (non-refundable)
Option strike price = today's value or slight premium
Rent credit to seller = $0 (keep all credits for yourself or pass through)
Term = 2-5 years (enough time for tenant-buyer to get financing)
```

### Step 2 — Structure Tenant-Buyer Side
```
Monthly rent from TB = $100-300 above what you pay seller
Option fee from TB = 3-5% of purchase price (non-refundable if they don't close)
Option price to TB = 5-15% above your option price (locks in your equity spread)
Rent credit to TB = $100-200/mo (incentive to exercise, only if they close)
Term = 1-3 years
```

### Step 3 — Calculate Monthly Cash Flow
```
Cash Flow = Rent from TB - Rent to Seller - Any expenses you carry
```

### Step 4 — Calculate Equity Spread
```
Equity Spread = TB Option Price - Seller Option Price
```

### Step 5 — Calculate Option Fee Spread
```
Fee Spread = Option fee from TB - Option fee to seller
```

### Step 6 — Total Profit Projection
```
IF TB exercises:
  Total = Fee Spread + (Monthly Cash Flow × Months) + Equity Spread - Closing Costs

IF TB doesn't exercise:
  Total = Fee Spread + (Monthly Cash Flow × Months)
  Then: Re-market to new TB or extend/renegotiate with seller
```

### Step 7 — Risk Assessment
- What if property value drops? (Your strike price locked in)
- What if TB doesn't exercise? (Keep fee, re-market)
- What if seller calls their mortgage due? (Land trust, due-on-sale risk)
- What if TB damages property? (Security deposit, walkthrough docs)

### Step 8 — Output Term Sheet

## Example Prompt
```
Structure a sandwich lease-option:
- Property: 456 Elm, Fort Worth TX 76104
- Market value: $220,000
- Market rent: $1,650/mo
- Seller agreed: $195,000 option price, $1,500/mo, $3,000 option fee, 3-year term
- TB terms: I want $215,000 option price, $1,750/mo, $8,000 option fee, 2-year term
Show my cash flow, equity spread, and total if they exercise.
```

## Example Output
```
LEASE-OPTION DEAL SUMMARY
─────────────────────────────────
SELLER SIDE
  Monthly Rent Out:    $1,500
  Option Fee Paid:     $3,000
  Option Strike:       $195,000
  Term:                36 months

TENANT-BUYER SIDE
  Monthly Rent In:     $1,750
  Option Fee Received: $8,000
  Option Strike:       $215,000
  Term:                24 months

SPREADS
  Monthly Cash Flow:   $250/mo
  Cash Flow (24 mo):   $6,000
  Option Fee Spread:   $5,000
  Equity Spread:       $20,000
  Total (if TB closes): $31,000
  Total (if TB walks):  $11,000

RISK
  TB exercises probability: Medium-High (they have $8K in)
  If walks: Re-market, still have 12 more months on seller option
```

## Notes
- Use separate lease agreement + option agreement (not combined) to protect option
- Option agreement must include right to sublease for sandwich structure
- Record a memorandum of option with the county for protection
- Consult an attorney — lease-option laws vary significantly by state
- Texas: Executory contract laws apply if term > 180 days (Property Code Ch. 5)
- Option fee should be non-refundable and clearly documented as consideration
