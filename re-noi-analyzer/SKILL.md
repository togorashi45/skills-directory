---
name: re-noi-analyzer
description: "Net Operating Income analyzer (#86). Normalize revenue and expenses, benchmark cost ratios, surface add-backs, and explain NOI swings before presenting a deal to lenders or partners."
---

# Skill: NOI Analyzer (#86)

## Purpose
Use this skill whenever you need a defendable NOI for a multifamily or mixed-use asset. It ingests raw T12s, rent rolls, and pro formas, cleans the numbers, runs expense benchmarks, and returns an annotated NOI statement with call-outs for anything outside of normal ranges.

## Required Inputs
- Deal summary: property name, address, unit count, asset class (A/B/C), market, occupancy
- Financials: trailing twelve month income statement (CSV, Excel, or pasted table) plus most recent monthly P&L if T12 is stale
- Rent roll (for cross-checking vacancy, other income, concessions)
- Projections or OM assumptions if available (to compare sponsor vs. actual)
- Market benchmarks: target expense ratio, local taxes as percent of value, insurance guidance, utility cost norms

## Workflow
1. **Ingest & sanity check**
   - Load T12 and rent roll via `nano-pdf`, `int-pdf`, or spreadsheet parser
   - Confirm total units, occupancy, and GPR match rent roll
   - Flag missing months or partial periods

2. **Revenue normalization**
   - Separate scheduled rent, loss-to-lease, physical vacancy, economic vacancy, bad debt, concessions
   - Normalize other income (RUBS, parking, pet, laundry). Annualize seasonal items
   - Note any one-time credits or forfeited deposits to remove from NOI

3. **Expense normalization**
   - Group expenses into taxes, insurance, payroll, repairs, contract services, utilities, admin, marketing, management fee, reserves
   - Remove capitalized costs (roof, HVAC, make-ready overhauls) and reclassify to reserves if appropriate
   - Adjust property taxes to post-acquisition value (mill rate × purchase price unless capped)
   - Apply insurance quotes if market spike is underway

4. **Benchmarking & variance analysis**
   - Compare each category to per-unit and percentage-of-EGI benchmarks (ex: payroll $1,200–$1,800 per unit for 75+ units)
   - Highlight items ±15% from benchmarks and add commentary (ex: "Water $1,050/unit vs. norm $700. Likely leaks or master meter")
   - Calculate overall expense ratio and expense per unit

5. **NOI build & sensitivity**
   - Produce current NOI and stabilized NOI (after taxes reset, loss-to-lease burn-off, normalized expenses)
   - Run sensitivity table for vacancy (8%, 10%, 12%) and expense inflation (baseline, +5%, +10%)
   - Drop in lender DSCR thresholds for reference

6. **Narrative & recommendations**
   - Summarize three biggest drags on NOI and three upside levers
   - Suggest diligence questions (ex: "Confirm payroll allocation vs. sister properties")
   - Provide go/no-go note for underwriting team

## Output Template
```
NOI ANALYZER - [PROPERTY]
Units: __  |  Occupancy: __%  |  Expense Ratio: __%

CURRENT NOI (T12 normal): $___  (@ cap __%)
STABILIZED NOI:          $___  (@ cap __%)
DSCR @ loan quote: ___x   |   Expense/Unit: $___

FLAGGED VARIANCES
1. Taxes $___ (___% of EGI) vs. market __% - reset on sale to $___
2. Payroll $___/unit vs. benchmark $___
3. Utilities $___/unit - water 40% above peers, investigate leaks

UPSIDE LEVERS
- Burn loss-to-lease of $___ over __ months
- Bill back RUBS ($___/unit)
- Insurance quote indicates $___ savings if shopped

SENSITIVITY SNAPSHOT (NOI)
Vacancy 8%  |  Base expenses: $___
Vacancy 10% |  Base expenses: $___
Vacancy 10% |  +5% expenses: $___
```

## Benchmarks Reference
- Vacancy defaults: 8% for stabilized B/C, 10% for heavy value-add, 5% for core assets
- Management fee: 3% of EGI (6% if <50 units)
- Replacement reserves: $250/unit for agency debt, $300/unit for heavy lifts
- Utilities: $600–$900/unit (owner paid gas/electric) plus $150/unit water/sewer if not RUBS
- Payroll: $1,200–$1,800/unit for onsite staff when >75 units

## Integrations
- Feeds normalized NOI into `re-multifamily-underwriting` and `re-cash-flow-projector`
- Pushes flagged variance summary to ClickUp task for asset manager follow-up
- Stores clean income statement in Supabase `nois` table for portfolio analytics

## QA Checklist
- Total revenue equals rent roll GPR minus vacancy adjustments
- Taxes reset assumption documented with mill rate
- Management fee applied to EGI, not GOI
- Expense ratio within reasonable band (35%–55%). If outside, explanation provided
- Sensitivity table includes both vacancy and expense inflation scenarios
