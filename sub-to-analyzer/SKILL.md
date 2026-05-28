# Sub-To Deal Analyzer — Skill #70

## Description
Analyze subject-to (sub-to) deals where you take over the seller's existing mortgage payments without triggering a refinance. Evaluates mortgage terms, equity position, cash flow, due-on-sale risk, and deal viability. Outputs a structured deal summary with a go/no-go recommendation.

## When to Use
- Seller has an existing mortgage with a favorable rate
- Seller is motivated but has little or no equity to pay closing costs
- You want to acquire a property without qualifying for new financing
- Evaluating whether to take the deed subject to the existing loan

## Inputs
```
- Property address
- Current mortgage balance
- Interest rate on existing loan
- Monthly P&I payment
- Remaining loan term (months or years)
- Original loan amount (to check seasoning)
- Lender name (for due-on-sale risk assessment)
- Seller's asking price or agreed purchase price
- Estimated ARV or current market value
- Monthly rental income (if applicable)
- Property taxes (monthly)
- Insurance (monthly)
- HOA (if applicable)
- Estimated repair/rehab needed
- Seller motivation + timeline
```

## Outputs
- Equity at acquisition (value minus loan balance)
- Monthly cash flow projection (rent - PITI - vacancy - management)
- Cash-on-cash return estimate
- Due-on-sale risk level (Low/Medium/High based on loan type and lender)
- LTV at acquisition
- Break-even analysis
- Exit strategy options (hold/wholesale/refinance/lease-option)
- Go / No-Go recommendation with reasoning

## Steps

### Step 1 — Gather Inputs
Collect all loan and property details. If missing any, prompt for them before analysis.

### Step 2 — Calculate Equity Position
```
Equity = ARV (or current value) - Existing Loan Balance - Estimated Repairs
Equity % = Equity / ARV
```

### Step 3 — Analyze Monthly Cash Flow
```
Gross Rent
- Vacancy (8-10% typical)
- Management (8-10% if PM)
- Property Taxes
- Insurance
- HOA
- Existing P&I (sub-to payment)
= Net Monthly Cash Flow
```

### Step 4 — Assess Due-On-Sale Risk
| Loan Type | Risk Level | Notes |
|---|---|---|
| FHA / VA | HIGH | Government-backed; lenders monitor closely |
| Conventional (Fannie/Freddie) | MEDIUM | Rarely called, but possible |
| Portfolio / Private | LOW-MEDIUM | More flexible lenders |
| Hard Money | LOW | Short-term, less risk |

Mitigations: Land trust, title insurance, insurance naming, lender relationship.

### Step 5 — Evaluate Exit Strategies
- **Hold & Rent**: Cash flow positive? Projected appreciation?
- **Wholesale/Assign**: Equity spread for a flip buyer?
- **Refinance Out**: When does it make sense to refi and clear the sub-to?
- **Lease-Option**: Wrap or lease-option to a tenant-buyer?

### Step 6 — Output Deal Summary
Present structured analysis with Go/No-Go and reasoning.

## Example Prompt
```
Analyze this sub-to deal:
- Property: 123 Oak St, Dallas TX 75201
- Existing mortgage balance: $187,000 at 3.2%, 22 years remaining
- Monthly P&I: $950
- Current market value: $265,000
- Repairs needed: $8,000
- Agreed price: $195,000 (seller gets $8k at closing)
- Expected rent: $1,800/mo
- Taxes: $280/mo, Insurance: $95/mo
- Lender: Wells Fargo conventional loan
- Seller: Relocating in 30 days, motivated
```

## Notes
- Always confirm the lender and loan type before proceeding (due-on-sale risk varies)
- Use a land trust or LLC for title protection on sub-to deals
- Consult a real estate attorney before closing — sub-to is legal but needs proper docs
- Document seller authorization clearly (subject-to addendum + disclosure)
