# Skill: Capital Stack Builder (#98)

## Description
Structure and model a deal's capital stack — the layers of financing from senior debt through equity. Builds waterfall models, calculates preferred returns, and shows investor return projections. Used for raising capital, JV structuring, and syndication deal design.

## When to Use
- Raising private money for a deal
- Structuring a JV partnership
- Evaluating a syndication opportunity (GP or LP)
- Presenting a deal to investors with clear return projections
- Comparing financing structures (debt vs. equity, preferred vs. common)

## Inputs Required
- Total project cost (acquisition + rehab + carry + reserves)
- Expected net proceeds at exit
- Financing breakdown desired (how much debt, how much equity)
- Investor equity contribution amount
- Preferred return rate (if any)
- Equity split (GP/LP or investor/sponsor)
- Projected hold period
- Exit type (sale, refi, or both)

## Outputs
- Capital stack diagram (text-based)
- Waterfall calculation showing cash flow distribution
- Investor return summary (preferred return, equity multiple, IRR estimate)
- GP/sponsor return summary
- Sensitivity analysis (what happens at different exit prices)

## Steps

### Step 1 — Define the Stack Layers
Standard real estate capital stack (senior to junior):
```
1. Senior Debt (first lien mortgage) — lowest risk, first paid
2. Mezzanine Debt (second lien or subordinated) — higher rate
3. Preferred Equity — receives preferred return before common equity
4. Common Equity (GP + LP) — last in, highest risk/reward
```

### Step 2 — Size Each Layer
```
Total Project Cost:        $XXX,XXX
  Senior Debt (LTV %):    $XXX,XXX  (60-75% typical for rentals; 65-70% for flips)
  Mezzanine (if any):     $XX,XXX
  Equity Gap:             $XX,XXX   (Total Cost - Debt)
    GP Equity:            $X,XXX    (10-20% of equity)
    LP/Investor Equity:   $XX,XXX   (80-90% of equity)
```

### Step 3 — Waterfall Model
Distribution waterfall (in order):
```
Tier 1: Return of Capital
  → All investors receive 100% of invested capital back first

Tier 2: Preferred Return
  → Investors receive preferred return (e.g., 8% annualized) on invested capital
  → Accrues from day of investment

Tier 3: Promote Catch-up (if applicable)
  → GP catches up to its promoted interest percentage

Tier 4: Residual Split
  → Remaining profits split per agreed ratio (e.g., 70% LP / 30% GP)
```

### Step 4 — Calculate Investor Returns
```
Total Capital Invested:    $XX,XXX
Hold Period:               X months (X.X years)
Preferred Return Rate:     X%
Preferred Return $:        $X,XXX (annualized × hold period)

Net Proceeds at Exit:      $XXX,XXX
Less: Debt Payoff:         ($XXX,XXX)
Net Equity Proceeds:       $XXX,XXX

Waterfall Distribution:
  Return of Capital:       $XX,XXX  → to investors
  Preferred Return:        $X,XXX   → to investors
  Residual (LP share):     $X,XXX   → to investors
  Residual (GP share):     $X,XXX   → to GP/sponsor

Investor Summary:
  Total Return:            $XX,XXX
  Equity Multiple:         X.Xx
  Annualized Return (IRR): ~XX%
```

### Step 5 — Sensitivity Table
Show returns at ±10-15% exit prices.

## Example Prompts

**JV deal structure:**
"Structure a JV for this flip: $220K total cost, hard money covers $165K at 12%. I need $55K from a private investor. I want to offer 10% preferred + 50/50 split. Show the waterfall at $295K sale."

**Syndication LP analysis:**
"I'm evaluating this LP deal: $50K invest, 8% preferred, 70/30 split, 3-year hold, projected $85K back. What's my equity multiple, annualized return, and what happens if they only return $75K?"

**Capital stack sizing:**
"I need to raise $120K in equity for a duplex buy-and-hold. Total project cost $340K. Want to offer a 9% pref with 80/20 split. Walk me through the stack and what I'd owe investors at a 5-year hold with $420K value refi."

## Output Format

```
CAPITAL STACK — [Property/Deal Name]
=====================================

SOURCES
  Senior Debt (hard money):   $XXX,XXX   (XX% LTC)
  Private Equity:             $XX,XXX    (XX% LTC)
  GP Equity:                  $X,XXX     (XX% LTC)
  ─────────────────────────────────────
  Total:                      $XXX,XXX

TERMS
  Preferred Return:           X% per year
  Equity Split:               XX% LP / XX% GP
  Hold Period:                X months

WATERFALL AT EXIT ($XXX,XXX sale)
  Debt Payoff:                ($XXX,XXX)
  Net Equity Pool:            $XXX,XXX
  → Return of Capital:        $XX,XXX    → investor
  → Preferred Return:         $X,XXX     → investor
  → Residual (LP share):      $X,XXX     → investor
  → Residual (GP promote):    $X,XXX     → sponsor

INVESTOR RETURNS
  Capital In:                 $XX,XXX
  Total Back:                 $XX,XXX
  Equity Multiple:            X.Xx
  Annualized Return:          ~XX%

SENSITIVITY
  Exit $XXX,XXX → Investor: $XX,XXX (X.Xx) | GP: $X,XXX
  Exit $XXX,XXX → Investor: $XX,XXX (X.Xx) | GP: $X,XXX
  Exit $XXX,XXX → Investor: $XX,XXX (X.Xx) | GP: $X,XXX
```

## Notes
- Always model downside scenario (10-15% below projected exit)
- Preferred return is NOT guaranteed — clarify this with investors in writing
- JV vs. syndication: if >35 investors, consult securities attorney (Reg D may apply)
- GP promotes are earned — justify with value-add execution, not just capital raise
