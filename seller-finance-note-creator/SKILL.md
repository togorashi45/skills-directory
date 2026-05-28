# Seller Finance Note Creator — Skill #123

## Description
Draft and structure a seller-financed promissory note and supporting documents for a real estate transaction. Covers balloon notes, fully amortizing notes, wrap notes, and land contracts. Produces a complete note term sheet, amortization schedule, and document checklist.

Use when: creating seller finance paper, structuring a new wrap, drafting note terms before closing, or reviewing proposed note terms from a buyer.

## Trigger Phrases
- "Create seller finance note"
- "Draft the note terms"
- "Seller finance structure for this deal"
- "What should my seller finance note look like?"
- "Balloon note terms"
- "Wrap note structure"
- "Set up seller finance paper"
- "Note terms for this deal"

## Inputs Required
- Property address and state
- Seller name/entity type
- Buyer name
- Purchase price
- Down payment amount
- Seller-financed amount (purchase price − down payment)
- Interest rate (fixed or adjustable)
- Loan term (years) and amortization period
- Balloon payment? If yes — when?
- Payment due date (e.g., 1st of each month)
- Late fee structure
- Prepayment penalty? Yes/No — if yes, terms
- Collateral: deed of trust or mortgage (varies by state)
- Lien position
- Due-on-sale clause? Yes/No
- Wrap details (if applicable): underlying loan servicer, underlying payment amount

## What This Skill Produces
1. **Note Term Sheet** — all terms in plain-English summary
2. **Amortization Schedule** — full month-by-month breakdown
3. **Balloon Warning Flag** — payment amount and date clearly highlighted
4. **Key Clauses Summary** — late fee, prepayment, default, due-on-sale
5. **Document Checklist** — what attorney needs to draft
6. **Yield Analysis** — seller's effective yield on the note

## Step-by-Step Process

### Step 1 — Gather Deal Terms
Collect all inputs above. Calculate: monthly P&I payment using standard amortization formula.

**Monthly Payment:**
```
P = principal (seller-financed amount)
r = monthly rate = annual rate / 12
n = total payments = term_years × 12

Monthly P&I = P × [r(1+r)^n] / [(1+r)^n − 1]
```

### Step 2 — Build Term Sheet

```
SELLER FINANCE NOTE TERM SHEET
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Property:       [Address, City, State, ZIP]
Seller:         [Name / Entity]
Buyer:          [Name]
Date:           [Closing Date]

LOAN TERMS
Purchase Price:     $[X]
Down Payment:       $[X] ([X]%)
Financed Amount:    $[X]
Interest Rate:      [X]% fixed
Amortization:       [X] years
Term:               [X] years [+ balloon if applicable]
Monthly Payment:    $[X] P&I
Payment Due:        [1st] of each month
First Payment:      [Date]

BALLOON
[None / $[X] due [Date] — [X] years from closing]

LATE FEE
[X]% of payment amount if received after [X]-day grace period

PREPAYMENT
[None / [X]% penalty if paid off within [X] years]

COLLATERAL
[Deed of Trust / Mortgage] recorded in [County], [State]
Lien Position: [1st / 2nd]

DUE-ON-SALE
[Yes — note accelerates on transfer / No]

[IF WRAP:]
Underlying Loan: [Lender], Acct# [XXXX], Balance $[X], Payment $[X]/mo
Buyer pays seller $[X]/mo; Seller remains responsible for underlying $[X]/mo
Spread: $[X]/mo
```

### Step 3 — Amortization Schedule
Generate full monthly breakdown:
- Month number
- Beginning balance
- Principal paid
- Interest paid
- Ending balance
- Cumulative interest

Highlight balloon month in bold.

### Step 4 — Seller Yield Analysis
```
Seller's yield = IRR of cash flows
Cash flows: −(property FMV − down payment) at t=0, then +monthly payments, +balloon

If selling below FMV with seller finance:
Effective yield = may exceed stated rate due to discount
```

### Step 5 — Document Checklist for Attorney

- [ ] Promissory note (attorney-drafted, state-specific)
- [ ] Deed of trust or mortgage (attorney-drafted)
- [ ] Real estate purchase contract
- [ ] Disclosure of interest rate and APR (TILA)
- [ ] Title commitment + title insurance (buyer)
- [ ] Survey (if required)
- [ ] Hazard insurance binder naming seller/lender as additional insured
- [ ] RMLO qualification (if owner-occupied — see Skill #122)
- [ ] Recording instructions to title company
- [ ] Servicing setup (if using note servicer — see Skill #126)

## Key Clauses to Include

**Acceleration Clause:** Note becomes due in full upon default of [X] days.

**Due-on-Sale Clause:** Note accelerates if buyer transfers title without written consent (common in wraps to mirror underlying loan).

**Late Fee:** "[X]% of the monthly payment if not received within [X] days of the due date."

**Insurance Requirement:** Buyer must maintain hazard insurance naming seller as loss payee. Failure = default.

**Maintenance:** Buyer responsible for all maintenance, taxes, insurance. Failure to pay taxes or insurance = default.

## State Notes
- **Texas:** Deed of trust state. Wraparound addendum available from TREC (TREC Form 26-8). Non-judicial foreclosure — faster.
- **California:** Deed of trust state. All-inclusive deed of trust (AITD) used for wraps. Due-on-sale may trigger on underlying.
- **Florida:** Mortgage state. Judicial foreclosure — longer timeline.
- **Always:** Have a local RE attorney review the note before signing.

## Integration Notes
- Pair with #122 RMLO Coordination Workflow (owner-occupied deals)
- Pair with #125 Dodd-Frank DTI Pre-Qualifier (buyer qualification)
- Pair with #126 Note Servicer Comparison Guide (set up payment collection)
- Pair with #131 Note Yield Calculator (deep yield modeling)
