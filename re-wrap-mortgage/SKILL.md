# Wrap Mortgage Structurer — Skill #75

## Description
Structure wrap mortgage (all-inclusive trust deed / AITD) deals for creative finance dispositions. Calculates the rate spread, payment waterfall, investor yield, and exit options. Generates a term sheet and plain-language explanation for both buyer and seller.

Use when: selling a property on owner finance while keeping an existing underlying mortgage in place, structuring a wrap for a buyer who can't qualify conventionally, or calculating yield on a wrap note investment.

## Trigger Phrases
- "Structure a wrap mortgage"
- "Wrap this deal for a buyer"
- "All-inclusive trust deed structure"
- "Wrap on my sub-to"
- "Sell on owner finance with existing mortgage underneath"
- "Calculate wrap spread"
- "AITD deal structure"
- "Wrap note yield"

## Inputs Required
- Underlying (existing) loan: balance, rate, P&I payment
- Proposed wrap terms: sale price, down payment, wrap rate, wrap term
- Property: ARV, address, condition
- Buyer profile: credit, income, intent (owner-occupy vs. investor)
- State (some states restrict wraps — TX, CA, OR preferred)

## What This Skill Produces
1. **Wrap Term Sheet** — ready to send to buyer/seller
2. **Payment Waterfall** — where each dollar goes (underlying vs. spread vs. servicer)
3. **Investor Yield Analysis** — wrap note ROI, cash-on-cash, monthly spread
4. **Risk Assessment** — due-on-sale exposure, buyer default risk
5. **Exit Options** — balloon refi, sell the note, buyer pays off, foreclose

## Step-by-Step Process

### Step 1 — Collect Inputs
- Underlying loan: balance, rate, monthly P&I
- Wrap: proposed sale price, down payment from buyer, wrap interest rate, wrap term
- State of property

### Step 2 — Calculate the Wrap Structure

**Monthly payment to underlying lender (your obligation):**
```
Underlying P&I = [existing loan payment]
```

**Monthly payment from wrap buyer to you:**
```
Wrap Payment = PMT(wrap_rate/12, wrap_term_months, -(sale_price - down_payment))
```

**Monthly spread (your profit):**
```
Spread = Wrap Payment - Underlying P&I Payment
```

**Annual yield on invested capital:**
```
Capital Invested = Down Payment Received + (Equity Paid at Acquisition)
Annual Yield = (Spread × 12 + Equity Received) / Capital Invested
```

**Example:**
```
Underlying: $112K @ 3.25% = $650/mo P&I
Wrap: $165K sale price, $10K down, 6.5% rate, 30yr = $980/mo
Spread: $980 - $650 = $330/mo = $3,960/yr
Capital in: $10K down received + $8K paid for equity = $2K net out
Effective yield: exceptional — spread returns capital in <1 year
```

### Step 3 — Build the Payment Waterfall

Diagram the money flow:
```
Buyer pays: $980/mo to servicer (recommended: 3rd party like Dovenmuehle or Allied)
Servicer pays: $650 to underlying lender (Wells Fargo)
Servicer pays: $330 to you (seller/investor)
```

Recommend using a licensed loan servicer — keeps payments on record, reduces default risk, handles partial months.

### Step 4 — Risk Assessment

**Due-on-Sale Risk:**
- Same as sub-to (underlying lender not notified)
- Wrap is recorded if done as AITD in some states — buyer gets deed, but wrap note wraps underlying
- In Texas: use Land Contract / Contract for Deed structure instead of deed-in-title (T-47 + Dodd-Frank applies for owner-occupy)

**Dodd-Frank / SAFE Act:**
- If selling to owner-occupant: must use RMLO (Residential Mortgage Loan Originator)
- If selling to investor: Dodd-Frank exemptions apply (3 seller-finance deals/yr for individuals)
- Recommend: RMLO referral if buyer is owner-occupant (can refer to local RMLO partner)

**Buyer Default Risk:**
- Buyer misses payment → you must still pay underlying
- Mitigation: use servicer, get sizeable down payment (10%+), check buyer's ability to pay

### Step 5 — Term Sheet Output

Generate a plain-language term sheet:
```
WRAP MORTGAGE TERM SHEET
Property: [Address]
Sale Price: $165,000
Down Payment: $10,000 (6.1%)
Financed Amount: $155,000
Interest Rate: 6.5% (fixed)
Term: 30 years (amortized), 5-year balloon
Monthly Payment: $979.61
Balloon Due: [Date — 5 years from close]
Serviced by: [Servicer Name]

Seller Representations:
- Underlying mortgage exists at $112,000 @ 3.25%
- Buyer takes title subject to all liens (or via land contract)
- Seller responsible for underlying payments until payoff/balloon
```

### Step 6 — Exit Strategy for Wrap Investor

| Exit | Trigger | Mechanics |
|------|---------|-----------|
| Balloon refi | 5yr mark | Buyer refinances — pays off wrap, you pay off underlying, pocket spread |
| Sell the note | Anytime | Sell at discount to note buyer (60-80 cents on dollar) |
| Buyer pays off early | If rates drop | Prepayment allowed/restricted per note terms |
| Default → foreclose | Non-payment | State-specific process, faster than conventional foreclosure |

## Notes
- Pairs with `re-subject-to-analyzer` (acquisition) and `re-creative-offers` (multi-offer presentation)
- Always run through a real estate attorney familiar with owner finance in that state
- Texas wrap law changed 2012 — RMLO required for owner-occupy. Non-owner investors exempt.
- Dodd-Frank 3-property rule: can do 3 seller-finance deals/yr without RMLO if natural person (not LLC)
- Best markets for wraps: Texas, Oklahoma, Arkansas — less hostile state law
