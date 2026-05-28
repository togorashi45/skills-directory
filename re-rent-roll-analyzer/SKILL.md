---
name: re-rent-roll-analyzer
description: "Rent roll analyzer (#88). Turn messy rent rolls into actionable insights on rent gaps, renewal risk, vacancy exposure, and concession drag."
---

# Skill: Rent Roll Analyzer (#88)

## Purpose
Quickly understand where revenue is leaking inside a rent roll. The skill parses any rent roll format, standardizes the data, compares each unit to market rent, highlights expiring leases, and shows vacancy exposure so underwriting and asset management can prioritize actions.

## Required Inputs
- Rent roll export (Excel, CSV, Yardi, AppFolio, Entrata, or pasted table) with unit, bed/bath, square footage, lease start/end, current rent, concessions, tenant status
- Market rent benchmarks (per unit plan or per sqft). Provide by unit type or supply a comp list and let the skill compute
- Optional: renewal guidelines (how many days notice, desired retention rate), delinquency list, unit renovation status

## Workflow
1. **Normalization**
   - Map column headers to standard fields (unit, plan, sqft, current rent, charges, lease dates, status)
   - Clean text (split roommates, remove $ signs, convert dates)
   - Tag unit type (studio, 1x1, 2x2, etc.)

2. **Market gap analysis**
   - Match each occupied unit to market rent for its plan or sqft
   - Calculate dollar and percent delta vs. market
   - Bucket units by gap size (>$250, $100-$249, <$100)

3. **Expiration & vacancy**
   - Build 12-month expiration schedule showing counts per month and rent at risk
   - Identify months with >10% of units expiring and flag for renewal campaigns
   - List current vacant units with days vacant, last rent, make-ready status

4. **Concessions & delinquency**
   - Summarize recurring concessions or credits by unit and total monthly impact
   - If delinquency file provided, join to show tenants owing >30 days

5. **Unit-level insights**
   - Highlight long-term residents below market, military or corporate leases, short-term rentals if flagged
   - Surface mismatch between renovated status and rent premiums

6. **Reporting & recommendations**
   - Output summary tables plus prioritized action list (raise rent, renewal push, offer buyout, schedule turn)
   - Export cleaned dataset for modeling or CRM follow-up

## Output Template
```
RENT ROLL INSIGHTS - [PROPERTY]
Units analyzed: __ | Occupancy: __% | Avg rent: $___

RENT GAP SUMMARY
- Units >$250 below market: __ (avg gap $___)
- Units $100-$249 below market: __
- Total monthly upside: $___

LEASE EXPIRATIONS
Month      Units   Rent at Risk   Notes
May 2026   18      $28,400        Heavy 1BR concentration, start renewals 90d out
Jun 2026   7       $11,200        Manageable

VACANCY SNAPSHOT
Unit 204 | 2x2 | Vacant 37 days | Last rent $1,850 | Turn 60% done
...

RECOMMENDATIONS
1. Launch renewal offers for July expiring 2x2s. Target +$175.
2. Convert 6 classic 1x1 units after current tenants roll. Budget $8k per unit, rent premium $225.
3. Remove recurring $50 parking concessions on Units 118/120.
```

## Integrations
- Feeds under-market unit list to `re-multifamily-underwriting` and `re-value-add-identifier`
- Sends renewal alerts to CRM or ClickUp
- Stores normalized rent roll in Supabase `rent_rolls` table for future analysis

## QA Checklist
- Unit count matches original rent roll (+/- 1 tolerance). Explain if not
- Lease expiration calendar totals equal occupied units
- Market rent source documented (manual input, comps, or API)
- All dollar amounts in USD and rounded to nearest dollar
- Recommendations tie back to data shown in summary tables
