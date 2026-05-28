# Multifamily Underwriter — SKILL.md

## Description
Full multifamily property underwriter. Input a T12, rent roll, and deal terms. Output a complete investment analysis: NOI, cap rate, debt service, cash-on-cash return, IRR estimate, and value-add upside. Built for deals ranging from 4-plex to 100+ unit properties.

## When to Use
- Evaluating any multifamily acquisition
- Running quick back-of-napkin checks on a deal
- Building a full underwriting package for lenders or partners
- Stress-testing assumptions (vacancy, rent growth, exit cap rate)

## Inputs
| Field | Required | Notes |
|-------|----------|-------|
| Property address | Yes | City/state minimum |
| Unit count + mix | Yes | e.g., "20 units: 10x 1BR, 10x 2BR" |
| Current rents (per unit type) | Yes | Actual collected |
| Market rents (per unit type) | Yes | For value-add upside |
| Vacancy rate (current/market) | Yes | % of gross potential rent |
| Operating expenses (T12 or estimate) | Yes | Full line-item preferred |
| Purchase price | Yes | |
| Loan terms | Yes | Rate, amortization, LTV or loan amount |
| Projected hold period | Yes | Years |
| Exit cap rate assumption | Yes | For IRR calculation |
| CapEx / value-add budget | No | If repositioning play |

## Outputs
1. **Gross Potential Rent (GPR)** — all units at market
2. **Effective Gross Income (EGI)** — GPR minus vacancy + other income
3. **Net Operating Income (NOI)** — EGI minus operating expenses
4. **Cap Rate** — NOI / Purchase Price
5. **Debt Service** — Annual P&I payment
6. **Cash Flow** — NOI minus debt service
7. **Cash-on-Cash Return** — Annual cash flow / equity invested
8. **GRM** — Gross Rent Multiplier
9. **Expense Ratio** — Expenses / EGI
10. **Value-Add Upside** — Delta between current and market NOI, and resulting value creation
11. **IRR Estimate** — Based on hold period, projected exit cap, and equity events
12. **Sensitivity Table** — 3 scenarios (bear/base/bull) for vacancy and rent growth

## Steps

### Step 1 — Gather Data
Confirm all inputs above. If T12 is available, parse it line by line. If only an estimate is available, apply market benchmarks (expenses typically 35-50% of EGI for MF, depending on asset class and management structure).

### Step 2 — Build Income Stack
```
Gross Potential Rent = (Unit Count × Market Rent) × 12
Less Vacancy = GPR × Vacancy %
Plus Other Income = laundry, parking, pet fees, etc.
= Effective Gross Income (EGI)
```

### Step 3 — Build Expense Stack
Use actual T12 or estimate by line item:
- Property taxes
- Insurance
- Property management (8-10% of EGI typical)
- Repairs & maintenance ($500-1,200/unit/year typical)
- Utilities (if owner-paid)
- Landscaping / snow removal
- Reserves ($200-400/unit/year)
- Admin / misc

### Step 4 — Calculate NOI
```
NOI = EGI - Total Operating Expenses
Cap Rate = NOI / Purchase Price
```

### Step 5 — Debt Service
```
Loan Amount = Purchase Price × LTV
Annual Debt Service = PMT(rate/12, amort×12, loan_amount) × 12
DSCR = NOI / Annual Debt Service  (lenders want 1.20+)
```

### Step 6 — Returns
```
Equity Invested = Purchase Price - Loan Amount + Closing Costs + CapEx
Cash Flow = NOI - Debt Service
Cash-on-Cash = Cash Flow / Equity Invested
```

### Step 7 — Value-Add Upside (if applicable)
```
Current NOI = Current EGI - Expenses
Stabilized NOI = Market EGI - Expenses
Value Created = (Stabilized NOI - Current NOI) / Exit Cap Rate
```

### Step 8 — IRR Estimate
```
Year 0: -Equity Invested
Years 1-N: Annual Cash Flow
Year N: Sale Proceeds = Stabilized NOI / Exit Cap Rate - Loan Balance - Selling Costs
IRR = XIRR of cash flows
```

### Step 9 — Sensitivity Table
Run 3 scenarios varying vacancy (±5%) and rent growth (0%, 2%, 4%) to stress-test assumptions.

## Example Prompt
"Underwrite this deal for me: 20-unit apartment complex in Dallas, TX. Purchase price $1.8M. Current rents average $950/unit. Market rents are $1,100/unit. Current vacancy 15%, stabilized vacancy 8%. T12 shows expenses of $95,000/year. Financing: 75% LTV, 7.0% rate, 30-year am. Plan to hold 5 years and exit at 5.5% cap. CapEx budget $150K for unit turns."

## Reference Benchmarks
- **Expense ratios:** Class A 30-35%, Class B 35-45%, Class C 45-55%
- **Management fee:** 8-10% of collected rents
- **Reserves:** $200-400/unit/year
- **CapEx per unit turn:** $3,000-8,000 depending on scope
- **DSCR minimum (agency):** 1.25x
- **Cap rate spread over 10yr Treasury:** historically 150-300bps

## Scripts
See `scripts/` folder:
- `mf-underwrite.py` — Python calculator for NOI, CoC, IRR
- `t12-parser.py` — Parse T12 P&L into expense line items
- `sensitivity-table.py` — Generate 9-cell scenario matrix
