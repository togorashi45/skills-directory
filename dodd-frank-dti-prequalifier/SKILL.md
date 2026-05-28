# Dodd-Frank DTI Pre-Qualifier — Skill #125

## Description
Pre-screen a seller finance or wrap buyer against Dodd-Frank ability-to-repay (ATR) standards before engaging an RMLO. Calculates Debt-to-Income (DTI), evaluates basic qualification signals, and identifies issues that need to be resolved before RMLO submission. Saves time and deal momentum.

Use when: evaluating a buyer for seller finance on owner-occupied property, deciding whether to submit to RMLO, or determining if a deal is even viable given the buyer's financial profile.

## Trigger Phrases
- "Pre-qualify this buyer for seller finance"
- "Dodd-Frank DTI check"
- "Can this buyer qualify?"
- "Run buyer qualification"
- "DTI for seller finance"
- "Ability to repay check"
- "RMLO pre-screen"
- "Is this buyer Dodd-Frank compliant?"

## When This Applies
Dodd-Frank ATR rules apply to:
- Residential 1-4 unit properties
- Owner-occupied (or intended to be)
- Seller-financed deals where seller is NOT using the RMLO safe harbor exemption

**Does NOT apply to:**
- Investment property (non-owner occupied)
- Commercial property
- 5+ unit multifamily
- Business purpose loans

## Inputs Required
**Income (monthly gross):**
- Employment income (pay stubs, W-2)
- Self-employment income (2-year average from tax returns)
- Rental income (75% of gross rents per Fannie/FHA guidelines)
- Other verifiable income (Social Security, alimony, etc.)

**Monthly Debt Obligations:**
- Proposed mortgage payment (PITI: principal + interest + taxes + insurance)
- All minimum monthly debt payments (credit cards, auto loans, student loans, other mortgages)

**Credit:**
- Approximate credit score (FICO)
- Any bankruptcies? When discharged?
- Any foreclosures? When completed?

**Employment:**
- Employed, self-employed, or retired?
- How long in current position/business?

## What This Skill Produces
1. **DTI Calculation** — front-end and back-end ratios
2. **Qualification Assessment** — likely pass / borderline / likely fail
3. **Red Flags List** — issues to address before RMLO
4. **Recommended Documentation** — what to collect before submitting
5. **Deal Viability Score** — can this buyer realistically be financed?

## Step-by-Step Process

### Step 1 — Calculate Income

**Employed (W-2):**
```
Monthly gross = annual salary / 12
Or: monthly pay stub gross × (26/12 if biweekly, 24/12 if semi-monthly)
```

**Self-Employed (schedule C/S-corp):**
```
2-year average = (Year 1 net income + Year 2 net income) / 24
Note: Add back depreciation, depletion, non-recurring losses
```

**Rental Income:**
```
Qualifying rental = gross monthly rent × 0.75
```

**Total Qualifying Monthly Income = sum of all sources**

### Step 2 — Calculate PITI

```
Proposed Payment Breakdown:
P&I = [from note terms]
Taxes = property taxes / 12
Insurance = annual premium / 12
HOA = monthly HOA (if applicable)

PITI Total = P&I + taxes + insurance + HOA
```

### Step 3 — Calculate DTI

**Front-End (Housing) DTI:**
```
Front DTI = PITI / Gross Monthly Income × 100
Good: <28% | Acceptable: 28-35% | Risky: 35-43% | Fail: 43%+
```

**Back-End (Total) DTI:**
```
Total Monthly Debts = PITI + all minimum debt payments
Back DTI = Total Monthly Debts / Gross Monthly Income × 100

Dodd-Frank ATR threshold: 43% back-end is the general QM limit
Non-QM sellers can go higher but RMLO will flag it
```

### Step 4 — Credit Assessment

| FICO | Assessment |
|------|------------|
| 720+ | Strong — smooth RMLO process |
| 680-719 | Good — minimal issues |
| 640-679 | Fair — some RMLO friction, higher scrutiny |
| 620-639 | Marginal — borderline, depends on other factors |
| Below 620 | Challenging — RMLO may decline, needs compensating factors |
| No credit | Alternative credit history needed |

**Bankruptcy:**
- Chapter 7: typically 4 years from discharge date
- Chapter 13: 2 years from discharge or 4 years from dismissal

**Foreclosure:**
- Standard: 7 years from completion date
- FHA-style: 3 years with extenuating circumstances

### Step 5 — Pre-Qualification Output

```
DTI PRE-QUALIFICATION — [Buyer Name] — [Date]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PROPOSED DEAL
Property: [Address]
Purchase Price: $[X]
Down Payment: $[X] ([X]%)
Financed: $[X] at [X]% for [X] years
PITI: $[X]/mo

INCOME QUALIFICATION
Gross Monthly Income: $[X]
Income Sources: [List]
Verification: [W-2 / Tax Returns / Other]

DTI RATIOS
Front-End DTI: [X]% [✅ Good / ⚠️ Borderline / ❌ High]
Back-End DTI: [X]% [✅ Good / ⚠️ Borderline / ❌ High]

CREDIT INDICATORS
FICO: [Range or Actual]
Bankruptcy: [None / Chapter X — [Date]]
Foreclosure: [None / [Date]]

ASSESSMENT: [LIKELY QUALIFIES / BORDERLINE / LIKELY FAILS]
Confidence: [High / Medium / Low]

RED FLAGS (if any):
• [List any issues]

RECOMMENDED DOCS TO COLLECT:
• [Tailored list]

NOTES FOR RMLO:
• [Anything to disclose or address upfront]
```

## Compensating Factors (can offset borderline DTI)
- Large down payment (>20%)
- Substantial liquid reserves
- Strong employment history (5+ years same employer)
- Low LTV (<60%)
- Additional income not yet documented
- Co-signer or co-borrower

## Integration Notes
- Pair with #122 RMLO Coordination Workflow (next step after passing pre-qual)
- Pair with #123 Seller Finance Note Creator (finalize terms)
- If buyer fails: consider deed-rent arrangement, lease-option (Skill #134), or finding a different buyer
