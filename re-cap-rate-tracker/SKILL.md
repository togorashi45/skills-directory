---
name: re-cap-rate-tracker
description: "Cap rate tracker (#87). Aggregate sale comps, appraisals, and broker surveys to show live cap rate trends by market, asset class, and deal profile."
---

# Skill: Cap Rate Tracker (#87)

## Purpose
Give acquisition and disposition teams a single source of truth for current cap rates. This skill pulls MLS/commercial sale comps, Costar or Crexi data exports, and internal transaction logs, then creates a rolling trendline so offers and exit quotes reflect the latest spreads.

## Required Inputs
- Target geography (MSA, submarket, or zip list)
- Asset classes to include (multifamily garden, mid-rise, mixed-use, retail center, industrial, etc.)
- Time window (default trailing 12 months, adjustable)
- Data feeds: CSV exports or API responses with sale price, NOI, closing date, asset class, square footage, occupancy, condition, cap rate if provided
- Optional benchmark sources: CBRE/Marcus & Millichap quarterly surveys, agency insight decks, appraisal cap rate band

## Workflow
1. **Data ingestion**
   - Load sale comps via CSV or API helper. Required fields: closing date, sale price, NOI or net income proxy, asset class, location
   - Append internal deal tracker entries (include underwriting cap and actual)
   - Pull broker survey data if provided (stores as reference series)

2. **Cleaning & normalization**
   - Remove outliers (cap rates <2% or >20% unless flagged as special)
   - Convert sale price and NOI to consistent units (per unit, per SF) for context
   - Tag each record with standardized market, submarket, vintage, and asset quality (A/B/C)

3. **Computation**
   - Calculate actual cap = NOI ÷ sale price if not supplied
   - Build rolling averages (30 day, 90 day, 180 day) by market + asset class
   - Calculate spread vs. treasury or SOFR if inputs provided
   - Identify trend direction (compression, flat, expansion) using slope of last 90 days

4. **Visualization**
   - Output summary table with latest median cap per market/class along with change vs. last quarter
   - Generate sparkline or ASCII mini chart for each series
   - List top 5 most recent trades with context (price per unit, occupancy, cap)

5. **Narrative & alerts**
   - Provide bullets on notable moves (ex: "Dallas B-class MF compressed 35 bps in 60 days")
   - Flag markets where underwritten exit cap differs from market trend by >50 bps
   - Suggest action items (update underwriting template, notify capital partners, adjust disposition pricing)

## Output Template
```
CAP RATE DASHBOARD - [Month DD, YYYY]
Market / Asset     Latest Cap   Δ 30d   Δ 90d   Trend   Sample Size
DFW B MF           5.65%        -0.10%  -0.35%  ↓       27
Phoenix C MF       6.75%        +0.05%  +0.20%  ↑       19
Austin Retail      6.10%        0.00%   -0.15%  →       11

RECENT TRADES
1. 123 Main, Dallas | 120 units B garden | $145k/unit | NOI $1.1MM | Cap 5.6%
2. ...

ALERTS
- Houston B MF underwriting exit 6.50% vs. market 6.10% (update pipeline model)
- Tampa C MF saw +60 bps in 90 days. Stress-test flips exiting in Q4.
```

## Integrations
- Pushes cap assumptions into `re-multifamily-underwriting`, `re-quick-underwrite`, and `re-cash-flow-projector`
- Stores processed trades in Supabase `cap_rates` table for reuse by other analytics tasks
- Sends compression/expansion alerts to Slack or ClickUp when moves exceed threshold

## QA Checklist
- Each record shows both source cap and computed cap if NOI provided
- Rolling averages include at least 5 trades. Otherwise mark as "data thin"
- Output highlights any manual data overrides (appraisals, surveys)
- Trend arrows match actual slope direction
- Final table sorted by priority markets defined in inputs
