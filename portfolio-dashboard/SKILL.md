# Skill: Portfolio Dashboard (#91)

## Description
Generate a unified portfolio-level performance summary across all active real estate investments. Aggregates cash flow, equity, appreciation, and total return by property and portfolio-wide. Designed for monthly review and investor reporting.

## When to Use
- Monthly portfolio review
- Investor/LP reporting
- Annual performance summary
- Deciding which properties to hold, refi, or sell
- Morning briefing portfolio snapshot (when AppFolio is connected)

## Inputs Required
- List of properties (address, property type, date acquired, purchase price)
- For each property:
  - Current estimated value (or last appraisal)
  - Outstanding loan balance
  - Monthly rent (actual)
  - Monthly PITI + expenses
  - Net monthly cash flow
  - Vacancy rate (actual or assumed)
- Capital invested per property (down payment + improvements)

## Outputs
- Per-property snapshot: equity, cash flow, cash-on-cash return
- Portfolio totals: total equity, total cash flow, total invested capital
- Best/worst performers by cash-on-cash
- Equity-to-value ratio by property
- Total portfolio ROI
- Hold/sell/refi recommendations (optional)

## Steps

### Step 1 — Property Data Collection
List all properties with current financials. Pull from AppFolio (when connected) or input manually.

### Step 2 — Per-Property Calculations
```
For each property:
  Equity = Current Value - Loan Balance
  Cash-on-Cash = Annual Net Cash Flow / Cash Invested × 100
  Monthly NOI = Gross Rent - Vacancy - Operating Expenses (excl. debt service)
  DSCR = NOI / Annual Debt Service
  Cap Rate = NOI / Current Value × 100
```

### Step 3 — Portfolio Aggregation
```
Total Portfolio Equity = Sum of all property equities
Total Monthly Cash Flow = Sum of all net cash flows
Total Invested Capital = Sum of all cash invested
Portfolio Cash-on-Cash = Total Annual Cash Flow / Total Invested × 100
```

### Step 4 — Ranking & Flags
- Rank by cash-on-cash (highest to lowest)
- Flag: negative cash flow, below-market cap rate, high vacancy
- Flag candidates for refinance (high equity + low LTV)

### Step 5 — Output Report
Clean summary table + narrative insights.

## Example Prompts

**Full portfolio review:**
"Pull a portfolio performance summary for my 6 properties. Here's the data: [paste property list with financials]. Show me total equity, cash flow, and rank by best cash-on-cash."

**Quick snapshot:**
"Give me a portfolio snapshot: I have 4 rentals generating $2,400/mo net cash flow on $180K invested. What's my portfolio cash-on-cash and total equity at $1.2M value vs $680K debt?"

**Hold/sell analysis:**
"Which of my properties should I consider selling or refinancing? [property data]. Flag anything with <4% cash-on-cash or equity >50%."

## Output Format

```
PORTFOLIO DASHBOARD — [Date]
================================

PROPERTY BREAKDOWN
Property          Value      Equity    Mo CF   CoC%   DSCR
[Address 1]       $XXX,XXX   $XX,XXX   $XXX    X.X%   X.XX
[Address 2]       $XXX,XXX   $XX,XXX   $XXX    X.X%   X.XX
...

PORTFOLIO TOTALS
  Total Properties:       X
  Total Value:            $X,XXX,XXX
  Total Debt:             $XXX,XXX
  Total Equity:           $XXX,XXX
  LTV (portfolio avg):    XX%
  Monthly Cash Flow:      $X,XXX
  Annual Cash Flow:       $XX,XXX
  Total Capital Invested: $XXX,XXX
  Portfolio CoC Return:   X.X%

TOP PERFORMERS (by CoC)
  1. [Address] — X.X% CoC
  2. [Address] — X.X% CoC

FLAGS
  ⚠️  [Address] — negative cash flow
  💡  [Address] — refi candidate (LTV below 50%)
```

## Notes
- When AppFolio is connected, pull rent roll and expense data automatically
- Update monthly — stale data kills the value of this tool
- Use in morning briefing as the "portfolio health" section
- Pair with cash-flow-projector for forward projections
