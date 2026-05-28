# Skill: Deal P&L Statement (#95)

## Description
Generate a complete deal Profit & Loss statement from acquisition through disposition. Tracks all costs, revenue, and net profit for a single real estate transaction — flip, wholesale, or BRRRR.

## When to Use
- After closing a deal (flip, wholesale, BRRRR)
- During due diligence to project deal economics
- When reporting performance to partners or investors
- Year-end deal performance review

## Inputs Required
- Property address
- Purchase price
- Closing costs (acquisition)
- Rehab/renovation costs (if applicable)
- Holding costs (carrying costs: taxes, insurance, utilities, loan interest by month)
- Holding period (months)
- Sale price (actual or projected)
- Selling costs (agent commission %, closing costs, seller concessions)
- Financing details (hard money: rate, points, or cash deal)
- Assignment fee received (wholesale only)

## Outputs
- Line-item P&L with every cost category
- Gross profit (before taxes)
- Net profit estimate
- Equity multiple
- Return on invested capital (ROIC)
- Annualized ROI
- Cost basis summary

## Steps

### Step 1 — Gather Data
Collect all deal data (purchase, rehab, hold, sell). If projecting, use conservative assumptions.

### Step 2 — Build Cost Basis
```
Cost Basis = Purchase Price
           + Acquisition Closing Costs
           + Rehab Budget
           + Holding Costs (monthly × months held)
           + Financing Costs (points + interest)
```

### Step 3 — Calculate Net Proceeds
```
Net Proceeds = Sale Price
             - Agent Commission (typically 5-6%)
             - Selling Closing Costs (1-2%)
             - Seller Concessions
```

### Step 4 — Calculate Profit
```
Gross Profit = Net Proceeds - Cost Basis
Net Profit   = Gross Profit - (estimated taxes if applicable)
```

### Step 5 — Performance Metrics
```
ROIC = Net Profit / Cash Invested × 100
Annualized ROI = ROIC / (Holding Months / 12)
Equity Multiple = Net Proceeds / Cash Invested
```

### Step 6 — Output Report
Produce clean P&L with line items, metrics, and one-line summary.

## Example Prompts

**Quick P&L:**
"Build a deal P&L for this flip: bought for $145K, spent $38K on rehab, $8K in closing/holding costs, sold for $235K with 6% commission and $3K seller credits."

**Projection:**
"Project deal P&L: ARV $280K, buy at 72% ARV, $40K rehab, 4-month hold at $1,200/mo carrying cost, hard money at 12% + 2 points on $165K loan. What's my net?"

**Wholesale:**
"Calculate my wholesale profit: property under contract at $120K, assignment to end buyer at $135K. Title/closing fees ~$1,800."

## Output Format

```
DEAL P&L — [Address]
=============================
ACQUISITION
  Purchase Price:         $XXX,XXX
  Acquisition Costs:      $X,XXX
  --------------------------------
  Total In:               $XXX,XXX

RENOVATION
  Rehab Budget:           $XX,XXX

HOLDING COSTS
  Monthly Carry × X mo:  $X,XXX
  Loan Interest:          $X,XXX
  --------------------------------
  Total Hold:             $XX,XXX

FINANCING
  Origination Points:     $X,XXX
  --------------------------------

TOTAL COST BASIS:         $XXX,XXX

DISPOSITION
  Sale Price:             $XXX,XXX
  Agent Commission:       ($XX,XXX)
  Selling Costs:          ($X,XXX)
  Concessions:            ($X,XXX)
  --------------------------------
  Net Proceeds:           $XXX,XXX

PROFIT SUMMARY
  Gross Profit:           $XX,XXX
  ROIC:                   XX%
  Annualized ROI:         XX%
  Equity Multiple:        X.Xx
```

## Notes
- Always use conservative ARV and worst-case holding period for projections
- Hard money deals: don't forget origination points in cost basis
- BRRRR refinance: calculate as two separate events (rehab hold + refi proceeds)
- Log completed deal P&Ls to the Content Library as deal case studies
