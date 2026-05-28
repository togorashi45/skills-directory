# Seller Financing Calculator — Skill #41

## Description
Calculate complete seller financing scenarios including payment schedules, amortization, balloon payments, and return comparisons. Generates term sheets, compares seller finance vs. cash sale outcomes, and produces payment schedules for buyers and sellers.

Use when: structuring seller carryback transactions, comparing financing options, or preparing seller finance proposals.

## Inputs
- Purchase price
- Down payment amount or percentage
- Seller carryback amount (auto-calculated if down payment provided)
- Interest rate (annual)
- Loan term (years)
- Amortization period (if different from term — e.g., 30-year amort with 5-year balloon)
- Balloon payment: `yes` | `no`
- Balloon term (if applicable)
- First payment date
- Payment frequency: `monthly` | `bi-weekly` | `quarterly`

## Outputs
- Monthly payment amount
- Total interest over loan life
- Balloon payment amount (if applicable)
- Full amortization schedule
- Seller's total return comparison (finance vs. cash)
- Buyer's cost comparison (seller finance vs. bank loan)
- Printable term sheet

## Trigger Phrases
- "calculate seller financing"
- "seller carryback calculator"
- "owner finance payment schedule"
- "balloon payment calculator"
- "compare seller finance vs cash"
- "generate seller finance term sheet"

---

## Steps

### Step 1 — Collect Inputs

Gather all deal parameters. Marcus calculates derived values:

```
Loan Amount = Purchase Price - Down Payment
Monthly Rate = Annual Rate / 12
Number of Payments = Loan Term × 12
```

### Step 2 — Calculate Payment

Using standard amortization formula:

```
Payment = P × (r(1+r)^n) / ((1+r)^n - 1)

Where:
P = Principal (loan amount)
r = Monthly interest rate
n = Total number of payments
```

### Step 3 — Generate Amortization Schedule

Marcus produces payment-by-payment breakdown showing:
- Payment number
- Payment date
- Payment amount
- Principal portion
- Interest portion
- Cumulative interest
- Remaining balance

### Step 4 — Calculate Balloon (if applicable)

If balloon term < amortization term:
- Calculate remaining balance at balloon date
- This becomes the balloon payment due

### Step 5 — Generate Comparisons

**Seller's perspective:**
- Cash sale: [amount] today
- Seller finance: [down payment] + [monthly × term] + [balloon if applicable]
- Difference: [total seller finance return] vs. [cash amount]
- Time value adjustment (optional)

**Buyer's perspective:**
- Seller finance total cost: [purchase price + total interest]
- Bank loan comparison: [at current market rates]
- Savings/premium analysis

---

## Calculation Examples

### Example 1: Straight Amortization (No Balloon)

**Inputs:**
- Purchase price: $250,000
- Down payment: $25,000 (10%)
- Loan amount: $225,000
- Interest rate: 7%
- Term: 30 years
- Amortization: 30 years

**Outputs:**
- Monthly payment: $1,496.48
- Total payments: $538,732.80
- Total interest: $313,732.80
- No balloon

**Seller's return:** $538,733 over 30 years vs. $225,000 cash

---

### Example 2: Balloon Structure

**Inputs:**
- Purchase price: $250,000
- Down payment: $25,000 (10%)
- Loan amount: $225,000
- Interest rate: 7%
- Term: 5 years (balloon)
- Amortization: 30 years

**Outputs:**
- Monthly payment: $1,496.48 (amortized over 30 years)
- Payments made: $89,788.80 (60 months)
- Principal paid down: $19,280.23
- Balloon payment: $205,719.77
- Total interest paid: $89,788.80 - $19,280.23 = $70,508.57

**Seller's return:** $25,000 down + $89,789 payments + $205,720 balloon = $320,509 over 5 years

---

### Example 3: Interest-Only with Balloon

**Inputs:**
- Purchase price: $250,000
- Down payment: $50,000 (20%)
- Loan amount: $200,000
- Interest rate: 8%
- Term: 3 years
- Interest-only: Yes

