# Skill: ROI Tracker (#94)

## Description
Track actual vs. projected ROI for completed or active deals. Compares underwriting assumptions (from Cash Flow Forecaster / Portfolio Dashboard) against realized numbers (rent, expenses, CapEx, sale proceeds) to surface wins, misses, and course corrections.

## When to Use
- Monthly / quarterly portfolio review (actual vs budget)
- Post-flip or post-refi retrospectives
- Investor reporting (showing realized returns)
- Identifying underperforming assets early

## Inputs Required
Per property:
- Acquisition date & purchase price
- Cash invested (down payment + rehab + closing + carrying)
- Projected metrics (from underwriting): projected rent, expenses, NOI, cash-on-cash, total ROI
- Actuals to date: collected rent, vacancy, expenses, CapEx, debt service, sale proceeds (if sold)
- Exit status (holding / sold / refinanced)
- Notes on major deltas (unexpected repairs, rent bumps, etc.)

## Outputs
- ROI dashboard summarizing actual vs projected per property
- Variance percentages (rent, expenses, NOI, cash-on-cash)
- Payback timeline (months to recoup cash invested)
- Realized equity gain if sold/refi
- Recommendations (raise rent, cut expenses, sell/1031, refi)

## Steps

### 1. Gather Data
- Pull projected metrics from underwriting spreadsheet or Cash Flow Forecaster output
- Pull actuals from bookkeeping/AppFolio/QBO
- Normalize by timeframe (monthly or annual) so comparisons are apples-to-apples

### 2. Calculate Actual ROI Metrics
```
Actual NOI = Actual Rent Collected - Actual Operating Expenses
Actual Cash-on-Cash = (Annual Net Cash Flow ÷ Cash Invested) × 100
Payback Months = Cash Invested ÷ Monthly Net Cash Flow
If sold/refi: Realized ROI = (Net Proceeds - Cash Invested) ÷ Cash Invested × 100
```

### 3. Compute Variances
```
Rent Variance %   = (Actual Rent - Projected Rent) / Projected Rent × 100
Expense Variance% = (Actual Expenses - Projected Expenses) / Projected Expenses × 100
NOI Variance %    = (Actual NOI - Projected NOI) / Projected NOI × 100
```
Highlight any variance > ±10%.

### 4. Portfolio Rollup
- Sum actual cash flow, equity, ROI across all properties
- Compare to projected totals
- Rank by overperformers / underperformers

### 5. Recommendations
- If ROI beating projections, note what to replicate
- If underperforming, flag root cause (vacancy, expenses, ARPA) and suggest corrective action
- Suggest refi/sell triggers (e.g., equity > 50%, ROI plateau)

## Example Prompts
- "Build an ROI tracker for these 5 rentals. Here's the projected vs actual data for the last 12 months: [...]"
- "Show me which properties are underperforming more than 10% vs underwriting and why."
- "After selling 789 Oak, what was the realized ROI vs the original flip budget?"
- "How long until I recoup $120K invested in this BRRRR given actual cash flow?"

## Output Format
```
ROI TRACKER — [Portfolio]
=========================
Property   Status   Cash In   Proj ROI  Actual ROI  Variance  Payback  Notes
123 Main   Hold     $45,000   14.0%     12.2%       -1.8 pts  52 mo    Vacancy spike Q2
456 Pine   Sold     $80,000   28.0%     32.5%       +4.5 pts  n/a      Beat ARV by $18K
...

Portfolio Summary
  Projected ROI: 17.4%   |   Actual ROI: 15.9%  (−1.5 pts)
  Projected Cash Flow: $9,800/mo | Actual: $8,950/mo (−9%)
  Cumulative Cash Invested: $420K | Cash Recovered: $185K (44%)

Actions
- Raise rents $75 at 123 Main after renewal to close gap
- Audit utilities/repairs at 456 Pine (expenses +18% vs budget)
- Explore refi on 789 Oak (equity 52%, DSCR 1.6)
```

## Notes
- Use consistent timeframes (rolling 12 months or calendar year)
- Incorporate CapEx separately from operating expenses to avoid masking big repairs
- Tag properties by strategy (BRRRR, flip, STR) for filtered views
- Pair with Mission Control dashboards for automated updates (Notion, Supabase)
- Helps feed back into underwriting assumptions (improve future projections)
