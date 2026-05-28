---
name: mf-underwriting
description: Full-stack multifamily underwriting workflow for 5+ unit assets. Use when you need to turn a rent roll, T12, and debt terms into normalized NOI, DSCR, return on cost, break-even occupancy, and scenario-ready investor summaries.
---

# Multifamily Underwriting (Skill #85)

Run institutional-quality underwriting on any multifamily or mixed-use asset. This skill ingests the rent roll, trailing financials, and planned business plan to produce stabilized NOI, financing metrics, investor returns, and sensitivities you can drop into an OM, LOI, or investment memo.

## When to Use
- Evaluating 5+ unit acquisitions (value-add, stabilized, or opportunistic)
- Stress-testing equity raises before drafting an LOI or PSA
- Creating investor-ready models for LP calls or diligence rooms
- Re-underwriting broker OMs with conservative assumptions

## Required Inputs
1. **Rent Roll** — unit numbers, type, SF, current rent, market rent, lease start/end, occupancy status
2. **T12 / T6** — trailing income & expense statement with at least 12 months of data
3. **Purchase Terms** — purchase price, closing costs, planned capex budget
4. **Debt Assumptions** — lender/LTV, interest rate, amort term, IO period (if any)

## Helpful Optional Inputs
- Market rent comps (to validate upside)
- Property tax reassessment rules in the jurisdiction
- Insurance quote or per-unit benchmark for the region
- Utility responsibility split (ratio billing vs. owner-paid)
- Exit cap rate, rent growth, expense growth assumptions

## Outputs
1. **Stabilized NOI** with normalized revenue & expense build
2. **Pro Forma DSCR / Debt Yield / LTC / LTV** by year
3. **Return on Cost & Spread to Market Cap Rate**
4. **Equity Requirements** — cash to close, capex draw schedule, contingency
5. **Break-even Occupancy & Rent** thresholds
6. **Value-Add Scenario Table** — rent lift vs. capex spend vs. exit value
7. **Actionable Summary** — go/no-go, renegotiation targets, diligence next steps

## Workflow
1. **Ingest Source Files**
   - Rent roll (CSV/XLSX) → clean headers, ensure every unit has: ID, beds/baths, SF, current rent, market rent, lease expiry, occupancy.
   - T12 → map every income & expense line to standard buckets (see "Normalization" below).

2. **Normalize Income**
   - Convert rent roll to **Gross Potential Rent (GPR)** by multiplying market rent × occupied units.
   - Apply **Physical Vacancy** (assume ≥5%) and **Economic Loss** (bad debt, concessions) to create **Effective Gross Income (EGI)**.
   - Add other income (parking, RUBS, pet, laundry). If missing, benchmark at 8–12% of GPR for classic value-add properties.

3. **Normalize Expenses**
   - Group T12 lines into Taxes, Insurance, Utilities, Repairs & Maintenance, Contract Services, Payroll, Marketing/Admin, Management Fee, Replacement Reserve.
   - Adjust for known post-close changes (tax reassessment, new insurance quotes, self-management savings, etc.).
   - Apply minimum recurring reserves: **$300–$350/unit/year** for garden-style, $400+ for mid-rise.

4. **Build the NOI & Return Stack**
   - Calculate NOI = EGI − Operating Expenses − Replacement Reserve.
   - Layer in capex program as separate schedule (draw timeline, cost per unit, contingency ≥10%).
   - Compute **Return on Cost** = Stabilized NOI / (Purchase + Capex + Closing).
   - Compare to market cap rate to see margin (target ≥100 bps spread for value-add deals).

5. **Underwrite Debt & Equity**
   - Debt service = Loan Amount × Rate / 12 (adjust for IO periods).
   - DSCR = NOI / Annual Debt Service (target ≥1.25x for agency debt, ≥1.15x for bridge).
   - Debt Yield = NOI / Loan Amount (target ≥8% agency, ≥10% bridge).
   - Equity = Total Sources − Loan; include working capital, fees, lender-required reserves.

6. **Sensitivity & Scenario Analysis**
   - Sensitize rent growth (±$50, ±$100) vs. stabilized NOI & exit value.
   - Stress vacancy (8%, 10%, 12%) to show DSCR drift.
   - Model exit cap ±50 bps around base case for disposition proceeds.

7. **Produce Summary Packet**
   - Overview table with purchase metrics, year-1 and stabilized NOI, DSCR, cash-on-cash.
   - Key risks & mitigants (lease rollover concentration, capital needs, submarket comps).
   - Next steps checklist (verify taxes, order PCA, lender term sheet, draft LOI).

## Normalization Reference
| Bucket | Typical Benchmark |
| --- | --- |
| Taxes | Use new purchase price × mill rate or assessor guidance |
| Insurance | $300–$450/unit/year (higher for coastal/hurricane markets) |
| Repairs & Maintenance | $400–$600/unit/year (pre-renovation) |
| Contract Services | $150–$250/unit/year (landscaping, pest, security) |
| Utilities | Based on responsibility split; RUBS income offsets owner-paid 60–80% |
| Management Fee | Greater of actual quote or 3%–4% of EGI |
| Reserves | $300–$400/unit/year |

## Formulas
- **GPR** = Σ (Market Rent × Units)
- **EGI** = GPR − Physical Vacancy − Economic Loss + Other Income
- **NOI** = EGI − Operating Expenses − Replacement Reserve
- **Return on Cost** = Stabilized NOI / Total Project Cost
- **DSCR** = NOI / Annual Debt Service
- **Debt Yield** = NOI / Loan Amount
- **Break-even Occupancy** = (Operating Expenses + Debt Service) / GPR
- **Break-even Rent** = (Operating Expenses + Debt Service) / Occupied Units

## Quality Checks
- Taxes reset? If yes, override broker T12 numbers.
- Payroll per unit >$1,200? Validate staffing assumptions.
- Renovation scope aligns with rent lift (typically $5k–$10k per $100 rent bump).
- Exit cap at least 25–50 bps above entry cap in rising-rate environments.

## Hand-offs & Next Steps
- Feed NOI results to **NOI Analyzer (#86)** when you only need income diagnostics.
- Push DSCR & debt stats to **Loan Package / Lender Call Prep** skills.
- Use outputs to populate LOI pricing tables, investment committee memos, or LP decks.