**Outputs:**
- Monthly payment: $1,333.33 (interest only)
- Payments made: $48,000 (36 months)
- Balloon payment: $200,000 (full principal)
- Total interest: $48,000

**Seller's return:** $50,000 down + $48,000 interest + $200,000 balloon = $298,000 over 3 years

---

## Output Formats

### Summary View (Quick)

```
SELLER FINANCING SUMMARY
═══════════════════════════════════════════

Deal Structure:
  Purchase Price:       $[amount]
  Down Payment:         $[amount] ([X]%)
  Loan Amount:          $[amount]

Terms:
  Interest Rate:        [X]% per annum
  Term:                 [X] years
  Amortization:         [X] years
  Payment Frequency:    Monthly

Payment Details:
  Monthly Payment:      $[amount]
  First Payment Due:    [date]
  Balloon Payment:      $[amount] due [date] (if applicable)

Totals:
  Total of Payments:    $[amount]
  Total Interest:       $[amount]
  
Seller Comparison:
  Cash Sale Proceeds:   $[loan amount]
  Seller Finance Total: $[down + payments + balloon]
  Additional Return:    $[difference] ([X]% more)
═══════════════════════════════════════════
```

### Term Sheet (Formal)

```
SELLER FINANCING TERM SHEET
═══════════════════════════════════════════════════════

Property: [Address]
Date: [Date]

PURCHASE TERMS:
  Purchase Price:           $[amount]
  Earnest Money Deposit:    $[amount]
  Down Payment at Closing:  $[amount]

FINANCING TERMS:
  Loan Amount:              $[amount]
  Interest Rate:            [X]% per annum
  Loan Type:                [Fixed / Adjustable]
  Amortization Period:      [X] years
  Maturity Date:            [Date] ([X] years)
  Monthly Payment:          $[amount]
  First Payment Due:        [Date]
  Late Fee:                 $[amount] or [X]% after [day] of month

BALLOON PAYMENT:
  [If applicable: $[amount] due on [date]]

PREPAYMENT:
  [No penalty / [X]% penalty for first [Y] years / Other]

DEFAULT PROVISIONS:
  Grace Period: [X] days
  Default Rate: [X]%
  Collection Costs: Borrower pays

SECURITY:
  Collateral: Subject property
  Security Instrument: Deed of Trust / Mortgage

CLOSING:
  Closing Date: [Date]
  Closing Agent: [Title Company]
  Title Insurance: Lender's policy required

═══════════════════════════════════════════════════════
This term sheet is for discussion purposes only and 
constitutes neither an offer nor a commitment to lend.
```

### Amortization Schedule (Full)

```
AMORTIZATION SCHEDULE
═══════════════════════════════════════════════════════

Payment | Date       | Payment  | Principal | Interest | Balance
--------|------------|----------|-----------|----------|----------
  1     | [date]     | $[amt]   | $[amt]    | $[amt]   | $[bal]
  2     | [date]     | $[amt]   | $[amt]    | $[amt]   | $[bal]
  ...   | ...        | ...      | ...       | ...      | ...
--------|------------|----------|-----------|----------|----------
TOTALS  |            | $[amt]   | $[amt]    | $[amt]   | $[bal]

═══════════════════════════════════════════════════════
```

---

## Seller Comparison Analysis

### Why Sellers Choose Financing

**Financial Benefits:**
- Higher total return (interest income)
- Installment sale tax treatment (spread capital gains)
- Continued income stream
- Secured by property they know
- Often higher price than cash sale

**Non-Financial Benefits:**
- Helping buyer who can't get bank loan
- Faster closing (no bank underwriting)
- Flexibility in terms
- Estate planning tool

### Comparison Table

| Scenario | Cash Sale | Seller Finance (30yr) | Seller Finance (5yr balloon) |
|----------|-----------|----------------------|------------------------------|
| Sale Price | $250,000 | $265,000 | $260,000 |
| Down Payment | — | $26,500 | $26,000 |
| Monthly Income | — | $1,590 | $1,558 |
| Balloon Payment | — | — | $208,000 |
| **Total Return** | **$250,000** | **$526,900** | **$316,480** |
| Time to Full Payment | Immediate | 30 years | 5 years |

