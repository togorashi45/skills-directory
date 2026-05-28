---
name: re-utility-optimizer
description: "Utility Expense Optimizer (#152). Flags utility anomalies — bills on vacant properties (possible leak), consumption spikes (plumbing issue), and above-average usage patterns across the portfolio."
---

# Skill: Utility Expense Optimizer (#152)

## Purpose
Utility bills are one of the most overlooked expense categories in property management. A $400 water bill on a vacant unit usually means a running toilet or slow leak costing thousands over time. This skill analyzes utility bills across the portfolio, spots anomalies, compares against baselines, and generates actionable alerts before a small issue becomes a big repair.

## When to Use
- Monthly utility bills arrive and need review.
- A vacant property's utility costs seem unusually high.
- Preparing for a rent increase and need to document utility expense trends.
- Portfolio audit requires identifying properties with above-average utility spend.
- Investigating a spike in maintenance costs that might be utility-related.

## Required Inputs
- Utility bills (PDF, CSV export, or manual data entry): property, utility type (water, gas, electric), billing period, amount, usage (kWh, gallons, CCF).
- Property status (occupied, vacant, under renovation) for each unit.
- Baseline averages per property per utility type (can be calculated from historical data on first run).
- Portfolio property roster with unit counts and property type (SFR, duplex, multifamily).

## Workflow
1. **Data Ingest**
   - Parse utility bill data from CSV, PDF extract, or manual input.
   - Structure as: property, unit, utility_type, billing_period, amount_billed, usage_units, usage_amount, status.
   - If baseline doesn't exist for a property, use first 3 months of data to establish it.
2. **Anomaly Detection — Vacancy Check**
   - Flag any utility usage >$30/mo or usage >baseline_floor on a vacant or under-renovation unit.
   - These are the most likely leaks or meter errors.
   - Severity: High — creates work order via `re-maintenance-triage` or direct ClickUp task.
3. **Anomaly Detection — Spike Check**
   - For occupied units, flag if current period usage exceeds trailing 3-month average by >30%.
   - For occupied units, flag if dollar amount exceeds trailing average by >25% (covers rate changes vs. actual usage spikes).
   - Severity: Medium — may indicate running toilet, HVAC issue, or tenant behavior.
4. **Portfolio Benchmarking**
   - Compare each property's utility cost per unit against portfolio average.
   - Properties in the top 20% of cost/unit get flagged for deeper review.
   - Water cost >$50/unit/mo = flag. Electric >$80/unit/mo (if landlord-paid) = flag. Gas >$60/unit/mo = flag.
5. **Root Cause Hypothesis**
   - For each flagged property, suggest likely cause:
     - Water spike on vacant = leak or running fixture
     - Gas spike in winter = HVAC inefficiency or air sealing issue
     - Electric spike all year = aging appliances, AC refrigerant leak, or EV charging behavior
   - Pair with maintenance history (from Supabase) to see if known issue exists.
6. **Action Plan**
   - Generate a ranked list of actions: inspect vacant unit (critical), schedule HVAC check, install leak detectors, contact tenant about usage, review rate plan.
   - Create ClickUp tasks for each action above a severity threshold.
7. **Reporting**
   - Monthly utility summary report: portfolio-wide spend by utility type, anomaly count, estimated savings if issues resolved, YoY comparison.
   - Property manager can use this report to justify maintenance investments or rent adjustments.

## Anomaly Flag Types
- **VAC-UTL**: Utility usage on vacant/unoccupied unit — high priority
- **SPK-H2O**: Water usage spike >30% over baseline — medium priority
- **SPK-GAS**: Gas usage spike >30% over baseline — medium priority
- **SPK-ELC**: Electric usage spike >30% over baseline — medium priority
- **ABOVE-AVG**: Property consistently in top 20% of portfolio cost/unit — review flag
- **RATE-CHK**: Dollar spike without usage spike — possible rate increase, no maintenance action needed

## Outputs
- Flagged anomaly list with property, utility type, flag code, dollar amount, and recommended action.
- ClickUp tasks for physical inspections or vendor dispatches.
- Monthly portfolio utility summary report (docx, uploaded to Drive).
- Baseline update (updates Supabase `utility_baselines` table after each run).

## Integrations & Dependencies
- Reads utility data from Supabase `utility_bills` table or CSV import.
- Reads property status from AppFolio (when connected) or manual roster.
- Creates ClickUp tasks via ClickUp API.
- Triggers `re-maintenance-triage` for vacancy leak alerts.
- Escalates critical vacancy anomalies to Jake via Telegram (chat ID: 7410871077).
- Uploads monthly report to Drive folder `1EPakHgKl7eOlInEZN0kLeD2Y-WI5lQSb`.

## Example Prompts
- "Here are the March utility bills for all 12 Amarillo units. Analyze and flag anything unusual."
- "Unit 4 at Cedar Ridge has been vacant for 3 weeks but the water bill is $120. What's going on?"
- "Which properties are my highest utility spend per unit this quarter?"
- "Generate the monthly utility anomaly report for March 2026."

## QA Checklist
- Vacant unit flags created regardless of dollar amount (even $30+ is a flag).
- Spike percentage calculated against trailing 3-month average, not prior month only.
- Rate increases distinguished from usage spikes in output.
- ClickUp tasks created for every High and Medium severity flag.
- Baseline table updated after each analysis run.
- Monthly report includes portfolio totals, not just property-level data.
