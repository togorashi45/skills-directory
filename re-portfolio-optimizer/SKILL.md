# Skill: Portfolio Optimizer (#103)

## Description
Analyze Jake's real estate portfolio and recommend the optimal strategy for each property — sell, hold, refinance, or 1031 exchange — based on current performance, market conditions, and Jake's financial goals.

## When to Use
- Quarterly or annual portfolio review
- Before making a major capital decision (sell a property, pull equity, etc.)
- When Jake asks "what should I do with [property]?"
- Evaluating whether to scale by holding vs. liquidating for new acquisitions

## How It Works

### Step 1 — Build the Portfolio Snapshot
For each property, collect:
```
Property: [address]
Purchase Price: $
Current Market Value: $
Outstanding Loan Balance: $
Current Equity: $
Monthly Gross Rent: $
Monthly PITI (principal + interest + taxes + insurance): $
Monthly NOI (net operating income after expenses): $
Cap Rate: %
Cash-on-Cash Return: %
Appreciation (annual estimate): %
Years Owned: 
Loan Type: (fixed/ARM/HML/DSCR)
Loan Rate: %
Depreciation Remaining: yrs
Deferred Maintenance: $ estimate
Current Strategy: (hold/listed/under contract)
```

### Step 2 — Run the Optimizer

For each property, score it on these dimensions:

**A. Cash Flow Score (0-25 pts)**
- Monthly NOI > $500: 25 pts
- $250–$499: 15 pts
- $0–$249: 8 pts
- Negative cash flow: 0 pts

**B. Equity Position Score (0-25 pts)**
- Equity > 50%: 25 pts
- Equity 30–49%: 18 pts
- Equity 15–29%: 10 pts
- Equity < 15%: 5 pts

**C. Growth Potential Score (0-25 pts)**
- Market appreciation trending up + rent growth > 5%/yr: 25 pts
- Stable market + 3-5% growth: 15 pts
- Flat market: 8 pts
- Declining market or area: 0 pts

**D. Operational Burden Score (0-25 pts)**
- Minimal maintenance, good tenant, low vacancy: 25 pts
- Average: 15 pts
- High maintenance, problem tenants, high vacancy: 0 pts

**Total Score → Strategy Recommendation:**

| Score | Recommendation |
|---|---|
| 80–100 | 🟢 HOLD — performing asset, don't touch |
| 60–79 | 🔵 HOLD or REFI — pull equity if favorable rate, keep asset |
| 40–59 | 🟡 EVALUATE — consider sell or 1031 depending on goals |
| 20–39 | 🟠 SELL OR 1031 — underperforming, better capital deployment elsewhere |
| 0–19 | 🔴 SELL — exit position, redeploy capital |

### Step 3 — Strategy Deep-Dives

#### SELL Analysis
```
Net Proceeds Estimate:
- Market Value: $XXX,XXX
- Estimated Agent Commission (if any): $X,XXX
- Closing Costs (1-2%): $X,XXX
- Loan Payoff: $XXX,XXX
- Capital Gains Tax Estimate: $X,XXX (federal 15-20% + state)
- Net Proceeds: $XXX,XXX

Deploy To: [new acquisition / debt paydown / 1031]
Opportunity Cost: Could those proceeds generate $X more/yr in another deal?
```

#### REFI Analysis
```
Current Loan: $XXX,XXX @ X.X%
New Loan (cash-out or rate/term): $XXX,XXX @ X.X%
Cash Out Available: $XX,XXX
New Monthly Payment: $X,XXX
DSCR at new rate: X.XX (must stay > 1.25 for DSCR loans)
Break-even: [months to recoup closing costs]
```

#### 1031 EXCHANGE Analysis
```
Sale Price: $XXX,XXX
Deferred Tax (cap gains): $XX,XXX (this is what you save)
45-Day ID Deadline: [date from close]
180-Day Close Deadline: [date from close]
Like-Kind Property Required Value: ≥ $XXX,XXX
Replacement Strategy: [market/property type to target]
Qualified Intermediary: [need to engage before close]
```

#### HOLD Analysis
```
Annualized Return (cash flow + appreciation): X.X%
Equity Building Rate (principal paydown/yr): $X,XXX
5-Year Equity Projection: $XXX,XXX
10-Year Equity Projection: $XXX,XXX
Risk Factors: [tenant turnover, deferred maintenance, market softness]
```

## Output Format

### Portfolio Summary Table
```
Property | Value | Equity | NOI/mo | Score | Recommendation
1234 Oak St | $220k | $95k | $485 | 72 | REFI — pull $40k, hold
5678 Elm Ave | $145k | $22k | ($85) | 18 | SELL — negative cash flow, limited equity
910 Pine Rd | $310k | $175k | $1,250 | 91 | HOLD — top performer
```

### Priority Actions
1. [Highest priority action with specific next step]
2. [Second priority]
3. [Third priority]

### Capital Deployment Plan (if selling/refi-ing)
- Available capital after execution: $XXX,XXX
- Recommended use: [3-4 specific deal types or markets to target]

## Inputs Needed from Jake
- Current rent rolls (or estimate per property)
- Loan balances and rates
- Recent appraisals or estimated values
- Any properties with planned capex or known issues
- Jake's current financial goals (cash flow focus vs appreciation vs scale)

## Notes
- Run this quarterly — markets change, and a HOLD decision can become a SELL decision fast
- Always consult a CPA before executing a 1031 or major refinance
- For properties in LLC vs personal name, note different tax treatment
- This is a decision framework, not financial advice — flag anything uncertain for Jake to verify with his CPA/lender
