---
name: kpi-benchmark-reporter
description: Benchmark portfolio KPIs against industry standards each month. Use when someone asks "how do our operations compare" or needs a KPI briefing that highlights where occupancy, renewal rate, maintenance cost per unit, delinquency, or response times beat or lag targets, along with recommended fixes.
---

# kpi-benchmark-reporter

Create a monthly KPI variance brief that compares internal property-management metrics against trusted benchmarks and spells out what to fix next.

## Required Inputs
1. **Internal KPI extract** – one row per property or per portfolio with:
   - Month (ISO date), Units, Occupancy %, Gross Potential Rent, Collected Rent
   - Maintenance tickets opened/closed, total maintenance spend
   - Renewal offers sent/accepted, move-outs
   - Delinquent balance, days-to-complete tickets
2. **Benchmark table** – at least the KPIs below split by asset class/market. Load from Supabase table (`public.kpi_benchmarks`) or a local CSV with columns `metric`, `segment`, `value`.
3. **Context notes** – any operational changes (new vendor, rent increase) worth citing in the narrative.

## Core KPIs to Calculate
| Metric | Formula | Notes |
| --- | --- | --- |
| Physical Occupancy % | Occupied Units ÷ Total Units | Track by asset class. |
| Economic Occupancy % | Collected Rent ÷ Gross Potential Rent | Flag < 93%. |
| Renewal Rate % | Renewals Accepted ÷ Renewals Offered | Segment by A/B/C tenants. |
| Turnover % | Move-outs ÷ Units | Highlight causes. |
| Maintenance Cost / Unit | Maintenance Spend ÷ Units | Separate CAPEX vs OPEX if possible. |
| Avg Ticket Resolution (hrs) | Σ resolution hours ÷ Tickets Closed | Goal < 48 hrs. |
| Delinquency % | Delinquent $ ÷ Scheduled Rent | Call out > 5%. |

Add any client-specific KPIs (lead-to-appointment conversion, marketing CPL) as needed.

## Workflow
1. **Pull internal data**
   ```sql
   -- Example Supabase query
   select month, asset_class, units, occupied_units,
          collected_rent, potential_rent,
          renewals_sent, renewals_accepted,
          move_outs,
          maintenance_spend, tickets_closed_hours,
          delinquent_amount
   from pm_monthly_kpis
   where month between date_trunc('month', current_date) - interval '3 months'
     and date_trunc('month', current_date) - interval '1 day';
   ```
2. **Normalize metrics** – convert everything to percentages or per-unit numbers so you can compare apples-to-apples with the benchmark segment (e.g., Class B SFR in Texas).
3. **Join benchmarks** – match on `metric` + `asset_class` (or closest segment). Compute variance = Actual − Benchmark.
4. **Flag hot items** – mark anything outside tolerance (±2% for occupancy/renewals, ±$25 per unit for maintenance, ±3 days for ticket resolution, ±1% for delinquency).
5. **Draft insights**
   - Explain *why* a metric is off (staffing, vendor delay, rent push, seasonal vacancy).
   - Tie to dollars: "2% delinquency swing = $4,200 at 175 units."
6. **Recommend actions** – each red metric gets a specific play (raise renewal offer guidelines, audit vendor SLAs, add resident payment reminders).
7. **Package output** (see template below) and store a copy:
   ```bash
   mkdir -p reports/kpi-benchmarks
   cp report.md reports/kpi-benchmarks/$(date +%Y-%m)-kpi-benchmark.md
   ```

## Report Template
```
🏷️ Portfolio: [Name]
📅 Period: [Month YYYY]

1. SNAPSHOT
   • Physical Occupancy: 94.2% (▼1.8% vs Class B benchmark 96%)
   • Maintenance $/Unit: $162 (▲$47 vs target $115)
   • Renewal Rate: 58% (▼7% vs target 65%)

2. VARIANCE TABLE
| Metric | Actual | Benchmark | Variance | Impact |
|--------|--------|-----------|----------|--------|
| Physical Occ. | 94.2% | 96.0% | -1.8% | Lost rent ≈ $6.1K |
| Maint. $/Unit | $162 | $115 | +$47 | $8.0K overspend |
| ... |

3. WHAT'S DRIVING IT
   1. **North Park**: 6 down units awaiting make-ready → drags occupancy 0.7%.
   2. **Vendor switch**: Emergency plumber rate +$35/hr, spiking OPEX.

4. RECOMMENDED ACTIONS
   • Accelerate turn backlog (temp crew, target 5 units/week) – recovers $4K monthly.
   • Negotiate new maintenance SLA or move plumbing tickets to Vendor B.
   • Launch renewal incentive (carpet cleaning credit) to lift renewal rate to 65%.

5. WATCHLIST
   • Delinquency at 4.8% but trending up 0.3% – add text reminders on 1st + 3rd.
```

## Quality Checklist
- Benchmarks match the same asset class/market as the portfolio segment.
- Variances quantified in both % and dollars.
- Each issue includes root cause + owner + deadline.
- Report saved to `reports/kpi-benchmarks/` and link pasted back to task/Notion page.
- If data is incomplete, state assumptions (e.g., "maintenance hours missing for 3 duplexes") before publishing.

## Example Prompts
- "Use the February pm_monthly_kpis table and compare to Class B Texas benchmarks. Draft the KPI Benchmark report." 
- "Occupancy is fine but maintenance spend is high – highlight only the KPIs over benchmark and propose fixes."
- "Create the KPI benchmark section for the investor update using last quarter's aggregate metrics."
