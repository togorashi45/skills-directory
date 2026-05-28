# Skill: Refinance Analyzer (#92)

## Description
Evaluate refinance options (rate/term, cash-out, DSCR, DSCR-lite) across multiple lenders. Calculates new payment, DSCR, cash-out proceeds, breakeven period, and compares scenarios so Jake can decide whether a refi beats holding current debt.

## When to Use
- Considering a rate-term refi to lower payments
- Pulling cash out to fund new deals
- Moving from bridge → perm debt
- Comparing multiple lender term sheets
- Testing DSCR loan qualification for rentals or portfolios

## Inputs Required
- Current loan balance, rate, amortization, payment
- Property NOI (or monthly net operating income)
- Appraised value / ARV (post-reno)
- Desired cash-out amount (if any)
- Closing costs & points (%) per lender
- Lender offer set (rate, term, amortization, IO period, max LTV, DSCR requirement)
- Exit horizon (how long you plan to hold after refi)

## Outputs
- Side-by-side comparison table for each lender offer
- New monthly P&I / IO payment
- DSCR under new loan
- Cash-out proceeds net of fees
- Break-even timeline (months to recover refi costs vs. payment savings)
- Total interest paid over target hold period
- Recommendation (best DSCR, best cash-out, best payment savings)

## Steps

### 1. Validate Inputs
- Ensure NOI is annualized and consistent with lender DSCR requirements
- Cap proposed loan by lesser of (Max LTV × Value) and NOI-based DSCR limit
- Subtract closing costs/points to get net cash-out

### 2. Calculate Payment + DSCR
```
Loan Amount = min( Max LTV × Value, NOI / (Required DSCR × Annual Debt Constant) )
Monthly Payment = PMT(rate/12, term*12, loanAmount)  (adjust for IO period)
DSCR = NOI / (Monthly Payment × 12)
```

### 3. Compute Economics
- **Payment Delta** = New Payment − Current Payment
- **Annual Savings** = (Old Payment − New Payment) × 12
- **Breakeven Months** = Total Refi Costs ÷ Monthly Savings (if savings > 0)
- **Cash-Out Net** = (New Loan − Old Loan Payoff − Closing Costs)
- **Total Interest** = Payment × term − loanAmount (adjust for IO/balloon)

### 4. Scenario Ranking
- Rank by DSCR, payment savings, and cash-out net
- Flag offers that fail DSCR or LTV requirements
- Highlight best-fit depending on user goal (cash-out vs. payment drop)

### 5. Recommendation Narrative
Summarize: 
- Which offer best meets stated goal
- How much liquidity unlocked
- Impact on monthly cash flow
- Risks (higher rate, longer break even, DSCR margin)

## Example Prompts
- "Compare these two DSCR lenders for 123 Main: Offer A 7.25%/30yr @ 75% LTV, Offer B 7.5%/40yr IO-first-10. NOI $36K/yr, value $520K, current loan $320K @ 8.5%." 
- "If I cash-out refi this BRRRR duplex to 70% LTV, how much equity can I pull and what happens to DSCR? NOI $18K, value $300K, current balance $180K." 
- "I want to drop my payment on a 4-plex loan from $2,250 to something lower. What term/ rate do I need, and when do I break even after $6K closing costs?"
- "Run a quick DSCR qualification. NOI $42K, lender requires 1.25 DSCR at 7.5% 30yr. What's the max loan?"

## Output Format
```
REFINANCE ANALYZER — [Property]
================================
Current Loan
  Balance: $XXX,XXX  |  Rate: X.XX%  |  Payment: $X,XXX/mo  |  DSCR: X.XX

Offer Comparison
Offer        Rate/Term        Loan Amt   Payment   DSCR   Cash-Out Net   Breakeven
Lender A     7.25% / 30yr     $XXX,XXX   $X,XXX    1.32   $XX,XXX        18 mo
Lender B     7.50% / 40yr IO  $XXX,XXX   $X,XXX*   1.28   $XX,XXX        26 mo
*IO payment first 10 years, amortized payment thereafter $X,XXX/mo

Highlights
- Lender A delivers the best DSCR cushion (1.32) and fastest breakeven
- Lender B provides $12K more cash-out but DSCR drops to 1.28 (close to 1.25 minimum)
- Either refi improves monthly cash flow by $XXX vs. staying in current loan

Recommendation
Choose Lender A if preserving DSCR and quick savings matter. Choose Lender B only if the extra $12K cash-out is required and you can stomach tighter DSCR.
```

## Notes
- Always include closing costs and points in breakeven math
- For DSCR loans, use NOI after property management + 5% vacancy assumption
- Flag if DSCR < 1.20 or LTV > 75% (common lender caps)
- For BRRRR, include seasoning requirement check (6 or 12 months)
- Pair with Cash Flow Forecaster to see post-refi portfolio impact
