---
name: permit-activity-monitor
description: Monitor building permit activity as a leading indicator of neighborhood change, new supply, and investor activity. Tracks new construction, renovation, and demolition permits by city/county. Use when an investor wants to spot emerging neighborhoods, track development pipeline, or understand new supply pressure. Triggers on: permit activity, building permits, new construction permits, permit monitor, what's being built, development activity, permit trends.
---

# Permit Activity Monitor

Tracks building permit filings as a leading indicator — where permits cluster today is where value shifts in 6-18 months. Identifies hot zones, major projects, and new supply pressure before it hits the market.

## Inputs

| Field | Required | Description |
|-------|----------|-------------|
| city_county | Yes | City name and/or county (e.g., "Denver, CO" or "Jefferson County, CO") |
| permit_types | No | new_construction, renovation, demolition, all (default: all) |
| zip_filter | No | Narrow to specific ZIP(s) |
| lookback_days | No | Days of history to pull (default: 90) |

## Permit Type Definitions

| Type | Signal | Investor Meaning |
|------|--------|-----------------|
| New Construction | Supply pipeline | More competition for rentals; rising land values |
| Renovation/Rehab | Investor activity | Neighborhood improving; flippers active |
| Demolition | Transition signal | Old stock clearing; redevelopment incoming |
| Commercial | Economic development | Job creation incoming; neighborhood demand rising |
| ADU/Garage | Density increasing | Rental supply growing; investor-friendly area |

## Process

### Step 1 — Find the City/County Permit Portal

Search for the official permit portal:
```
web_search: "[city name]" building permits portal online search site:[city].gov OR site:[county].gov
web_search: "[city name] county" "building permit" "search permits" online database
```

Common portal platforms to check:
- **Accela Citizen Access**: most common — search `"[city]" site:aca3.accela.com`
- **OpenGov**: `site:permits.opengov.com [city]`
- **Tyler Technologies**: `"[city]" energovweb permit search`
- **Civic Plus**: various city sites
- **SOCRATA Open Data**: `site:data.[city].gov permits`

Direct portal URL patterns to try:
```
https://permits.[city].gov
https://aca3.accela.com/[city]/
https://[city].permitportal.com
https://[county].legistar.com
```

### Step 2 — Pull Permit Data

**If portal allows export:**
- Filter by date range (last 90 days default)
- Filter by permit type if specified
- Export CSV or copy results

**If scraping via web_fetch:**
```
web_fetch: [portal URL with date filter]
```

Extract for each permit:
- Permit number
- Address
- ZIP code
- Permit type/subtype
- Valuation ($)
- Issue date
- Status (applied/issued/finaled)
- Applicant/contractor name

**Fallback — Census Bureau Permit Data (national coverage):**
```
web_fetch: https://www.census.gov/construction/bps/munidata.html
web_search: "[city state]" building permits [current year] total issued
```

**Secondary source — local news and planning commission:**
```
web_search: "[city]" "building permit" OR "development project" site:[city]dailynews.com OR site:bizjournals.com
web_search: "[city] planning commission" approved projects [current quarter]
```

### Step 3 — Aggregate and Analyze

**Volume Analysis:**
- Total permits by type (last 90 days vs. prior 90 days)
- % change = (current - prior) / prior × 100
- Monthly trend: are permits accelerating or decelerating?

**Geographic Clustering:**
- Group permits by ZIP code
- Identify top 3 ZIPs by permit volume
- Flag any ZIP with >20% of total city permits (hot zone)
- Map permit density: ZIP with most permits per square mile = hyper-active zone

**Valuation Analysis:**
- Sum total permit value by ZIP
- Identify high-value projects (individual permits >$500K)
- Flag mega-projects (>$5M) — these reshape neighborhoods

**Contractor/Applicant Intelligence:**
- Who are the most active permit pullers?
- Are these institutional builders (national chains = major development)
  or local flippers (LLC names = active rehab market)?

### Step 4 — New Construction Impact Assessment

For new construction permits specifically:
```
web_search: "[project address or developer name]" [city] development apartments OR condos OR homes
```

Assess impact:
- Single-family permits: adds to competing inventory for flippers
- Multi-family permits: rental supply pressure in 12-24 months
- Mixed-use/commercial: economic anchor, positive for surrounding values
- Workforce housing / affordable: indicates city incentivizing density

### Step 5 — Trend Direction

