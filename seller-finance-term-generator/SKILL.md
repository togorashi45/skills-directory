# Seller Finance Term Generator — Skill #74

## Description
Generate seller financing proposals with multiple term options tailored to a specific deal. Produces 3 structured offer scenarios (conservative, moderate, aggressive) showing purchase price, down payment, interest rate, monthly payment, and total yield to the seller. Designed for buyers making seller-finance offers and for sellers evaluating what to accept.

## When to Use
- Making a seller-finance offer on a property
- Seller is asking full price but you want creative terms
- Seller needs income / monthly cash flow (not a lump sum)
- You want to acquire without bank financing
- Building a note for long-term passive income

## Inputs
```
- Property address
- Seller's asking price
- Buyer's target purchase price
- Buyer's available down payment
- Target monthly payment (what buyer can afford)
- Current market interest rates (for reference)
- Seller's needs: cash flow vs. full payoff vs. flexible
- Intended use: hold/rent or flip
- Monthly rental income potential
```

## Outputs
For each of 3 scenarios:
- Purchase price
- Down payment
- Seller-financed note amount
- Interest rate
- Term (years)
- Monthly P&I payment
- Balloon payment (if any) and when
- Total interest paid to seller over note life
- Total seller yield
- Buyer cash-on-cash return (if rental)

## Steps

### Step 1 — Assess Seller Motivation
Ask or infer:
- Does the seller NEED cash now or are they open to payments?
- Is the seller concerned about taxes? (Installment sale = spread gains over time)
- Does the seller want to keep receiving income? (Rate matters more than price)
- Is the seller just trying to move the property quickly? (Price flexibility)

### Step 2 — Build Three Scenarios

**Scenario A — Seller-Friendly (Highest Yield)**
- Higher purchase price (at or near ask)
- Lower down payment (5-10%)
- Higher interest rate (6-8%)
- Longer term (20-30 years)
- Seller gets: high monthly income, maximum total return

**Scenario B — Balanced Terms**
- Moderate price (90-95% of ask)
- Moderate down (10-15%)
- Market rate interest (5-7%)
- Mid term (15-20 years), possible balloon at 5-7 years
- Both parties win

**Scenario C — Buyer-Friendly (Best Cash Flow)**
- Lower price (80-90% of ask)
- Larger down payment (20%+) or creative structure
- Lower rate (4-5%)
- Shorter amortization with balloon
- Buyer gets: best monthly cash flow, option to refi out

### Step 3 — Calculate Monthly Payment for Each
Use standard amortization:
```
M = P × [r(1+r)^n] / [(1+r)^n - 1]
P = Note amount, r = monthly rate, n = months
```

### Step 4 — Calculate Seller Yield
```
Total received = (Monthly Payment × Months) + Down Payment
Total yield = Total received - Property value at time of sale
Annualized yield = IRR of cash flows
```

### Step 5 — Output Comparison Table
Present all 3 scenarios side by side.

### Step 6 — Recommend Best Fit
Based on seller motivation and buyer cash flow, recommend which scenario to lead with.

## Example Prompt
```
Generate seller finance terms for:
- Property: 789 Pine St, Lubbock TX 79401
- Seller asking: $180,000
- Market value: $175,000
- Market rent: $1,400/mo
- I have $25,000 available for down payment
- I want my payment under $1,000/mo
- Seller is 68, wants retirement income, not planning to invest the proceeds
```

## Example Output Format
```
SELLER FINANCE PROPOSAL — 789 Pine St, Lubbock TX

─────────────────────────────────────────────────────
               Scenario A    Scenario B    Scenario C
─────────────────────────────────────────────────────
Purchase Price  $180,000      $170,000      $160,000
Down Payment    $15,000       $20,000       $30,000
Note Amount     $165,000      $150,000      $130,000
Interest Rate   7.5%          6.5%          5.0%
Term            30 years      20 yr / 7 bal 15 yr / 5 bal
Monthly Pmt     $1,154        $1,118        $1,028
Balloon         None          $105K in yr 7 $90K in yr 5
─────────────────────────────────────────────────────
Total Paid      $430,440      $188,920*     $150,120*
Seller Yield    8.9% IRR      7.1% IRR      5.8% IRR
─────────────────────────────────────────────────────
*Includes balloon payoff at end of term

Cash Flow (rent - payment):
  Gross Rent:   $1,400
  Scenario A:   +$246/mo
  Scenario B:   +$282/mo
  Scenario C:   +$372/mo

RECOMMENDATION: Lead with Scenario A — seller wants income, 30-year term
maximizes monthly checks. Scenario B as fallback if they want a balloon exit.
```

## Notes
- In Texas, seller financing on residential property may require RMLO if seller does more than 3 deals/year (Dodd-Frank safe harbor)
- Use a licensed note servicer (Bismark, NoteSmith, etc.) to handle payments
- Secure with a Deed of Trust (not just a contract for deed / land contract)
- File a promissory note and DOT with the county immediately at closing
- Installment sale tax benefit: seller spreads capital gains over the note term
- If seller is nervous about default risk, offer a personal guarantee or additional collateral
