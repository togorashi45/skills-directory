# Subject-To Deal Analyzer — Skill #74

## Description
Evaluate subject-to deals by analyzing the existing loan terms, equity spread, risk factors, and cash flow potential. Tells investors whether the deal pencils, what the exit options are, and flags due-on-sale risk. Built for RE Reset investors running creative finance acquisitions.

Use when: a seller has an existing mortgage they want to walk away from, when evaluating whether to take a property "subject to" the existing financing, or when comparing sub-to vs. cash vs. creative offer.

## Trigger Phrases
- "Analyze this sub-to deal"
- "Should I take this subject to?"
- "Seller has a mortgage I can take over"
- "Subject-to deal — does it pencil?"
- "Evaluate this existing loan"
- "Sub-to vs cash offer comparison"
- "Due-on-sale risk on this deal?"
- "Take over their mortgage"

## Inputs Required
- Property address and ARV
- Existing loan balance (UPB)
- Existing interest rate and monthly payment (PITI)
- Loan type (FHA, conventional, VA, etc.)
- Remaining term
- Seller's asking price / equity
- Your exit strategy (flip, rent, wholesale, seller finance wrap)
- Market rent (if holding)

## What This Skill Produces
1. **Sub-To Feasibility Summary** — does the deal make sense
2. **Equity Spread Analysis** — equity at acquisition vs. exit
3. **Cash Flow Projection** — monthly cash flow if holding as rental
4. **Due-On-Sale Risk Assessment** — loan type risk + mitigation strategies
5. **Exit Strategy Comparison** — flip / rent / wrap / wholesale with estimated profit per path
6. **Offer Recommendation** — what to offer the seller for their equity (if any)

## Step-by-Step Process

### Step 1 — Collect Deal Data
Ask for or confirm:
- Property address, condition, ARV, current market rent
- Existing loan: balance, rate, payment, type, lender, remaining term
- Seller equity and asking amount for equity (can be $0)
- Your intended exit strategy

### Step 2 — Run the Numbers

**Equity Spread:**
```
Equity at Acquisition = ARV - Existing Loan Balance - Repair Cost - Closing Costs
```

**Monthly Cash Flow (if holding):**
```
Cash Flow = Market Rent - PITI Payment - Vacancy (8%) - CapEx (5%) - Mgmt (10%) - Insurance Add-On
```

**Cash-on-Cash Return:**
```
CoC = (Annual Cash Flow / Cash Invested) × 100
Cash Invested = Equity Paid to Seller + Closing Costs + Repairs
```

**Wrap Spread (if selling on owner finance):**
```
Wrap Spread = New Rate You Charge - Existing Rate You Pay
Monthly Spread Profit = Principal × (Rate Spread / 12)
```

### Step 3 — Assess Due-On-Sale Risk

Risk matrix by loan type:
- **Conventional (Fannie/Freddie):** Medium risk. Banks rarely call. Insurance transfer is the main trigger.
- **FHA:** Higher risk. HUD servicers sometimes more aggressive. Must maintain hazard insurance in your name carefully.
- **VA:** Assumable with VA approval — recommended to go through assumption process instead.
- **Portfolio loan (local bank/CU):** Higher risk. Smaller banks more likely to notice and call.
- **Hard money / private:** Read the note — due-on-sale likely. Don't do sub-to.

Mitigation strategies to present:
1. Land trust with beneficiary assignment (seller stays on insurance)
2. Keep insurance in seller's name with you added as additional insured
3. Make payments on time — servicers don't audit performing loans
4. Build relationship with local RMLO if formalizing

### Step 4 — Exit Strategy Analysis

For each applicable exit, show:
| Exit | Timeline | Est. Profit | Notes |
|------|----------|-------------|-------|
| Flip (retail) | 3-6 months | $X | After repair, holding, selling costs |
| Hold (rental) | Long-term | $X/mo CF | CoC% |
| Wrap (owner finance out) | 30-180 days | $X spread/mo | Rate spread × term |
| Wholesale sub-to | 30-60 days | $X | Assignment fee |

### Step 5 — Recommendation

Deliver:
- Go / No-Go verdict with reasoning
- Recommended exit strategy
- Offer structure (how much to pay seller for equity)
- Key risks and how to mitigate

## Example Prompt Output

```
SUBJECT-TO DEAL ANALYSIS
Property: 123 Oak St, Tulsa OK
ARV: $185,000 | UPB: $112,000 | Rate: 3.25% | Payment: $650/mo PITI
Repairs: $18,000 | Market Rent: $1,450/mo

EQUITY SPREAD:
At acquisition: $185K - $112K - $18K - $3K closing = $52K equity
Seller equity payment requested: $8,000

CASH FLOW (hold):
$1,450 rent - $650 PITI - $116 vacancy - $72 CapEx - $145 mgmt = $467/mo
CoC: $467 × 12 / $29K invested = 19.3% — EXCELLENT

DUE-ON-SALE RISK: Conventional loan (Wells Fargo)
Risk Level: MEDIUM
Mitigation: Land trust + keep payments current

RECOMMENDED EXIT: Hold as rental
Next step: Get title search, inspect property, confirm current payments
Verdict: GO — strong cash flow, low debt cost, minimal downside
```

## Notes
- This skill complements `re-creative-offers` (which generates the offer) and `re-seller-financing` (which runs carry numbers)
- For wraps specifically, also use `re-wrap-mortgage` skill
- Always recommend an attorney review for any sub-to acquisition
- Phil Gore (client) is most relevant client for this skill — he runs curative title + creative finance