Compare current 90-day window to prior 90-day window:
- **Accelerating** (>10% increase): development boom, area heating up
- **Stable** (±10%): consistent activity level
- **Decelerating** (>10% decrease): cooling development, potential oversupply or regulatory headwinds

## Data Sources

| Source | URL | Coverage |
|--------|-----|---------|
| Census Building Permits Survey | https://www.census.gov/construction/bps/ | National, metro-level |
| Accela Citizen Access | https://aca3.accela.com/ | Many US cities |
| HUD Comprehensive Housing Market | https://www.huduser.gov/portal/ushmc/qtrlyHsgMktData.html | Metro-level |
| City Open Data Portals | https://data.[city].gov | City-specific |
| CoStar / LoopNet | https://www.loopnet.com | Commercial projects (public listings) |
| Dodge Data Analytics | https://www.construction.com | Construction starts (paid) |

## Output Format

```
🏗️ PERMIT ACTIVITY MONITOR
[City/County] | Last [X] Days | Generated [Date]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 PERMIT VOLUME SUMMARY

Type                  Current Period   Prior Period    Δ
─────────────────────────────────────────────────────────
New Construction      [X]              [X]            [+/-X%]
Renovation/Rehab      [X]              [X]            [+/-X%]
Demolition            [X]              [X]            [+/-X%]
ADU / Accessory       [X]              [X]            [+/-X%]
Commercial            [X]              [X]            [+/-X%]
─────────────────────────────────────────────────────────
TOTAL                 [X]              [X]            [+/-X%]

Trend: [↑ Accelerating / → Stable / ↓ Decelerating]
Total Permit Value This Period: $[X]

🔥 HOT ZONES (Top ZIP Codes by Activity)

Rank  ZIP    Permits   Dominant Type        Top Applicant
───────────────────────────────────────────────────────────
1     [ZIP]  [X]       [Type]               [Name/LLC]
2     [ZIP]  [X]       [Type]               [Name/LLC]
3     [ZIP]  [X]       [Type]               [Name/LLC]

🏢 MAJOR PROJECTS FLAGGED (Permits >$500K)

[Address] | $[X]M | [Type] | [Applicant]
  → [1-2 sentence description of project scope/impact]

[Address] | $[X]M | [Type] | [Applicant]
  → [1-2 sentence description]

👷 MOST ACTIVE PERMIT PULLERS

1. [Name/LLC] — [X] permits | $[X] total value
2. [Name/LLC] — [X] permits | $[X] total value
3. [Name/LLC] — [X] permits | $[X] total value

📈 TREND ANALYSIS

New Construction: [Specific trend note — e.g., "SFR permits up 34% in 80205, 
  driven by national builder D.R. Horton pulling 12 permits on Oak St corridor"]

Renovation: [Trend note — e.g., "Rehab permits concentrated in 80204, 
  suggesting flippers targeting the west side pocket"]

Demolition: [Trend note if applicable]

⚡ NEW CONSTRUCTION IMPACT ANALYSIS
[2-3 sentences: What does the pipeline mean for this investor? 
When will new supply hit? Which price tiers are threatened? 
Where is there a window before supply arrives?]

💡 INVESTMENT SIGNALS
• [Actionable signal 1 — e.g., "80205 rehab cluster = flipper competition increasing"]
• [Actionable signal 2 — e.g., "No new SFR permits in 80203 = constrained supply, hold values"]
• [Actionable signal 3 — e.g., "Mixed-use project at Colfax/York = 18-month value catalyst"]
```

## Investment Interpretation Guide

| Permit Signal | What It Means | Investor Action |
|---------------|---------------|-----------------|
| New SFR permits spiking | Builder competition coming | Buy now before supply hits; tighten ARV assumptions |
| Renovation permits concentrated | Flippers active in pocket | Competition for deals; but confirms buyer demand |
| Demolition + new construction same block | Redevelopment cycle | Buy adjacent before rezoning premium |
| Commercial permits near residential | Economic anchor arriving | Get in front of job-driven demand |
| ADU permits high | Investor-friendly zoning | Good BRRRR/hack market |
| Zero permit activity | Stagnant or declining area | Proceed with caution; check why |

## Notes

- Permit data is usually 2-4 weeks behind real-time — permits are filed before work begins
- "Finaled" permits mean work is done — issued permits mean work is coming
- High-value commercial permits near residential ZIP = 12-18 month value lift signal
- If city portal is down or requires login, use Census BPS data as fallback
- For major metros, Dodge Data or CoStar construction starts are more complete (paid)
- Always check zoning changes alongside permits — rezoning precedes permits for major projects