---

## Buyer Cost Analysis

### Seller Finance vs. Bank Loan

| Factor | Bank Loan (7.5%) | Seller Finance (6.5%) | Difference |
|--------|-----------------|----------------------|------------|
| Down Payment | $25,000 | $25,000 | — |
| Monthly Payment | $1,576 | $1,423 | -$153/month |
| Total Interest (30yr) | $342,360 | $287,280 | -$55,080 |
| Closing Costs | $7,500 | $3,500 | -$4,000 |
| **Total Cost** | **$574,860** | **$515,780** | **-$59,080** |

*Note: Seller finance often saves buyers money while earning sellers more — win-win structure.*

---

## Scripts & Templates

Located in `scripts/` directory:
- `amortization-calculator.py` — Generate full amortization schedule
- `term-sheet-generator.py` — Create formatted term sheet
- `seller-comparison.py` — Compare cash vs. finance scenarios
- `balloon-calculator.py` — Calculate balloon payment amounts

---

## Common Structures

### The "Easy Exit" (3-Year Balloon)
- Amortized over 30 years
- Balloon at 3 years
- Buyer plans to refinance or sell
- Seller gets high interest, quick principal return

### The "Lifetime Income" (30-Year Straight)
- Full 30-year amortization
- No balloon
- Seller wants retirement income
- Higher total return, longer commitment

### The "Wrap Mortgage"
- Existing loan: $150K at 4%
- Sale price: $250K
- Seller carries $100K wrap at 8%
- Buyer pays: $716 (underlying) + $734 (wrap) = $1,450 total
- Seller earns 8% on their equity, 4% spread on underlying

### The "Second Position Carryback"
- Bank loan: 80% LTV at 7%
- Seller carries: 15% at 8%
- Buyer puts down: 5%
- Seller earns higher rate on smaller, riskier portion

---

## Risk Factors & Mitigation

### For Sellers

**Risk:** Buyer defaults
- Mitigation: 10%+ down payment, strong credit check, secured by first deed of trust

**Risk:** Property value decline
- Mitigation: Conservative LTV (80% max), buyer skin in game

**Risk:** Buyer's failure to pay property taxes/insurance
- Mitigation: Escrow account requirement, annual verification

### For Buyers

**Risk:** Due-on-sale in wrap structures
- Mitigation: Silent arrangement, or confirm seller's comfort level

**Risk:** Seller bankruptcy
- Mitigation: Record security instrument immediately, title insurance

**Risk:** Balloon can't be refinanced
- Mitigation: Start refinancing process 6+ months before balloon

---

## Legal & Compliance Notes

- **Dodd-Frank:** Seller financing restrictions if seller is investor (max 3 seller-financed properties/year, no balloon under 5 years if not primary residence)
- **Usury laws:** Check state maximum interest rates
- **Licensing:** RMLO (Residential Mortgage Loan Originator) may be required in some states
- **Disclosures:** Required federal and state disclosures vary
- **Escrow:** Consider requiring escrow for taxes/insurance
- **Late fees:** Must comply with state limits

**Always use:**
- Experienced real estate attorney
- Title company familiar with seller financing
- Properly recorded security instrument
- Lender's title insurance policy

---

## Integration Notes

- Works with **Skill #40 (Creative Offers Generator)** — use to compare seller finance to other structures
- Works with **Skill #27 (Creative Finance TC Coordination)** — generate closing checklist for seller finance deals
- Works with **Skill #12 (ARV Calculator)** — verify value supports loan amount
- Works with **Skill #26 (TC Intro Email)** — coordinate title/attorney for seller finance closing

---

## Rules

1. **Always run the numbers** — surprises kill deals
2. **Show sellers the comparison** — most don't understand the income potential
3. **Plan for the balloon** — either side could be scrambling if unprepared
4. **Document everything** — seller finance disputes get messy
5. **Comply with Dodd-Frank** — federal violations are serious

---

*Last updated: 2026-04-09*
