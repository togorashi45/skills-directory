---
name: rent-roll-analyzer
description: Turn any rent roll into actionable insights—loss-to-lease, renewal cliffs, vacancy pockets, and unit-by-unit value-add priorities. Use when you need instant visibility into income upside or risk inside a multifamily deal.
---

# Rent Roll Analyzer (Skill #88)

Feed this skill a raw rent roll (CSV/XLSX/PDF-extracted) and get a clean dashboard that flags under-market units, stagger issues, delinquency risk, and make-ready pipeline needs.

## Inputs Required
- Rent roll with at least: unit ID, type, square footage, current rent, market rent (if provided), lease start & expiration dates, tenant name/ID, status (occupied/vacant/notice), concessions, deposit balance.
- Optional: renewal offer data, delinquency balances, utility recovery info.

## Outputs
1. **Loss-to-Lease Summary** — total $ and % vs. achievable rent, by floorplan and building.
2. **Expiration Ladder** — monthly lease rollovers vs. desired target (e.g., ≤10% per month).
3. **Vacancy & Down Units Map** — physical vs. economic vacancy, days vacant, make-ready costs.
4. **Rent Premium Opportunities** — ranked list of units ≥$X under market with lease expiring in next Y months.
5. **Delinquency & Collections Snapshot** — past-due balances, deposits, legal status.
6. **Exported CSV** ready for underwriting or property management follow-up.

## Workflow
1. **Parse & Clean**
   - Standardize column names.
   - Convert rent & deposit columns to numeric.
   - Normalize lease dates (UTC) and compute `months_to_expiration`.

2. **Loss-to-Lease Calculation**
   - If market rent provided, `loss_to_lease = market_rent − current_rent` (minimum 0).
   - If not provided, pull benchmarks from cap-rate tracker / comps (optional) or leave blank and flag for follow-up.
   - Aggregate by unit type, building, and overall.

3. **Expiration Ladder**
   - Create a histogram (month buckets) for the next 18–24 months.
   - Flag months exceeding policy (e.g., >12% of units expiring).
   - Suggest mitigation: offer early renewals, staggering plan, etc.

4. **Vacancy & Make-Ready**
   - Identify units with `status in ['Vacant', 'Notice', 'Down']`.
   - Compute days vacant = today − move-out date.
   - Highlight units idle >30 days, assign reason (awaiting turn, model unit, legal hold).

5. **Delinquency & Risk**
   - Sum past-due balances by tenant and by total.
   - Flag tenants >30 days delinquent or on payment plans.
   - Cross-check deposits vs. delinquency to show net exposure.

6. **Value-Add Targets**
   - Rank occupied units with: loss_to_lease ≥ $75 AND months_to_expiration ≤ 6.
   - Attach estimated renovation scope (light/heavy) if provided.
   - Output top targets with projected annualized NOI gain once rents are marked to market.

7. **Reporting**
   - Generate summary tables + bullet insights ("26% of B1 floorplan expires in September; offer early renewals now").
   - Save cleaned rent roll to `/data/rent-rolls/processed/` for MF underwriting.

## Formulas
- **Loss to Lease %** = Loss-to-Lease / Market Rent
- **Economic Occupancy** = (Gross Potential Rent − Vacancy − Concessions − Bad Debt) / GPR
- **Renewal Cliff Risk Score** = Expiring Units in Month / Total Units (flag >10%)
- **Make-Ready Aging** = Days Since Move-Out (flag >21 days for classic turns)

## Tips
- If market rent missing, plug in comps using `floorplan + SF` match; keep a "confidence" column.
- When rent roll lists "month-to-month," assume expiration within 30 days for laddering.
- Distinguish between model units vs. true down units so vacancy stats stay accurate.
- If concessions separate, annualize them and subtract from current rent when presenting NOI impact.
