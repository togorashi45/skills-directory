---
name: comp-pull
description: Pull comparable sales for a subject property using Redfin, Zillow, and public records. Use when you need recent sold comps to support ARV estimates, offer pricing, or market analysis.
---

# Comp Pull (Skill: comp-pull)

Pull recent sold comparable properties near a subject address. Returns a clean comp table with address, sale price, sqft, price/sqft, sale date, beds/baths, and distance. Calculates median and average price/sqft for quick ARV anchoring.

## Use Cases
- Anchor an ARV estimate before making an offer
- Validate a seller's price expectation
- Support an appraisal challenge or dispute
- Build a comp table for an investor presentation or LOI

## Inputs Required

| Input | Required | Example |
|---|---|---|
| Subject address | Yes | "1234 Maple St, Phoenix AZ 85001" |
| Search radius | Yes | 0.5 miles (default), 1 mile, or 0.25 miles |
| Timeframe | Yes | Last 6 months (default), 3 months, 12 months |
| Property type | No | SFR (default), condo, townhouse, multi-family |
| Beds/baths filter | No | 3bd/2ba ± 1 bed (default match to subject) |

## Process

### Step 1 — Identify Subject Property Details
Before pulling comps, confirm what you're matching against.
- Beds, baths, sqft, lot size, year built, property type
- If unknown, search: `web_search: "1234 Maple St Phoenix AZ 85001 property details"`
- Also try `web_fetch: https://www.zillow.com/homes/1234-Maple-St-Phoenix-AZ-85001_rb/`

### Step 2 — Search Redfin for Recent Sales
Run targeted searches for sold comps within the search radius and timeframe.

Search query format:
```
web_search: site:redfin.com sold "Phoenix AZ" "85001" 3 bed 2 bath sold:2024
```

Fetch Redfin search results:
```
web_fetch: https://www.redfin.com/city/14513/AZ/Phoenix/filter/property-type=house,min-beds=2,max-beds=4,status=sold,include=sold-3mo
```

Extract from each result:
- Full address
- Sale price
- Sale date
- Beds / baths
- Square footage
- Price per sqft

### Step 3 — Search Zillow for Additional Comps
Cross-reference Redfin with Zillow for additional data points.

```
web_search: site:zillow.com sold "1234 Maple" Phoenix AZ recently sold
web_fetch: https://www.zillow.com/phoenix-az/sold/
```

Look for: zestimate, last sold price, date sold, sqft, beds/baths.

### Step 4 — Check Public Records (Optional / Backup)
If Redfin/Zillow are blocked or thin on data:
```
web_search: "Phoenix AZ" "85001" "sold" property records 2024 site:maricopa.gov
web_search: Maricopa County assessor sold property records 2024 "Maple St"
```

County assessor sites often have deed transfer data. Fetch and parse sale prices.

### Step 5 — Calculate Distance
For each comp, estimate distance from subject property:
- Same street = ~0.0-0.1 miles
- Same ZIP, different street = estimate based on address numbering
- Use `web_search: distance from "1234 Maple St Phoenix AZ" to "5678 Oak Ave Phoenix AZ"` if needed

### Step 6 — Build Comp Table and Calculate Stats
Assemble all comps into a clean table. Then calculate:
- **Price/sqft** for each comp = Sale Price / Sqft
- **Median price/sqft** = middle value when sorted
- **Average price/sqft** = sum / count
- **Range** = lowest to highest price/sqft

Exclude outliers (price/sqft more than 2x or 0.5x the median).

## Output Format

### Comp Table
| # | Address | Sale Price | Sqft | $/Sqft | Sale Date | Beds/Baths | Distance |
|---|---|---|---|---|---|---|---|
| 1 | 1240 Maple St, Phoenix AZ | $285,000 | 1,450 | $196.55 | 11/14/2024 | 3/2 | 0.1 mi |
| 2 | 892 Oak Ave, Phoenix AZ | $271,000 | 1,380 | $196.38 | 10/22/2024 | 3/2 | 0.3 mi |
| 3 | 1501 Elm Dr, Phoenix AZ | $295,000 | 1,520 | $194.08 | 09/30/2024 | 4/2 | 0.4 mi |

### Summary Stats
- **Comp Count:** 3 sales (last 6 months, 0.5-mile radius)
- **Median $/Sqft:** $196.38
- **Average $/Sqft:** $195.67
- **Price Range:** $271,000 – $295,000
- **$/Sqft Range:** $194.08 – $196.55
- **Suggested ARV Input:** $195–$197/sqft (pass to arv-calculator skill)

## Error Handling

**Too few comps (< 3):**
- Expand radius to 1 mile
- Expand timeframe to 12 months
- Loosen bed/bath filter by ±1
- Flag: "Thin comp data — wider search applied, use ARV with caution"

**Redfin/Zillow blocking scrape:**
- Try `web_fetch` with slightly different URL paths
- Use `web_search` with `site:redfin.com` or `site:zillow.com` to pull snippet data
- Fall back to public county assessor records

**Mixed property types in results:**
- Filter out condos when subject is SFR (and vice versa)
- Flag if only condo/townhouse comps available for an SFR subject

**Stale data:**
- If all comps are >9 months old, flag with: "Market data may be stale — verify current conditions before submitting offer"

## Example Full Output

**Subject Property:** 1234 Maple St, Phoenix AZ 85001 (3bd/2ba, 1,400 sqft, SFR)
**Search:** 0.5-mile radius, last 6 months

| # | Address | Sale Price | Sqft | $/Sqft | Sale Date | Beds/Baths | Distance |
|---|---|---|---|---|---|---|---|
| 1 | 1240 Maple St | $285,000 | 1,450 | $196.55 | 11/14/2024 | 3/2 | 0.1 mi |
| 2 | 892 Oak Ave | $271,000 | 1,380 | $196.38 | 10/22/2024 | 3/2 | 0.3 mi |
| 3 | 1501 Elm Dr | $295,000 | 1,520 | $194.08 | 09/30/2024 | 4/2 | 0.4 mi |
| 4 | 678 Birch Ln | $280,000 | 1,410 | $198.58 | 09/15/2024 | 3/2 | 0.5 mi |

**Median $/Sqft:** $196.47
**Average $/Sqft:** $196.40
**Suggested ARV Range:** $274,955 – $277,960 (based on subject 1,400 sqft)

**Next step:** Pass comp table to `arv-calculator` skill for adjusted ARV with condition/size corrections.

## Notes
- Always verify sale price vs. list price — Zillow sometimes shows list price in sold section
- Watch for distressed sales (foreclosure, estate) — flag and exclude from primary analysis
- Date the comp pull in your output. Comps go stale fast in fast-moving markets.
