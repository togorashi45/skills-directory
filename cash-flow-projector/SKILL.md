# Skill: Cash Flow Projector (#99)

## Description
Generate 5-year cash flow projections for rental properties with rent growth, vacancy, expense inflation, and debt service assumptions. Includes Monte Carlo scenario modeling and break-even analysis. Answers the core investor question: "What will this property actually put in my pocket?"

## When to Use
- Underwriting a buy-and-hold rental
- Evaluating BRRRR strategy viability
- Presenting to lenders or partners
- Comparing multiple properties
- Annual portfolio cash flow planning

## Inputs Required
- Purchase price
- Down payment (or refinance loan amount)
- Loan details (rate, term, IO or amortizing)
- Monthly rent (current market)
- Vacancy rate assumption (%)
- Operating expenses (or expense ratio if unknown)
- Annual rent growth assumption (%)
- Annual expense inflation assumption (%)
- Planned capital improvements (year and amount)

## Outputs
- Month-by-month cash flow (Year 1)
- Annual cash flow summary (Years 1-5)
- Cumulative cash flow
- Cash-on-cash return by year
- Break-even rent (minimum rent to cover all costs)
- Break-even occupancy
- Sensitivity table (rent × vacancy matrix)
- Monte Carlo summary (optimistic / base / pessimistic)

## Steps

### Step 1 — Establish Baseline (Year 1)
```
Gross Scheduled Income (GSI) = Monthly Rent × 12
Vacancy Loss            = GSI × Vacancy Rate
Effective Gross Income  = GSI - Vacancy Loss

Operating Expenses:
  Property Taxes:        $X,XXX/yr
  Insurance:             $X,XXX/yr
  Property Management:   EGI × X% (typically 8-10%)
  Repairs/Maintenance:   $X,XXX/yr (or CapEx reserve: $X/unit/mo)
  CapEx Reserve:         $X,XXX/yr
  Utilities (if any):    $X,XXX/yr
  HOA (if any):          $X,XXX/yr

Net Operating Income = EGI - Operating Expenses

Debt Service:
  P&I = Loan Payment × 12 (or IO payment)

Net Cash Flow = NOI - Debt Service
```

### Step 2 — Project Years 2-5
Apply growth assumptions:
```
Year N Rent = Year (N-1) Rent × (1 + Rent Growth %)
Year N Expenses = Year (N-1) Expenses × (1 + Expense Inflation %)
Debt service stays constant (fixed rate assumption)
```

### Step 3 — Break-Even Analysis
```
Break-Even Rent = (Operating Expenses + Debt Service) / 12
                  ÷ (1 - Vacancy Rate)

Break-Even Occupancy = (Operating Expenses + Debt Service) / 
                       (Annual Rent at 100% occupancy)
```

### Step 4 — Sensitivity Matrix
Build a 5×5 grid: Rent ($X to $X in $50 increments) × Vacancy (5% to 25%) showing monthly cash flow at each intersection. Highlight break-even in yellow.

### Step 5 — Monte Carlo Scenarios
```
Pessimistic: Rent -10%, Vacancy 15%, Expenses +10%
Base Case:   Rent as stated, Vacancy X%, Expenses as stated
Optimistic:  Rent +10%, Vacancy 5%, Expenses -5%
```

Show 5-year cumulative cash flow for each scenario.

## Example Prompts

**Rental underwrite:**
"Project 5-year cash flow for this rental: $185K purchase, $37K down, 30yr fixed at 7.25%, $1,450/mo rent, 8% vacancy, $8,400/yr expenses, 3% annual rent growth. What's my cash-on-cash year 1 and cumulatively?"

**BRRRR check:**
"Run cash flow projections post-BRRRR refi. Refinanced loan: $142K at 7% 30yr. Market rent: $1,350/mo. 10% vacancy, 35% expense ratio. Show me 5 years."

**Sensitivity:**
"Show me a rent vs. vacancy sensitivity matrix for this duplex: $1,800/mo rent potential, 40% expense ratio, $1,200/mo debt service."

**Break-even:**
"What's the minimum rent I need to break even on a property with $850/mo PITI, $3,600/yr in operating expenses, and I assume 8% vacancy?"

## Output Format

```
CASH FLOW PROJECTION — [Address or Deal Name]
=============================================

ASSUMPTIONS
  Purchase Price:     $XXX,XXX  |  Down Payment: $XX,XXX (XX%)
  Loan:               $XXX,XXX @ X.XX% / 30yr  |  P&I: $X,XXX/mo
  Rent:               $X,XXX/mo  |  Vacancy: X%
  Expense Ratio:      XX%  |  Rent Growth: X%/yr  |  Exp. Inflation: X%/yr

YEAR 1 MONTHLY SNAPSHOT
  Gross Rent:         $X,XXX
  Vacancy Loss:       ($XXX)
  Effective Income:   $X,XXX
  Operating Expenses: ($XXX)
  NOI:                $X,XXX
  Debt Service:       ($X,XXX)
  Net Cash Flow:      $XXX/mo | $X,XXX/yr

5-YEAR SUMMARY
Year   Rent/mo  Vacancy  EGI/yr    OpEx/yr   NOI/yr    DS/yr     NCF/yr   CoC%
1      $X,XXX   X%       $XX,XXX   $X,XXX    $XX,XXX   $XX,XXX   $X,XXX   X.X%
2      $X,XXX   X%       $XX,XXX   $X,XXX    $XX,XXX   $XX,XXX   $X,XXX   X.X%
3      $X,XXX   X%       $XX,XXX   $X,XXX    $XX,XXX   $XX,XXX   $X,XXX   X.X%
4      $X,XXX   X%       $XX,XXX   $X,XXX    $XX,XXX   $XX,XXX   $X,XXX   X.X%
5      $X,XXX   X%       $XX,XXX   $X,XXX    $XX,XXX   $XX,XXX   $X,XXX   X.X%
                                            Cumulative: $XX,XXX

BREAK-EVEN
  Min. Rent to Break Even:      $X,XXX/mo
  Break-Even Occupancy:         XX%

SCENARIOS (5-yr cumulative cash flow)
  Pessimistic:  $XX,XXX
  Base Case:    $XX,XXX
  Optimistic:   $XX,XXX
```

## Notes
- Use 8-12% vacancy for single-family; 5-8% for multifamily (more stable)
- CapEx reserve: budget $100-200/unit/month for older properties
- Expense ratio shortcut: 35-45% for SFR, 40-50% for older MF
- Never project rent growth over 3% annually without strong market data
- Always run the pessimistic scenario before buying — if it still cash flows, you're good
