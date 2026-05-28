---
name: re-quick-underwrite
description: Rapid real estate deal analysis in 60 seconds. Calculates MAO, flip profit, rental returns (cap rate, cash-on-cash, GRM), wholesale spread, and a go/no-go recommendation with sensitivity table. Use when evaluating a deal and need fast math. Triggers on: underwrite this deal, quick underwrite, does this deal work, run the numbers on this, MAO for this property, is this a good deal, flip this deal, rental analysis.
---

# Quick Underwrite Bot — Skill #19

## Description
Run a complete real estate deal analysis in 60 seconds. Enter the key numbers and get instant deal math — MAO, profit potential, flip vs. rental comparison, and a clear go/no-go recommendation. Works for wholesalers, flippers, and rental investors.

**Use when:** You're evaluating a deal and need fast math before spending more time on it.

**Triggers on:** "underwrite this deal," "quick underwrite," "does this deal work," "run the numbers on this," "MAO for this property," "is this a good deal"

## Inputs

**Required:**
- Purchase price (or asking price)
- After Repair Value (ARV) — use Comp Pull (#11) or ARV Calculator (#12) if unknown
- Estimated rehab cost — use Photo Condition Estimator (#18) or Inspection Scope (#17) if unknown

**Optional (improves accuracy):**
- Holding period (months) — for flip analysis
- Financing type (cash / hard money / conventional)
- Hard money rate and points (if applicable)
- Monthly market rent (for rental analysis)
- Target market (for carrying cost estimates)
- Exit strategy preference (flip / rental / wholesale)

## Outputs
1. **MAO (Maximum Allowable Offer)** — what you should pay max
2. **Flip Analysis** — projected profit, ROI, annualized return
3. **Rental Analysis** — cap rate, cash flow, GRM, cash-on-cash return
4. **Wholesale Analysis** — assignment fee potential
5. **Go / No-Go Signal** — clear recommendation with reasoning
6. **Deal Sensitivity Table** — how profit changes if ARV or rehab shifts

## Formulas Used

### MAO (Wholesale / Flip Standard)
```
MAO = (ARV × 70%) - Rehab Costs
```
Conservative: use 65% if market is soft or rehab is uncertain
Aggressive: use 75% in hot markets with verified comps

### Flip Profit
```
Gross Profit = ARV - Purchase Price - Rehab Costs - Closing Costs - Carrying Costs - Selling Costs

Closing Costs (buy): 1–2% of purchase price
Carrying Costs: (Hard Money Rate × Loan Amount × Months) + Insurance + Taxes + Utilities
Selling Costs: Agent commission (5–6%) + Transfer taxes (0.5–2%) + Closing (1%)

Net Profit = Gross Profit
ROI = Net Profit / Total Cash Invested × 100
Annualized ROI = ROI / Holding Period (months) × 12
```

### Rental Analysis
```
Monthly Cash Flow = Gross Rent - PITI - Management (8–10%) - Maintenance (5–8%) - Vacancy (5–8%) - CapEx (5–8%)

Cap Rate = (Annual NOI / Total Acquisition Cost) × 100
NOI = Gross Annual Rent - Operating Expenses (excl. debt service)
Target Cap Rate: 6%+ (rental), 8%+ (value-add)

Cash-on-Cash Return = Annual Cash Flow / Total Cash Invested × 100
Target: 8%+ cash-on-cash

GRM (Gross Rent Multiplier) = Purchase Price / Annual Gross Rent
Target: 8–12 (lower = better deal)

1% Rule: Monthly Rent ≥ 1% of Total Investment
```

## Steps

### Step 1 — Collect Numbers
Ask for the required inputs. If ARV or rehab is unknown, suggest:
- Use **Photo Condition Estimator (#18)** for quick rehab estimate
- Use **ARV Calculator (#12)** for comp-based ARV
- Or accept user's rough estimate and flag confidence level

### Step 2 — Run the Math

Calculate all three scenarios (flip / rental / wholesale) even if user has a preference — shows full picture.

**Default Assumptions (if not provided):**
- Holding period: 6 months
- Financing: Hard money at 12% / 2 points, 70% LTV
- Closing costs (buy): 1.5%
- Selling costs: 8% total (6% agent + 2% other)
- Property tax: 1.2% of ARV annually
- Insurance: $150/month
- Utilities (if vacant): $200/month
- Vacancy rate: 8%
- Management: 10% of rent
- Maintenance: 6% of rent
- CapEx reserve: 8% of rent

### Step 3 — Format Output

```
══════════════════════════════════════
QUICK UNDERWRITE — [Address or "Deal"]
══════════════════════════════════════
Date: [Today]

INPUT SUMMARY:
Purchase Price: $[X]
ARV: $[X]
Rehab Estimate: $[X]
Total Acquisition Cost: $[X]
Exit Strategy: [Flip / Rental / Wholesale / All]

══════════════════════════════════════
📊 FLIP ANALYSIS ([X]-month hold)
══════════════════════════════════════
ARV:                          $[X]
Purchase Price:               ($[X])
Rehab:                        ($[X])
Closing Costs (Buy):          ($[X])
Carrying Costs ([X] mo):      ($[X])
Selling Costs:                ($[X])
─────────────────────────────────────
NET PROFIT:                   $[X]
ROI:                          [X]%
Annualized ROI:               [X]%
Cash Required:                $[X]

══════════════════════════════════════
🏠 RENTAL ANALYSIS
══════════════════════════════════════
Market Rent:                  $[X]/mo
Gross Annual Rent:            $[X]
Operating Expenses:           ($[X])
Annual NOI:                   $[X]

Cap Rate:                     [X]%   [Target: 6%+]
GRM:                          [X]    [Target: <12]
1% Rule:                      [PASS/FAIL] ($[X]/mo needed)
Monthly Cash Flow (levered):  $[X]
Cash-on-Cash Return:          [X]%   [Target: 8%+]

══════════════════════════════════════
💼 WHOLESALE ANALYSIS
══════════════════════════════════════
MAO (70% Rule):               $[X]
MAO (65% Conservative):       $[X]
Current Ask Price:            $[X]

Spread vs. Ask (70%):         $[X] [POSITIVE/NEGATIVE]
Potential Assignment Fee:     $[X]–$[X]

══════════════════════════════════════
🎯 GO / NO-GO
══════════════════════════════════════
[GREEN ✅ / YELLOW ⚠️ / RED ❌]

[Brief 2–3 sentence plain-English summary of why]

Best Exit Strategy: [Flip / Rental / Wholesale / Pass]
Reason: [One sentence]

══════════════════════════════════════
📉 SENSITIVITY TABLE (Flip Profit)
══════════════════════════════════════
         ARV -10%   ARV 0%   ARV +10%
Rehab -10%  $[X]    $[X]     $[X]
Rehab 0%    $[X]    $[X]     $[X]
Rehab +10%  $[X]    $[X]     $[X]
Rehab +25%  $[X]    $[X]     $[X]

══════════════════════════════════════
⚡ NEXT STEPS
══════════════════════════════════════
[ ] Pull comps to verify ARV (Skill #11/#12)
[ ] Get contractor bid to verify rehab
[ ] Run inspection (Skill #17)
[ ] Make offer at $[MAO] or negotiate to $[target price]
```

### Step 4 — Deliver & Advise
Present the analysis. Offer to:
- Adjust assumptions and re-run
- Show what price makes the deal work (back-solve MAO)
- Generate an offer letter (LOI Builder #35)
- Save to deal pipeline

## Go / No-Go Decision Logic

**GREEN ✅** (pursue deal):
- Flip: Profit ≥ $25K AND ROI ≥ 15%
- Rental: Cap rate ≥ 7% AND cash flow ≥ $200/mo
- Wholesale: Spread ≥ $15K over ask
- Sufficient cushion in sensitivity table (profitable even at +20% rehab)

**YELLOW ⚠️** (needs more digging):
- Flip: Profit $15K–$25K OR ROI 10–15%
- Rental: Cap rate 5–7% OR break-even cash flow
- Wholesale: Spread $5K–$15K
- Thin margins — deal works but leaves little room for surprises

**RED ❌** (pass or renegotiate):
- Flip: Profit < $15K OR negative at +10% rehab variance
- Rental: Negative cash flow OR cap rate < 5%
- Wholesale: Spread < $5K or negative
- Math only works at best-case scenario

## Example Prompts

**All-in-one:**
> "Underwrite this deal: asking $175K, ARV $265K, rehab estimate $45K. 6-month flip. What do you think?"

**Rental focus:**
> "Rental property at $140K, rents for $1,400/mo in this market. Needs $15K in work. Is it a good buy?"

**Wholesale check:**
> "What's my MAO on a property with $300K ARV and $60K rehab?"

**Back-solve:**
> "The seller wants $200K. ARV is $280K, rehab $40K. What needs to be true for this to work?"

## Scripts

### mao-calculator.py
```python
def calculate_mao(arv: float, rehab: float, pct: float = 0.70) -> dict:
    """
    Calculate Maximum Allowable Offer
    pct: 0.70 = standard, 0.65 = conservative, 0.75 = aggressive
    """
    mao = (arv * pct) - rehab
    return {
        "mao_standard": round((arv * 0.70) - rehab, 2),
        "mao_conservative": round((arv * 0.65) - rehab, 2),
        "mao_aggressive": round((arv * 0.75) - rehab, 2),
        "arv": arv,
        "rehab": rehab
    }

def flip_profit(purchase: float, arv: float, rehab: float, 
                hold_months: int = 6, hard_money: bool = True) -> dict:
    """Calculate flip profit and ROI"""
    close_buy = purchase * 0.015
    close_sell = arv * 0.08
    
    if hard_money:
        loan = purchase * 0.70
        hm_interest = loan * 0.12 * (hold_months / 12)
        hm_points = loan * 0.02
        carry = hm_interest + hm_points + (150 * hold_months) + (200 * hold_months)
    else:
        carry = (150 + 200) * hold_months  # insurance + utilities only
    
    total_cost = purchase + rehab + close_buy + carry + close_sell
    gross_profit = arv - total_cost
    cash_in = purchase * 0.30 + rehab + close_buy  # 30% down + rehab + closing
    roi = (gross_profit / cash_in) * 100 if cash_in > 0 else 0
    annualized_roi = roi / hold_months * 12
    
    return {
        "gross_profit": round(gross_profit, 2),
        "roi_pct": round(roi, 1),
        "annualized_roi_pct": round(annualized_roi, 1),
        "cash_required": round(cash_in, 2),
        "total_cost": round(total_cost, 2)
    }

def rental_analysis(purchase: float, rehab: float, monthly_rent: float, 
                    financing: bool = True, rate: float = 0.07, 
                    down_pct: float = 0.20) -> dict:
    """Calculate rental property returns"""
    total_investment = purchase + rehab
    annual_rent = monthly_rent * 12
    
    # Operating expenses (% of gross rent)
    vacancy = annual_rent * 0.08
    management = annual_rent * 0.10
    maintenance = annual_rent * 0.06
    capex = annual_rent * 0.08
    taxes = total_investment * 0.012
    insurance = 1800  # annual
    
    total_opex = vacancy + management + maintenance + capex + taxes + insurance
    noi = annual_rent - total_opex
    
    cap_rate = (noi / total_investment) * 100
    grm = total_investment / annual_rent
    
    # Levered cash flow (with financing)
    if financing:
        loan = (purchase - purchase * down_pct)
        monthly_payment = loan * (rate/12 * (1+rate/12)**360) / ((1+rate/12)**360 - 1)
        annual_debt = monthly_payment * 12
        cash_invested = purchase * down_pct + rehab
    else:
        annual_debt = 0
        cash_invested = total_investment
    
    annual_cash_flow = noi - annual_debt
    coc_return = (annual_cash_flow / cash_invested) * 100 if cash_invested > 0 else 0
    one_pct_rule = monthly_rent >= total_investment * 0.01
    
    return {
        "cap_rate_pct": round(cap_rate, 1),
        "grm": round(grm, 1),
        "monthly_cash_flow": round(annual_cash_flow / 12, 2),
        "coc_return_pct": round(coc_return, 1),
        "annual_noi": round(noi, 2),
        "one_pct_rule": one_pct_rule,
        "one_pct_threshold": round(total_investment * 0.01, 2)
    }

# Example usage:
# mao = calculate_mao(arv=265000, rehab=45000)
# flip = flip_profit(purchase=175000, arv=265000, rehab=45000)
# rental = rental_analysis(purchase=140000, rehab=15000, monthly_rent=1400)
```

### deal-go-nogo-template.md
Quick output format for WhatsApp/Telegram:
```
🏠 [Address]
ARV: $[X] | Buy: $[X] | Rehab: $[X]
Profit: $[X] ([X]% ROI)
MAO: $[X]
[✅ GO | ⚠️ BORDERLINE | ❌ PASS]
```

## Integration
- Input from: **Photo Condition Estimator (#18)** → rehab estimate
- Input from: **Inspection Scope Converter (#17)** → precise rehab
- Input from: **ARV Calculator (#12)** → verified ARV
- Output to: **LOI Builder (#35)** → generate offer letter at MAO
- Output to: **Deal Pipeline** → log deal in CRM/ClickUp
