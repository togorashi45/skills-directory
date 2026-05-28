# Note Investing Analyzer — Skill #72

## Description
Evaluate performing and non-performing mortgage notes for purchase. Analyzes yield, discount to face value, risk factors, and exit strategies. Used by note buyers to determine max purchase price and expected return.

## When to Use
- Evaluating a mortgage note tape or individual note for purchase
- Calculating yield at different purchase prices (bid modeling)
- Comparing performing vs. non-performing note returns
- Deciding between RE-performing a note vs. foreclosing vs. short sale

## Inputs
```
Note Details:
- Unpaid Principal Balance (UPB)
- Original loan amount
- Interest rate
- Monthly P&I payment
- Remaining term (months)
- Loan origination date
- Lien position (1st, 2nd, 3rd)
- State (for foreclosure timeline)

Property:
- Property address
- Estimated current value (BPO/AVM/appraisal)
- Current condition (occupied, vacant, REO)
- Estimated repair cost (if needed)

Borrower:
- Payment history (performing / sub-performing / non-performing)
- Last payment date
- Borrower contact status (reachable / skip)

Purchase:
- Offered purchase price (or your target price)
```

## Outputs
- Yield to maturity (YTM) at purchase price
- Yield to payoff (if borrower reperforms or pays off early)
- LTV at purchase (your basis vs. property value)
- ITV (Investment-to-Value) — your note purchase price vs. property value
- Discount to face value (%)
- Recommended max bid for target yield (10%, 12%, 15%, 18%)
- Exit strategy analysis
- Risk score (Low/Medium/High)

## Steps

### Step 1 — Confirm Note Status
- **Performing**: Borrower current, payments coming in
- **Sub-performing**: 30-90 days behind
- **Non-performing**: 90+ days behind, no contact, or in foreclosure

### Step 2 — Calculate Yield at Purchase Price
Use IRR calculation (Internal Rate of Return):
- Cash out = purchase price
- Cash in = monthly payments for remaining term + balloon (UPB at end)

Quick approximation for performing note:
```
Simple Yield = Annual P&I / Purchase Price
True Yield = IRR of cash flows (use amortization table)
```

### Step 3 — Bid Modeling
Calculate purchase price needed to achieve target yields:
```
For 12% yield: P = PV of note cash flows discounted at 12%
For 15% yield: P = PV of note cash flows discounted at 15%
```

### Step 4 — ITV Analysis
```
ITV = Purchase Price / Property Value
Target ITV: <65% for 1st liens, <40% for 2nds
```

### Step 5 — Exit Strategy Matrix
| Strategy | When to Use | Expected Return |
|---|---|---|
| Hold & Collect | Performing note, good borrower | Yield to maturity |
| Re-perform | NPN borrower cooperative | Yield up after mod |
| Deed in Lieu | Cooperative borrower, wants out | Fast resolution |
| Foreclosure | Non-cooperative, equity in property | REO + flip/sell |
| Short Sale | Property underwater, no equity | Minimize loss |
| Assign / Sell Note | Better yield opportunity elsewhere | Spread on flip |

### Step 6 — Risk Assessment
Score each factor 1-5:
- Lien position (1st = 1, junior = 5)
- Borrower payment history
- ITV (lower = less risk)
- State foreclosure timeline (non-judicial = faster)
- Property condition
- Borrower contact status

Total Score: 5-15 = Low, 16-20 = Medium, 21-25 = High

### Step 7 — Output Deal Summary

## Example Prompt
```
Analyze this note for purchase:
- UPB: $124,000 at 6.5%, 18 years remaining
- Monthly P&I: $1,048
- 1st lien in Texas
- Property value: $190,000, good condition, tenant occupied
- Borrower: 60 days behind, has made contact, wants to keep home
- Offered price: $85,000
What's my yield and risk level? What should I bid for 15% return?
```

## Notes
- Always order a BPO (Broker Price Opinion) or AVM before bidding
- Verify chain of title and assignment history before purchase
- Use a licensed servicer (Madison Management, FCI Lender Services, etc.)
- Non-performing notes in non-judicial states (TX, AZ, GA) foreclose faster
- 2nd lien notes are higher risk — need equity cushion above 1st to have value
- Always review the original note and DOT / mortgage for enforceability
