# Wrap Mortgage Calculator — Skill #71

## Description
Calculate wrap mortgage (All-Inclusive Trust Deed / AITD) deal terms. A wrap mortgage is a seller-financed deal where the seller retains their existing mortgage and creates a new larger loan to the buyer at a higher rate — earning a spread. This skill analyzes both the buyer-side and seller-side economics, calculates the interest rate spread, monthly cash flow, and yield to the note holder.

## When to Use
- You own a property with an existing low-rate mortgage and want to sell via wrap
- You're structuring a seller-finance deal to create passive income from the spread
- A seller wants to sell without paying off their mortgage and earn carry income
- Evaluating whether to buy a wrap note or originate one

## Inputs
```
Underlying mortgage:
- Underlying balance
- Underlying interest rate
- Underlying monthly P&I
- Remaining term

Wrap note (new seller-financed loan):
- Wrap note face amount (usually sale price minus down payment)
- Wrap interest rate (higher than underlying)
- Wrap term (years)
- Buyer's down payment / equity at origination

Property:
- Sale price
- Property address (optional)
- Monthly rent (if buyer is using as investment)
```

## Outputs
- Wrap monthly payment (buyer's payment to seller)
- Underlying monthly payment (seller pays this out)
- **Monthly cash spread** (wrap payment minus underlying)
- Annual cash spread
- Total profit over life of note
- Wrap note yield / ROI to seller
- Balloon amount and date (if applicable)
- Amortization summary (optional)

## Steps

### Step 1 — Calculate Wrap Payment
Use standard amortization formula:
```
M = P × [r(1+r)^n] / [(1+r)^n - 1]
Where:
  P = Wrap note amount (sale price - down payment)
  r = Monthly rate (wrap rate / 12)
  n = Term in months
```

### Step 2 — Calculate Underlying Payment
Already known from existing mortgage terms. If not provided, calculate same formula.

### Step 3 — Spread Analysis
```
Monthly Spread = Wrap Payment - Underlying Payment
Annual Spread = Monthly Spread × 12
Life-of-note Spread = Annual Spread × Years remaining on underlying
```

### Step 4 — Yield to Note Holder
The seller's "investment" is the equity they left in the deal. Calculate:
```
Cash-on-Cash = Annual Spread / Seller's Equity in Deal
```

### Step 5 — Risk Analysis
- LTV at origination (buyer equity)
- Default risk (creditworthiness of buyer)
- Due-on-sale risk (same as sub-to)
- Loan seasoning

### Step 6 — Output Summary Table
Present side-by-side buyer payment vs. seller cost vs. spread.

## Example Prompt
```
Calculate this wrap mortgage:
- Sale price: $300,000
- Buyer down payment: $15,000
- Wrap note: $285,000 at 7.5% for 30 years
- Underlying mortgage: $195,000 at 3.25%, P&I = $878/mo, 22 years left
- Seller's basis in deal: $195,000 payoff + closing costs ~$5,000
```

## Example Output Format
```
WRAP MORTGAGE ANALYSIS
─────────────────────────────
Wrap Note Amount:      $285,000
Wrap Rate:             7.5%
Buyer's Monthly Pmt:   $1,994/mo

Underlying Balance:    $195,000
Underlying Rate:       3.25%
Seller Pays Out:       $878/mo

SPREAD
Monthly Cash Spread:   $1,116/mo
Annual Cash Spread:    $13,392/yr
Over 22 years:         $294,624 (gross)

SELLER YIELD
Cash-in (equity):      ~$200,000
Cash-on-Cash Yield:    6.7%/yr on equity

BUYER LTV:             95% (high risk — consider adjusting down payment)
```

## Notes
- Wrap mortgages require proper legal docs: AITD, Promissory Note, Deed of Trust
- A loan servicing company should collect and disburse payments to protect both parties
- Consult an RMLO (Residential Mortgage Loan Originator) if buyer is a consumer
- Due-on-sale clause same risk as sub-to — assess lender and loan type
- Some states (TX, CA) have specific rules around wraps — always verify local law
