---
name: market-exit-timing-advisor
description: Decide whether to sell, refi, or hold an asset by modeling timelines, market signals, and tax impacts. Use when a user asks "should we exit now", "what's the best month to sell", "hold vs sell scenario", or needs a memo for investors about exit timing.
---

# market-exit-timing-advisor

Model competing exit windows (now vs 12/24/36 months) and translate the math into a clear recommendation.

## Inputs Checklist
1. **Asset profile** – location, product type, current NOI, occupancy, rent growth assumptions, CapEx plan.
2. **Debt schedule** – payoff amount, prepay penalties/step-downs, maturity date, DSCR covenants.
3. **Market data** – cap rate trend, DOM, buyer demand, lender spreads for the submarket (MLS export, CoStar, Redfin, or internal Lead Forge data).
4. **Tax posture** – basis, accumulated depreciation, recapture exposure, 1031/Opportunity Zone options.
5. **Investor constraints** – IRR targets, fund lifecycle, capital redeployment needs.

## Workflow
1. **Baseline valuation** – estimate current market value using latest comps or broker opinion (ARV, cap rate).
2. **Scenario grid** – at minimum: Sell Now, Hold 12 Months, Hold 24 Months.
   - Project NOI growth (rent bumps, vacancy, expense drift).
   - Apply cap rate forecasts (e.g., +25 bps per year if rates rising).
   - Subtract remaining CapEx.
3. **Net proceeds**
   ```text
   Net Sale Proceeds = Sale Price - Debt Payoff - Closing/Commission - CapEx - Prepay Penalty
   After-Tax = Net Proceeds - (Capital Gains Tax + Depreciation Recapture) + 1031 deferral (if used)
   ```
4. **Equity vs Cash-on-Cash** – calculate IRR/MOIC for each scenario using current equity basis.
5. **Risk overlay**
   - Vacancy/lease roll schedule
   - Rate cap expiration or refinance risk
   - Market inventory trend, absorption, affordability
6. **Recommendation** – highlight trigger conditions ("Sell if cap rates stay below 6.5%" or "Hold only if we finish the renovation by Q4").
7. **Prepare memo / dashboard** (see template below) and push to Notion + investor folder.

## Scenario Table Template
| Scenario | Value | Net Proceeds | After-Tax | IRR to Equity | Key Risks |
| --- | --- | --- | --- | --- | --- |
| Sell Q2 2026 | $4.85MM @ 6.1% cap | $1.62MM | $1.31MM | 18.4% | Removes capex risk |
| Hold 12m | $5.05MM @ 6.25% | $1.78MM | $1.41MM | 17.2% | Exposure to rate hikes |
| Hold 24m | $5.35MM @ 6.4% | $1.94MM | $1.51MM | 16.3% | Rent plateau risk |

## Narrative Outline
```
PROPERTY: Midtown Flats (92 units, Dallas TX)
QUESTION: Exit now vs after stabilization

1. MARKET SIGNALS
   • Cap rates compressed 15 bps since December; DOM steady at 41 days.
   • Supply: 1,200 units delivering next 12m within 3 miles.

2. OPERATIONS
   • Current NOI $312K, trending to $345K post-renovation.
   • Remaining CapEx $420K (façade + amenities) finishing Nov.

3. SCENARIOS
   - Sell now: $4.85MM (broker BOV). Payoff $2.91MM, prepay 1%. After-tax $1.31MM.
   - Hold 12m: Execute CapEx, cap rate drift +15 bps. After-tax $1.41MM, but requires $420K spend.

4. RECOMMENDATION
   **Sell in Q1-Q2 2026** if leasing velocity stays above 12 units/mo. Upside of hold scenario is only $100K net after-tax but carries renovation execution + supply risk.
   Backup: prepare 1031 target list in case buyer insists on quick close.
```

## Handy Snippets
- **Amortization payoff**
  ```python
  import numpy as np
  balance = 3050000
  rate = 0.0625/12
  term_left = 228
  payment = np.pmt(rate, term_left, -balance)
  payoff_in_6m = np.ipmt(rate, 6, term_left, balance) + np.ppmt(rate, 6, term_left, balance) + (term_left-6)*payment
  ```
- **Tax impact** – capture basis, accumulated depreciation, state tax rate in a quick sheet or Notion table so each scenario shows after-tax proceeds.

## Red Flags to Mention
- Loan maturity within 12 months and refinance risk high.
- CapEx backlog or code issues that buyers will retrade.
- Rent control / legislative changes impacting valuations.
- Buyer pool thin (DOM>90 days) leading to price compression.

## Example Prompts
- "Model sell-now vs hold-18-months for 123 Elm SFR portfolio, assume rent growth 3% and cap rates +20 bps per year." 
- "Investor wants an exit memo for the Phoenix value-add after we finish unit upgrades. Build the market exit timing brief." 
- "If we refinance instead of selling, what IRR do we hit vs a sale this summer?"

## Quality Checklist
- Scenarios include both operational and tax impacts.
- Recommendation ties to quantified data, not vibes.
- Risks and trigger points clearly stated.
- Deliverable saved to `reports/exit-advisor/` and linked in task.
