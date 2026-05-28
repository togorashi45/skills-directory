# Value-Add Business Plan Builder — SKILL.md

## Description
Builds a full value-add renovation and repositioning plan for a multifamily or residential property. Takes current rents, market rents, unit condition, and CapEx budget. Outputs a detailed business plan with unit-turn schedule, rent bump projections, ROI by renovation tier, and a timeline to stabilized NOI.

## When to Use
- Evaluating a value-add acquisition before LOI
- Building a business plan for a lender or equity partner
- Deciding which renovation upgrades have the best rent premium capture
- Projecting the timeline from acquisition to stabilized, higher NOI

## Inputs
| Field | Required | Notes |
|-------|----------|-------|
| Unit mix (count + type) | Yes | e.g., 10x 1BR, 10x 2BR |
| Current rents by unit type | Yes | |
| Market rents (renovated) | Yes | Verify via local comps |
| Current occupancy | Yes | |
| Renovation scope | Yes | Light, standard, or premium |
| CapEx budget (total or per unit) | Yes | |
| Unit turn pace | Yes | Units/month you can realistically turn |
| Vacancy loss during renovation | Yes | Estimate % of units offline at a time |
| Hold period | Yes | |
| Target exit cap rate | Yes | |

## Renovation Tier Definitions

### Light ($3,000-6,000/unit)
- Paint throughout
- New fixtures (lighting, plumbing)
- Cabinet hardware and refinished counters
- Appliance refresh (not full replace)
- Deep clean + carpet
- **Typical rent bump:** $75-150/mo

### Standard ($6,000-12,000/unit)
- All of Light, plus:
- New LVP flooring
- New appliances (full set)
- Updated kitchen cabinets or refinish
- Bathroom vanity + tile refresh
- **Typical rent bump:** $150-250/mo

### Premium ($12,000-20,000/unit)
- All of Standard, plus:
- Full kitchen gut (granite/quartz, new cabinets)
- Bathroom tile-to-ceiling
- In-unit washer/dryer hookups or stackable
- Smart home package
- **Typical rent bump:** $250-400/mo

## Outputs
1. **Unit Turn Schedule** — timeline showing units renovated per month
2. **Rent Roll Progression** — current vs. stabilized rent roll
3. **NOI Bridge** — current NOI to stabilized NOI with each step
4. **CapEx Budget Summary** — total investment with contingency
5. **ROI by Tier** — return on renovation spend for each upgrade level
6. **Vacancy Loss During Renovation** — cost of lost rent while turning units
7. **Value Created** — (Stabilized NOI - Current NOI) / Exit Cap Rate
8. **Stabilization Timeline** — months to full occupancy at new rents
9. **Executive Summary** — 1-page business plan narrative for lenders/partners

## Steps

### Step 1 — Establish Baseline
```
Current NOI = (Current Rents × Units × 12 × Occupancy%) - Expenses
Current Value = Current NOI / Going-In Cap Rate
```

### Step 2 — Select Renovation Tier
Based on market positioning and return analysis. Ask: what tier do renovated comps support? Don't over-renovate beyond what the submarket will absorb.

### Step 3 — Build Unit Turn Schedule
```
Month 1-3: Phase 1 (vacate + turn X units)
Month 4-6: Phase 2 (lease up Phase 1, turn Phase 2)
Continue until all units turned
```
Rule of thumb: turn 10-15% of units per month to maintain cash flow.

### Step 4 — Calculate ROI by Renovation
```
Annual Rent Bump = Monthly Bump × 12
Simple Payback = CapEx per Unit / Annual Rent Bump
Value Created per Unit = Annual Rent Bump / Exit Cap Rate
Net Value Creation = Value Created - CapEx Cost
ROI = Net Value Creation / CapEx Cost
```

Example: $9,000 reno → $200/mo bump → $2,400/yr bump
At 6.0% exit cap: value created = $2,400 / 0.06 = $40,000
Net value: $40,000 - $9,000 = $31,000
ROI: 344%

### Step 5 — Model Vacancy Loss
```
Renovation Period Vacancy = (Avg Units Offline × Monthly Rent) × Renovation Months
This is the "cost of turning" — subtract from value creation calculation
```

### Step 6 — Build NOI Bridge
Show the step-by-step path from current to stabilized NOI:
| Stage | Rents | Vacancy | Expenses | NOI |
|-------|-------|---------|----------|-----|
| Day 1 (current) | | | | |
| 50% renovated | | | | |
| Stabilized | | | | |

### Step 7 — Value Creation Summary
```
Stabilized NOI = Fully renovated, market rents, market vacancy
Exit Value = Stabilized NOI / Exit Cap Rate
Value Created = Exit Value - (Purchase Price + CapEx + Carrying Costs)
```

### Step 8 — Executive Summary (for lenders/partners)
One-page narrative covering:
- Property overview and location
- Current condition and opportunity
- Renovation plan (tier, scope, timeline)
- Pro forma NOI at stabilization
- Return projections (CoC, IRR, equity multiple)
- Exit strategy

## Example Prompt
"Build a value-add plan for a 20-unit Class C apartment complex in Fort Worth, TX. Purchase price $1.2M. Current rents average $750/unit (2BR), market rents for renovated units are $1,050. 18 of 20 units need standard renovations at ~$9,000/unit. 2 units already renovated at $1,050. Current occupancy 90%. I can turn 3 units/month. Target exit at 6.0% cap in 3 years. Build me the plan."

## Scripts
See `scripts/` folder:
- `unit-turn-schedule.py` — Month-by-month turn and lease-up schedule
- `roi-by-tier.py` — Return analysis for light/standard/premium renovations
- `noi-bridge.py` — Current to stabilized NOI progression
- `value-add-exec-summary.py` — Generate lender-ready executive summary
