# Skill: Cash Flow Forecaster (#90)

## Description
Project forward-looking cash flow for an entire rental portfolio (or a single property) with detailed assumptions for rent growth, vacancy, expense inflation, CapEx, and debt service. Designed for scenario planning before acquisitions, refinances, or capital raises.

## When to Use
- Stress-testing a buy-and-hold acquisition
- Planning quarterly or annual portfolio cash flow
- Building lender / partner decks that require forward projections
- Comparing multiple exit scenarios (keep vs. refi vs. sell)
- Feeding numbers into ROI Tracker or Portfolio Dashboard skills

## Inputs Required
- Property list (address, unit count, acquisition date)
- Current rent roll per property
- Vacancy assumption (% or unit count)
- Operating expenses (actual line items or expense ratio)
- Recurring CapEx reserve per property
- Debt service details for each loan (balance, rate, term, amort vs. IO)
- Rent growth assumption (%/yr)
- Expense inflation assumption (%/yr)
- Planned capital projects (amount + month/year)
- Target projection horizon (12–60 months)

## Outputs
- Month-by-month and annual cash flow for each property and portfolio total
- Cash-on-cash return each year
- Break-even rent and break-even occupancy
- Sensitivity table (rent vs. vacancy) for Year 1
- Scenario summary (pessimistic / base / optimistic cumulative cash flow)

## Steps

### 1. Normalize Inputs
- Convert rent roll to monthly gross scheduled income (GSI)
- Translate vacancy assumptions into dollars (GSI × vacancy %)
- Build an expense baseline either from line items or expense ratio
- Translate debt service to monthly amount per loan

### 2. Build Year 1 Cash Flow
```
Effective Gross Income = GSI - Vacancy Loss
NOI = Effective Gross Income - Operating Expenses
Net Cash Flow = NOI - Debt Service - CapEx Reserve
Cash-on-Cash = (Annual Net Cash Flow ÷ Cash Invested) × 100
```

### 3. Project Years 2–5 (or desired horizon)
```
Rent_year_n = Rent_year_(n-1) × (1 + rentGrowth)
Expenses_year_n = Expenses_year_(n-1) × (1 + expenseInflation)
Debt service stays constant unless variable/IO period ends
Inject scheduled CapEx projects in the month/year specified
```

### 4. Break-Even Calculations
```
Break-Even Rent = (Operating Expenses + Debt Service + CapEx Reserve) ÷ (1 - Vacancy %)
Break-Even Occupancy = (Operating Expenses + Debt Service + CapEx Reserve) ÷ Annual Gross Rent @ 100% occupancy
```

### 5. Sensitivity Matrix
Create a 5×5 grid showing monthly net cash flow across rent deltas (−10% to +10%) and vacancy deltas (5% to 25%). Highlight negative cash flow cells.

### 6. Scenario Summary
- **Pessimistic:** Rent −10%, vacancy +5 pts, expenses +10%
- **Base:** Use stated inputs
- **Optimistic:** Rent +8%, vacancy −3 pts, expenses −5%
Calculate cumulative cash flow + cash-on-cash per scenario.

## Example Prompts
- "Project 36-month cash flow for these three rentals. Assume 7% vacancy, 3% rent growth, expenses grow 2% annually, and CapEx reserve $150/unit/mo. Here's the rent roll and debt schedule: [...]"
- "If I refinance 123 Main in 18 months into a 6.25% 30-year loan, what happens to portfolio cash flow years 2–5?"
- "Give me a rent vs vacancy sensitivity table for this duplex: $1,950/mo rent potential, $900/mo expenses, $780/mo debt service."
- "What's my break-even rent and cash-on-cash if rents drop 10% and expenses jump 8% on this fourplex?"

## Output Format
```
CASH FLOW FORECAST — [Portfolio Name]
====================================
Assumptions
  Horizon: 60 months | Rent Growth: 3% | Expense Inflation: 2% | Vacancy: 8%

Year 1 Summary
  Gross Rent        $XX,XXX
  Vacancy Loss      ($X,XXX)
  Effective Income  $XX,XXX
  Operating Exp.    ($XX,XXX)
  NOI               $XX,XXX
  Debt Service      ($XX,XXX)
  CapEx Reserve     ($X,XXX)
  Net Cash Flow     $X,XXX/mo | $XX,XXX/yr | CoC: X.X%

5-Year Projection (Totals)
Year   Rent/mo  Vacancy  OpEx    DebtSvc  CapEx  NetCF   CoC
1      $X,XXX   X%       $X,XXX  $X,XXX   $X,XXX $X,XXX  X.X%
2      ...

Break-Even
  Rent to Break Even: $X,XXX/mo
  Occupancy to Break Even: XX%

Sensitivity (Rent vs Vacancy — Net CF/mo)
          5%    10%   15%   20%   25%
Rent-10%  $..   ...
Base      ...
...

Scenario Summary (5-yr cumulative)
  Pessimistic   $XX,XXX
  Base Case     $XX,XXX
  Optimistic    $XX,XXX
```

## Notes
- Use conservative rent growth (<3%) unless market data supports more
- Always include CapEx reserves even if property is newer
- For BRRRR, model two phases: pre-refi interest-only period, then stabilized loan
- Pair with Lead Forge signals to stress-test for vacancy spikes
- Feed results to ROI Tracker for actual vs projected comparisons
