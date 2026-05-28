---
name: re-value-add-identifier
description: "Value-add opportunity identifier (#89). Score multifamily assets for renovation upside, rent premiums, ancillary revenue, and expense optimization to focus capital on the highest-return plays."
---

# Skill: Value-Add Opportunity Identifier (#89)

## Purpose
Before writing a business plan, run this skill to see where the biggest value-add wins live inside a property. It combines rent roll data, expense ratios, market benchmarks, and physical condition notes to produce a ranked list of upgrades or operational plays along with estimated ROI and payback.

## Required Inputs
- Deal overview: property name, address, vintage, construction type, unit mix, current occupancy
- Rent roll and T12 expenses (cleaned outputs from `re-rent-roll-analyzer` and `re-noi-analyzer` work best)
- Market rent comps for renovated vs. classic units
- Capex cost assumptions per upgrade (unit interior refresh, amenity add, parking monetization, RUBS install, smart locks, etc.)
- Optional: surveys or reviews highlighting tenant pain points, maintenance backlog, underwriting target returns

## Workflow
1. **Baseline capture**
   - Pull current rent by unit type, vacancy, economic loss, expense ratio, ancillary income per unit
   - Identify existing renovation status tags (classic, partial, premium)

2. **Gap sizing**
   - Compare current average rent to renovated comp levels and to nearby properties
   - Highlight utility recovery gaps (is RUBS absent? is parking free?)
   - Benchmark expenses vs. peers to find line items for efficiency (payroll, utilities, contracts)

3. **Playbook generation**
   - Build candidate initiatives such as interior upgrade, smart thermostats, laundry installation, pet amenity, storage lockers, RUBS rollout, wifi monetization, contract re-bids
   - For each, estimate cost, rent/expense impact, implementation time, disruption level

4. **Scoring & prioritization**
   - Score each play on five factors: financial lift (NPV), time to payback, execution complexity, tenant impact, strategic alignment
   - Weight factors using sponsor inputs (ex: cash flow vs. equity growth priority)
   - Output ranked list with top, medium, long-term actions

5. **Plan assembly**
   - Combine top initiatives into a phased roadmap (0-90 days, 90-180, 180+)
   - Provide capex budget summary, projected rent premium, new NOI, and projected value at chosen cap rate

## Output Template
```
VALUE-ADD SCORECARD - [PROPERTY]
Units: __ | Vintage: ____ | Occupancy: __% | Current NOI: $___

TOP PLAYS
1. Interior refresh (20 classic 2x2 units)
   - Cost: $12,500/unit | Premium: +$275 | Payback: 46 months | Score: 88/100
2. RUBS rollout (water + sewer)
   - Cost: $15k setup | Revenue: $65/unit/mo | Payback: 12 months | Score: 82/100
3. Replace landscaping contract
   - Savings: $22k/yr | Execution: low | Score: 74/100

ROADMAP
Phase 1 (0-90d): Launch RUBS, renegotiate landscaping, pilot 4 unit turns
Phase 2 (90-180d): Full 20 unit renovation wave, add package lockers
Phase 3 (180+d): Evaluate covered parking add-on, solar credits

FINANCIAL IMPACT
- Projected stabilized rent: $___ (+$___/unit)
- Expense savings: $___ per year
- New NOI: $___ | Value @ ___% cap: $___ (Δ $___)
```

## Integrations
- Pulls rent gap data directly from `re-rent-roll-analyzer`
- Pushes recommended plays into ClickUp or Notion project board with cost and owner
- Feeds revised NOI into `re-multifamily-underwriting`, `re-cash-flow-projector`, and investor update templates

## QA Checklist
- All cost and premium assumptions cite either provided inputs or benchmark defaults
- Payback periods reflect both revenue lift and expense savings
- Roadmap phases align with unit availability (no overlap with heavy expiration months)
- Output lists at least one quick win (<90 days) and one longer-horizon project
- Final value calc references exit cap provided by user or defaults to market cap from `re-cap-rate-tracker`
