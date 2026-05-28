---
name: re-multifamily-underwriting
description: "Multifamily underwriting model (#85). Normalize rent rolls and T12s, model NOI/cap/DSCR/value-add scenarios, back into offer price, and produce lender/LP-ready underwriting briefs. Use for 5+ unit MF or mixed-use assets when you need a defendable LOI number."
---

# Skill: Multifamily Underwriting Model (#85)

## Purpose
Create a full apartment underwriting in minutes. The skill ingests the rent roll and trailing financials, normalizes the numbers, models current vs. stabilized performance, and backs into an offer price that meets target returns. Outputs include a lender-ready summary, DSCR / debt-yield grid, and sensitivity table for rent and expense assumptions.

## Required Inputs
- High-level deal summary: property name, address, unit count, vintage, construction type, occupancy, asset class (A/B/C), renovation scope
- Rent roll (CSV or pasted table) with unit, bed/bath, sqft, lease start/end, current rent, concessions, comments
- T12 or most recent month of actual expenses + other income (trash, rubs, parking, laundry)
- Purchase assumptions: asking price or whisper, renovation budget, closing/soft costs %, financing terms (LTV or LTC, rate, amortization, IO period), investor hurdle (cash-on-cash or IRR)
- Market benchmarks: market rent per unit or rent comps, target expense ratio, cap rates for stabilized product

## Workflow
1. **Intake & sanity check**
   - Count units from rent roll and compare to OM. Flag discrepancies >1 unit.
   - Confirm occupancy = occupied units ÷ total. If <85% treat as heavy value-add.
   - Identify unit mix (studios, 1BR, etc.) and average sqft.

2. **Normalize revenue**
   - Gross potential rent (GPR) = market rent × unit count. If market rent not given, use current average × (1 + rent lift %).
   - Economic vacancy default 8% stabilized (increase to 12-15% if heavy value-add).
   - Other income: RUBS, parking, laundry, pet fees. Use T12 actuals or market benchmarks ($50–$75/unit for RUBS heavy assets).

3. **Normalize expenses**
   - Start from T12. Remove one-time items (RO capex, insurance settlements).
   - Benchmarks per unit per year (Sunbelt garden B/C stock):
     - Taxes: 2.5–3.5% of purchase price (reset on sale)
     - Insurance: $350–$500/unit (spike markets higher)
     - Utilities (owner-paid): $600–$900/unit (gas/electric) + $150 water/sewer if sub-metered
     - Repairs & maintenance: $450–$600/unit (pre-renovation)
     - Contract services (landscaping, pest, security): $150–$250/unit
     - Payroll (onsite): $1,200–$1,800/unit if 75+ units; otherwise management fee covers labor
     - Management fee: 3%–4% of EGI (6% for <50 units)
     - Replacement reserves: $250/unit (agency lenders requirement)
   - Highlight any line >15% off benchmarks for review.

4. **NOI & cap stack**
   - Current NOI = (GPR - vacancy + other income) - normalized expenses.
   - Stabilized NOI: apply post-renovation rents, new expense run-rate, stabilized vacancy.
   - Calculate cap rates: current cap = NOI current ÷ purchase price; stabilized cap = NOI stabilized ÷ (purchase price + capex).

5. **Financing & returns**
   - Loan sizing: min( LTV × total cost, DSCR-based size ). Use DSCR ≥1.25 and Debt Yield ≥8% as defaults.
   - Debt service = loan amount × annual constant (rate, amortization, IO). Include IO period if applicable.
   - Cash-on-cash = (NOI - debt service - asset mgmt fee) ÷ equity invested.
   - IRR sensitivity: show 5-year exit at cap = entry cap ±50 bps. Quick approximation fine unless detailed model needed.

6. **Offer logic**
   - Target price = (stabilized NOI / target exit cap) - total capex, then back out desired equity multiple or CoC. Iterate until CoC ≥ target (usually 8%+ stabilized) and DSCR ≥1.25.
   - Present price/door and price per sqft for context.

7. **Deliverable**
   - Summary table with: Units, Occupancy, Avg Rent, Rent Upside $, Expense/Unit, NOI Current vs Stabilized, DSCR, DY, Price/door.
   - Narrative paragraphs: Thesis, Renovation scope, Value creation levers, Key risks + mitigants.
   - Sensitivity mini-table (rent lift ±$50, exit cap ±25 bps).

## Output Template
```
MULTIFAMILY UNDERWRITE — [PROPERTY]
Units: [N] | Avg Rent: $[____] → $[____] (Δ $___)
Occupancy: [__%] | Expense/Unit: $[____]

CURRENT NOI:  $[____]  | Cap @ ask: [__%]
STABILIZED NOI: $[____] | Cap on cost: [__%]
DSCR (IO / Am): [1.__ / 1.__]  | Debt Yield: [__%]
Cash-on-Cash Year 1 / Stabilized: [__%] / [__%]
Offer Recommendation: $[____] ( $[____] / unit )

THESIS: ...
RENOVATION PLAN: ...
RISKS + MITIGATION: ...
SENSITIVITY: Rent +$50 ⇒ CoC __%; Exit cap +25 bps ⇒ IRR __%.
```
Attach Excel/Sheets if available; otherwise embed markdown tables.

## Tooling Notes
- Use `re-rent-roll-analyzer` to clean messy rent rolls before underwriting.
- Taxes: if state reassesses annually, use appraisal district site to estimate true tax load.
- Financing: pull live agency/HMF quotes or use default assumptions (SOFR + 275 bps, 30-yr amort, 2-yr IO).
- If Class A core, drop vacancy to 5% and management fee to 2.5%.

## Integrations
- Feeds **re-LOI-generator** and **re-investor-reporting** with underwriting summary text.
- Push pricing + NOI to CRM custom fields for pipeline tracking.
- Store normalized numbers in Supabase `underwriting` table for portfolio analytics.

## QA Checklist
- Units from rent roll = OM units. Document reason if mismatch.
- Taxes reset on purchase? If yes, confirm mill rate × assessed value.
- Expense ratio between 35–50% of EGI unless master-metered utilities.
- DSCR ≥ lender threshold and Equity Multiple ≥ sponsor target before recommending offer.
