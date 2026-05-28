# Skill: Hard Money Lender Comparator (#93)

## Description
Compare hard money loan offers across lenders (rate, origination points, LTV/LTC limits, draw schedules, speed). Outputs a decision-ready matrix that highlights true cost of capital and best fit for each deal.

## When to Use
- Shopping multiple term sheets for a flip or BRRRR
- Deciding between local lender vs. national lender
- Evaluating lender fit for unique projects (heavy rehab, rural, etc.)
- Negotiating better terms using a transparent cost breakdown

## Inputs Required
For each lender offer:
- Rate (interest-only or amortizing)
- Points / origination fees (%)
- Term (months)
- Max LTV and/or LTC
- Rehab draw structure (holdback % and release cadence)
- Extension fees
- Minimum interest or prepayment penalties
- Closing timeline (days)
- Additional fees (inspection, doc prep)
Deal-specific inputs:
- Purchase price
- Rehab budget
- ARV (if LTC based on ARV)
- Hold period assumption (months)

## Outputs
- Comparison table showing total cost of capital over expected hold
- All-in fees at closing + monthly interest expense
- Net advance at close vs. rehab holdbacks
- Effective APR (including points, extension assumptions)
- Qualitative notes (speed, underwriting flexibility)
- Recommendation based on user priority (cheapest vs. fastest vs. highest leverage)

## Steps

### 1. Determine Eligible Loan Amount
```
Loan_by_LTV = Purchase Price × Max LTV
Loan_by_LTC = (Purchase Price + Rehab Budget) × Max LTC - Rehab Budget Holdback
Final Loan Amount = min(Loan_by_LTV, Loan_by_LTC, User Target)
```

### 2. Calculate Upfront Costs
```
Origination Fee = Loan Amount × Points
Other Fees = Inspection + Processing + Doc Fees
Cash to Close = Down Payment + Origination + Other Fees + Initial Rehab $$ (if any)
```

### 3. Interest Cost Over Hold
```
Monthly Interest = Loan Amount × Rate / 12  (adjust for draw schedule if interest charged on outstanding balance)
Total Interest = Monthly Interest × Hold Months (respect minimum interest clauses)
```

### 4. Effective Cost & APR
```
Total Cost = Origination + Other Fees + Total Interest + Expected Extension Fees
Effective APR ≈ (Total Cost / Loan Amount) ÷ Hold Months × 12
```

### 5. Build Comparison Matrix
Columns: Lender, Rate / Points, Max LTV/LTC, Advance @ Close, Cash to Close, Total Cost, Effective APR, Funding Speed, Notes.

### 6. Recommendation Logic
- If user priority = **cheapest**, pick lowest total cost with acceptable speed
- If **speed**, highlight lender with fastest close even if rate higher
- If **leverage**, highlight lender with highest LTV/LTC that still meets budget
Include caveats (e.g., lender requires first draw inspection, 6-month minimum interest).

## Example Prompts
- "Compare these lenders for a $220K purchase / $40K rehab. Lender A: 10.5% + 2 pts, 85% LTC, 7-day close. Lender B: 11.5% + 1 pt, 90% LTC, 14-day close. Hold 6 months."
- "I need to know which lender keeps cash-to-close lowest on this BRRRR. Purchase $180K, rehab $55K, ARV $320K. Offers: [details]."
- "Show me effective APR and total interest if I hold the loan 8 months vs. 12 months for Lender XYZ (12% + 1.5 pts)."
- "Highlight the best lender if my priority is speed (need to close in 5 days) even if cost is higher."

## Output Format
```
HARD MONEY COMPARATOR — [Deal Name]
===================================
Deal Snapshot
  Purchase: $XXX,XXX  | Rehab: $XX,XXX  | ARV: $XXX,XXX  | Hold: 6 months

Lender Comparison
Lender   Rate+Pts   Max LTV/LTC   Advance   Cash-to-Close   Total Cost   Eff. APR   Close Speed   Notes
A        10.5% +2   85% LTC      $XXX,XXX  $XX,XXX         $XX,XXX      16.8%      7 days        Fast draws
B        11.5% +1   90% LTC      $XXX,XXX  $XX,XXX         $XX,XXX      18.2%      14 days       2 inspections

Highlights
- Lender A is $4,200 cheaper and closes in 7 days but caps leverage at 85% LTC
- Lender B advances $12K more at close (lower cash to close) but costs ~$2K more interest

Recommendation
Choose Lender A if speed & cost matter. Choose Lender B if minimizing cash to close is the priority.
```

## Notes
- Always state whether interest accrues on undrawn rehab funds; many lenders charge on full commitment
- Include extension fee assumptions (e.g., 0.5% per month after maturity)
- Mention seasoning or borrower experience requirements when relevant
- Pair with Refinance Analyzer to plan take-out financing post-rehab
