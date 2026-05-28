---
name: cap-rate-tracker
description: Maintain live cap-rate intelligence by metro/submarket/class. Use when you need to benchmark a deal’s entry/exit cap or publish a cap-rate heat map for investors.
---

# Cap Rate Tracker (Skill #87)

Centralize trailing sale comps, broker opinions, and internal dispositions so every underwriting model references the same cap-rate bands. The tracker outputs quarterly heat maps, alerts when spreads blow out, and keeps LP decks consistent.

## Use Cases
- Validate the entry cap in an LOI before taking price risk
- Set exit cap assumptions (base +/− 50 bps) with real data
- Communicate market movements to LPs, lenders, or advisory clients
- Compare agency vs. private buyer pricing when selecting disposition strategies

## Inputs Required
1. **Closed Sale Data** — price, NOI, date, unit count, asset class, submarket (CoStar, Crexi, broker OMs, public deeds)
2. **Active Broker Opinions** — guidance from current listings or call notes
3. **Internal Dispositions / Appraisals** — actual cap rates achieved or appraised
4. **Market Metadata** — property class (A/B/C), build year range, vintage, renovation level

## Outputs
- Rolling 12-month cap-rate average & median by metro → submarket → asset class
- Trendline visual (last 8 quarters) for each tracked geography
- Cap-rate spread vs. 10Y UST and vs. debt constant (lender constraints)
- Alert list ("Phoenix B-Class garden cap jumped 35 bps QoQ")
- Exportable CSV / JSON for underwriting templates

## Workflow
1. **Capture & Normalize Transactions**
   - Every time a comp is logged, calculate: Cap Rate = Stabilized NOI / Purchase Price.
   - Store additional signals: value-add vs. stabilized, renovation scope, seller motivation.
   - Reject comps older than 24 months unless validating legacy holdings.

2. **Bucket by Geography & Class**
   - Primary level: MSA.
   - Secondary: Submarket or ZIP cluster.
   - Asset flags: Garden / Mid-Rise / High-Rise, Class A/B/C, Core vs. Value-Add.
   - Maintain minimum sample sizes (≥5 comps) before publishing a data point.

3. **Blend Data Sources**
   - Closed sales = hard data (weight 60%).
   - Active broker guidance = "forward-looking" (weight 25%).
   - Internal deals/appraisals = proprietary edge (weight 15%).
   - Use weighted average to smooth noisy broker quotes.

4. **Generate Metrics**
   - **Average, Median, Std Dev** per bucket.
   - **Quarter-over-Quarter Change** and **Year-over-Year Change**.
   - **Cap Rate vs. Debt Constant**: highlight negative leverage scenarios.
   - **Spread to 10Y Treasury** = Cap Rate − 10Y UST yield (target ≥250 bps for comfort).

5. **Publish Dashboards & Feeds**
   - Create a simple table or heat map (green = compressing, red = expanding).
   - Export JSON or CSV so underwriting models can look up `cap_rate[msa][class]`.
   - Summarize notable shifts for investor updates ("Dallas B-class expanded 20 bps due to new supply").

6. **Set Alerts**
   - Trigger when QoQ change >25 bps or sample size drops below minimum.
   - Notify underwriting to refresh exit caps before final IC memos.

## Quality Controls
- Remove outliers (student housing, single-tenant deals) unless flagged accordingly.
- Verify NOI basis (stabilized vs. in-place). Always convert to stabilized for apples-to-apples.
- Document data source + link for every comp (screenshot, OM page, deed record).

## Suggested Table Schema
| Field | Example |
| --- | --- |
| msa | "Phoenix-Mesa-Scottsdale" |
| submarket | "Chandler" |
| asset_class | "B garden" |
| deal_type | "Value-Add" |
| sale_date | 2026-02-14 |
| price | 24,500,000 |
| noi | 1,835,000 |
| cap_rate | 7.49 |
| data_source | "CoStar Sale #123456" |
| weight | 0.60 |
| notes | "80s vintage, light reno" |

## Implementation Notes
- Store raw data in `/data/cap-rates/raw/` and publish processed views to `/data/cap-rates/processed/` for other skills.
- Provide helper functions to filter comps by vintage, renovation scope, or occupancy.
- Keep a README describing weighting rules so future analysts follow the same approach.
