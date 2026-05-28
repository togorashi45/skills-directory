# Seller Financing Calculator — Skill #DS-01

## Description
Calculate and structure seller financing deals. Models monthly payments, balloon schedules, interest-only periods, amortization, and total cost of capital. Helps investors present seller carry offers that are attractive to sellers while penciling for the buyer. Includes negotiation talking points.

Use when: structuring a seller finance deal, responding to a seller open to carrying the note, or comparing seller finance vs. hard money vs. conventional financing.

## Trigger Phrases
- "Run seller financing numbers"
- "Model a seller carry deal"
- "What would payments be on seller finance?"
- "Seller agreed to carry — structure it"
- "Owner finance calculator"
- "How do I structure a seller carryback?"
- "What's the balloon payment?"

## Inputs
- Purchase price (agreed-upon or proposed)
- Down payment amount or percentage
- Interest rate (proposed or to negotiate)
- Loan term (years)
- Amortization period (may differ from term — e.g., 30yr amortization, 5yr balloon)
- Payment type: fully amortizing | interest-only | hybrid (IO then amortize)
- Balloon date (if applicable)
- Closing date (for schedule generation)

## Outputs
1. **Monthly payment** (principal + interest)
2. **Amortization table** — first 12 months + balloon row
3. **Total interest paid** over the term
4. **Balloon balance** (remaining principal at term end)
5. **Seller yield analysis** — annualized return to seller on carried note
6. **Buyer cost comparison** — seller finance vs. hard money vs. bank loan
7. **Seller pitch script** — talking points to present the offer

---

## Calculation Steps

### Step 1 — Gather Inputs
Confirm all inputs with user. Defaults if not provided:
- Interest rate: 6% (market-friendly for seller carry)
- Down payment: 10%
- Term: 5 years with 30-year amortization (balloon)
- Payment type: fully amortizing

### Step 2 — Calculate Monthly Payment

**Loan amount** = Purchase Price − Down Payment

**For fully amortizing:**
```
r = annual_rate / 12
n = amortization_years × 12
P = loan_amount

Monthly Payment = P × [r(1+r)^n] / [(1+r)^n - 1]
```

**For interest-only:**
```
Monthly Payment = loan_amount × (annual_rate / 12)
```

**For hybrid (IO period then amortizing):**
- IO payments during IO period
- Recalculate amortizing payment on remaining balance for remaining term

### Step 3 — Amortization Table
Show first 12 months:
| Month | Payment | Principal | Interest | Balance |
Generate remaining balance at balloon date.

### Step 4 — Seller Yield Analysis
The seller is essentially acting as a bank. Calculate their yield:
- Cash-on-cash: annual interest / note balance
- Total return: sum of all interest + principal returned
- Compare to: CD rates, money market, S&P average (for seller perspective)

### Step 5 — Buyer Cost Comparison
| Option | Rate | Monthly | Total Cost | Notes |
|--------|------|---------|------------|-------|
| Seller Finance | X% | $X | $X | No bank qual, fast close |
| Hard Money | 10–14% | $X | $X | Short-term, fees |
| Conventional | 7–8% | $X | $X | Slower, harder to get |

### Step 6 — Seller Pitch Script
Generate a short talking-point script:
- Why carrying the note benefits the seller (passive income, higher effective price, tax deferral)
- Security (promissory note + deed of trust / mortgage)
- Exit options (buyer can refi, sell, or pay balloon)

---

## Output Format

```
=== SELLER FINANCING ANALYSIS ===
Property: [address or description]
Purchase Price: $[X]
Down Payment: $[X] ([X]%)
Loan Amount: $[X]
Rate: [X]% | Term: [X] yrs | Amortization: [X] yrs
Payment Type: [Fully Amortizing / IO / Hybrid]

MONTHLY PAYMENT: $[X]
Balloon Balance at Month [X]: $[X]
Total Interest Paid: $[X]

AMORTIZATION SNAPSHOT (First 12 Months)
Month | Payment | Principal | Interest | Balance
...

SELLER YIELD
Annual yield on note: [X]%
Total interest earned over term: $[X]
Comparable to: [X]% CD / [X]% money market

BUYER COST COMPARISON
[table]

SELLER PITCH POINTS
• [Point 1]
• [Point 2]
• [Point 3]
```

---

## Notes & Edge Cases
- **Due-on-sale clause:** If seller has an existing mortgage, carrying a second is possible but buyer should be aware of subordination. Flag this.
- **Balloon risk:** Always note the balloon date and refinancing plan.
- **Usury limits:** Interest rates vary by state. Flag if rate seems above 10% — suggest checking state usury laws.
- **Wrap mortgage:** If seller finance wraps an existing loan, use the `tc-creative-finance` skill for TC coordination.
- **Tax deferral:** Installment sale treatment (IRC §453) may allow seller to spread capital gains. Note this as a tax benefit but recommend seller consult a CPA.

## Related Skills
- `creative-finance-tc` — TC coordination for seller finance closings
- `tc-creative-finance` — Workflow for sub-to/seller carry transactions
- `loi-builder` — Draft LOI with seller finance terms
- `creative-offers-generator` — Generate multiple offer structures to present to seller
- `entity-structuring-advisor` — Optimal entity for holding seller-financed property
