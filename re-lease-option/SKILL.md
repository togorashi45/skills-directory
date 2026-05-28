# Lease-Option Analyzer — Skill #77

## Description
Structure and evaluate lease-option (rent-to-own) deals. Calculates option fee, rent credits, strike price, monthly spread, and exit yield. Generates the lease-option agreement terms and compares exit strategies for the investor.

Use when: a buyer needs time to qualify for a mortgage, a seller wants top dollar but is open to terms, or an investor wants to control a property with minimal cash while capturing appreciation.

## Trigger Phrases
- "Structure a lease option"
- "Rent-to-own deal"
- "Lease purchase agreement"
- "Sandwich lease option"
- "Option fee calculation"
- "Lease option exit strategy"
- "Tenant-buyer structure"
- "Control without buying — lease option"

## Inputs Required
- Property: address, ARV, current market rent
- Seller terms (if lease-option in): monthly rent, option price, option term
- Buyer terms (if lease-option out): what you'll charge rent and option price
- Option fee you'll charge or pay
- Investor's intended strategy: sandwich lease, assign the option, exercise and flip

## What This Skill Produces
1. **Lease-Option Term Sheet** — for seller (in) and/or buyer (out)
2. **Monthly Spread Calculation** — rent credit + cash flow spread
3. **Option Yield Analysis** — return on option fee invested
4. **Exit Comparison** — assign, exercise + sell, exercise + hold, default
5. **Risk Assessment** — tenant-buyer default, option expiration, market risk

## Step-by-Step Process

### Step 1 — Identify the Strategy

**Three main approaches:**

**A. Sandwich Lease Option** (control in the middle)
- Lease-option the property from seller (pay rent, hold option to buy)
- Immediately lease-option to tenant-buyer (collect higher rent + option fee)
- Profit = rent spread + option fee spread + option price spread

**B. Lease-Option Out** (own the property, sell on lease-option)
- You own the property (bought sub-to, bought cash, etc.)
- Sell to tenant-buyer on lease-option
- Profit = option fee + monthly cash flow + option price premium

**C. Assign the Option** (wholesale)
- Lock up the option to buy
- Assign the option to another investor for a fee
- Profit = assignment fee (low risk, low reward)

### Step 2 — Calculate the Numbers

**Option Fee:**
```
Typical range: 3-5% of option purchase price
Minimum: enough to cover your costs if tenant-buyer defaults
Non-refundable (this is critical — specify in agreement)
```

**Rent Credit:**
```
Rent credit = amount of monthly payment credited toward purchase
Typical: $100-$300/mo toward down payment
Keeps tenant-buyer motivated to exercise
```

**Strike Price (option purchase price):**
```
Lease-Option In (from seller): negotiate at or slightly above today's value
Lease-Option Out (to buyer): set at future value (ARV + expected appreciation)
Strike price spread = what you charge - what you owe = your profit on exercise
```

**Monthly Cash Flow (sandwich):**
```
Income = Rent charged to tenant-buyer
Expense = Rent paid to seller + property expenses (landlord pays in sandwich)
Cash Flow = Income - Expense
```

**Total Profit at Exercise:**
```
Option Fee Collected: $X
Monthly Rent Spread × Term: $Y
Strike Price Spread at Exercise: $Z
Total Profit = X + Y + Z
```

### Step 3 — Example Structure

```
SANDWICH LEASE-OPTION EXAMPLE
Property ARV: $200,000 | Market Rent: $1,600/mo

Lease-Option IN from Seller:
- Monthly rent: $1,200
- Option price: $175,000
- Term: 3 years
- Option fee paid: $2,000

Lease-Option OUT to Tenant-Buyer:
- Monthly rent: $1,600
- Rent credit: $200/mo toward purchase
- Option price: $195,000
- Term: 2 years
- Option fee collected: $5,000 (non-refundable)

MONTHLY CASH FLOW:
$1,600 received - $1,200 paid = $400/mo spread
(Tenant-buyer still responsible for minor maintenance in most lease-option structures)

PROFIT AT EXERCISE:
Option fee spread: $5,000 - $2,000 = $3,000
Monthly spread × 24 months: $400 × 24 = $9,600
Strike price spread: $195,000 - $175,000 = $20,000
TOTAL: $32,600 over 2 years
```

### Step 4 — Risk Assessment

**Tenant-Buyer Default (most common risk):**
- Buyer doesn't exercise — you keep non-refundable option fee
- Buyer stops paying rent — evict as a tenant (faster than foreclosure)
- Mitigation: Screen tenant-buyers carefully, get minimum 3-5% option fee

**Option Expiration:**
- If your option on seller side expires before tenant-buyer exercises, you lose control
- Mitigation: Ensure your option term is longer than what you offer tenant-buyer (give yourself buffer)

**Market Decline:**
- Strike price becomes above market — tenant-buyer won't exercise
- Mitigation: Structure strike price reasonably, or take smaller spread upfront

**Dodd-Frank (owner-occupy):**
- If tenant-buyer will live there: long-term options (>3yrs in some states) may trigger mortgage lending rules
- Keep terms under 3 years or use RMLO
- Investors (non-owner-occupy): no Dodd-Frank concern

### Step 5 — Term Sheet Template

```
LEASE-OPTION AGREEMENT SUMMARY
Property: [Address]
Tenant-Buyer: [Name]
Option Purchase Price: $195,000
Option Term: 24 months from [Date]
Monthly Rent: $1,600
Rent Credit: $200/mo credited toward purchase if exercised
Option Fee: $5,000 (NON-REFUNDABLE — applied to purchase price if exercised)
Exercise Deadline: [Date]
Condition: As-is, tenant responsible for maintenance under $500

Tenant-Buyer acknowledges:
- Option fee is non-refundable regardless of exercise
- Lease and option are separate agreements
- Failure to exercise does not create any ownership interest
```

## Notes
- Pairs with `re-creative-offers` (to present this as one of multiple deal structures to seller)
- Pairs with `re-subject-to-analyzer` (when acquiring via sub-to then selling on lease-option)
- Always use separate lease and option agreement (not combined) — easier to enforce
- In TX: Executory contracts (Contract for Deed) have strict requirements. Lease-option is preferred.
- Best exit: tenant-buyer exercises and refinances → you collect full strike price spread
