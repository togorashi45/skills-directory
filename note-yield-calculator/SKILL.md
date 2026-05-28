# Note Yield Calculator — Skill #129

## Description
Calculate the true yield on a real estate note from the buyer's perspective. Works backward from the purchase price to determine yield at basis, cash-on-cash return, and total profit potential. Handles performing and non-performing notes, discounted payoffs, and partial purchases.

Use when: evaluating a note purchase, comparing yield across multiple notes, pricing a note to sell, or stress-testing yield scenarios against different payoff timelines.

## Trigger Phrases
- "What's my yield on this note?"
- "Calculate note yield"
- "Note yield calculator"
- "What return am I getting on this note?"
- "Yield at basis"
- "How much should I pay for this note?"
- "Price this note at X% yield"
- "Cash-on-cash on a note"

## Inputs Required
**Required — Loan Terms:**
- UPB (unpaid principal balance)
- Interest rate on the note
- Monthly payment amount
- Remaining term (months)
- Lien position (1st or 2nd)

**Required — Purchase:**
- Purchase price paid (or target price)
- Acquisition costs (legal, title, due diligence — estimate if unknown)

**Optional — Exit / Resolution:**
- Expected resolution method: payoff, foreclosure + resale, loan mod, or hold to maturity
- Timeline to resolution (months) — if not hold-to-maturity
- Estimated REO value (if foreclosure path)
- Foreclosure costs estimate (by state — use $5K–$20K as default range if unknown)
- Reinstatement probability (% chance borrower cures)

## What This Skill Produces
1. **Yield Summary Card**
   - Yield at basis (IRR approximation from purchase price)
   - Cash-on-cash return (annual cash flow ÷ purchase price)
   - Total return ($) if held to maturity
   - Annualized return %

2. **Scenario Analysis** — three paths:
   - **Scenario A — Hold to Maturity**: monthly payments to term
   - **Scenario B — Discounted Payoff (DPO)**: borrower pays off early
   - **Scenario C — Foreclosure + REO Sale**: take the property

3. **Price-to-Yield Table** — shows what purchase price achieves common yield targets (10%, 12%, 15%, 18%, 20%)

4. **Key Metrics**
   - Basis LTV (purchase price ÷ BPO)
   - Equity cushion ($)
   - Monthly cash flow (if performing)
   - Break-even months

## Step-by-Step Process

### Step 1 — Gather Loan Data
Collect UPB, rate, payment, remaining term, and lien position. If payment is unknown, calculate: use standard amortization for remaining term at current rate.

### Step 2 — Apply Purchase Price
Subtract purchase price from UPB to establish discount. Discount % = (UPB − Purchase Price) ÷ UPB.

### Step 3 — Calculate Yield at Basis
Use IRR logic: the yield is the rate at which the present value of future cash flows (payments received) equals the purchase price. For performing notes held to maturity, this is a straightforward time-value-of-money calculation.

**Formula shortcut (approximating):**
Monthly yield = solve for r where:
Purchase Price = Σ (Monthly Payment ÷ (1+r)^n) for n = 1 to remaining months

Annualized yield = (1 + monthly r)^12 − 1

### Step 4 — Run Scenario Analysis
For each scenario, calculate total cash received minus total invested. Adjust for timeline, foreclosure costs, and REO proceeds where applicable.

### Step 5 — Build Price-to-Yield Table
Solve for purchase price at each yield target (10% through 20% in 2% increments). Show as a reference table.

### Step 6 — Output Summary
Present yield card, scenario comparison, and price-to-yield table. Flag if basis LTV > 85% (limited equity protection) or if yield < 10% (below typical note investor threshold).

## Key Formulas

**Yield at Basis (approximation):**
- Monthly payment × remaining months = gross cash received
- Gross cash received − purchase price = gross profit
- Annualized yield ≈ (gross profit ÷ purchase price) ÷ (remaining term months ÷ 12)

**Basis LTV:**
- Purchase Price ÷ BPO × 100

**Equity Cushion:**
- BPO − UPB (protection above the note)

**Cash-on-Cash (performing notes):**
- Annual payments ÷ Purchase Price × 100

## Important Caveats
- These calculations assume timely payment (performing note). Non-performing notes require scenario-weighted analysis.
- State foreclosure timelines significantly affect NPL yield (judicial vs. non-judicial).
- Always confirm remaining term and current payment status before finalizing.
- Factor in servicing costs ($25–$50/month) for accurate net yield.

## Related Skills
- **Skill #121** (Note Portfolio Tracker): Track yield across entire portfolio
- **Skill #128** (Note Tape Screener): Pre-screen tapes before full yield calc
- **Skill #130** (Note Due Diligence): Validate inputs before buying
- **Skill #131** (Note Workout Strategy): If NPL — plan the path to resolution
