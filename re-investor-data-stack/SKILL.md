# Skill: Investor Data Stack Builder (#9)

## Description
Guides real estate investors through building, layering, and managing a high-quality lead list data stack. Covers the best data sources for motivated sellers, how to pull and combine lists from PropStream, ATTOM, ListSource, county records, and free sources, plus deduplication and list stacking logic to identify the highest-probability leads.

## Trigger Phrases
- "build my data stack"
- "investor lead lists"
- "where do I get motivated seller lists"
- "stack my lists"
- "deduplicate my leads"
- "best data sources for real estate investors"
- "propstream list pull"

## Inputs
- **Target market** — City, county, or zip code(s)
- **Strategy** — Wholesale, fix-and-flip, buy-and-hold, creative finance
- **Budget** — Monthly data budget (determines which sources to use)
- **Existing lists** — CSV files to deduplicate/stack
- **Deal type preference** — SFR, multifamily, land, commercial

## Outputs
1. **Data Stack Blueprint** — Recommended sources + pull criteria for your market
2. **Stacked List** — Combined, deduplicated list with "stack score" (how many lists a property appears on)
3. **Source Comparison** — Cost/quality breakdown of data sources
4. **Pull Instructions** — Step-by-step for each data source

---

## The Core Concept: List Stacking

A property that appears on **multiple motivated seller lists** is exponentially more likely to sell at a discount. This is the foundation of a data stack.

**The More Lists = The More Motivated:**
- On 1 list: 2–3% response rate
- On 2 lists: 5–8% response rate
- On 3+ lists: 12–20%+ response rate

---

## Recommended Data Sources by Budget

### Tier 1: Free / Low Cost (Under $100/month)
| Source | List Type | Pull Method |
|--------|-----------|-------------|
| County Assessor | All properties, owner info | County website |
| County Recorder | Liens, lis pendens, NODs | County website |
| County Treasurer | Tax delinquent (see Skill #8) | County website |
| Zillow/Redfin | Days on market, price drops | Manual / scraping |
| MLS (if licensed) | Expired listings, withdrawn | MLS portal |

### Tier 2: Mid-Budget ($100–$300/month)
| Source | List Type | Monthly Cost |
|--------|-----------|--------------|
| **PropStream** | Comprehensive (owner, liens, equity, distress) | ~$99/mo |
| **BatchLeads** | Skip trace + list building | ~$49–$149/mo |
| **DealMachine** | D4D + list building + skip trace | ~$49–$99/mo |
| **REIPro** | Motivated seller lists + comps | ~$97/mo |

### Tier 3: Pro ($300+/month)
| Source | List Type | Monthly Cost |
|--------|-----------|--------------|
| **ATTOM** | Institutional-grade property data | $200–$500/mo |
| **ListSource** (CoreLogic) | Deep filter capability, bulk data | Custom pricing |
| **PropStream Teams** | Multi-user + advanced filters | $149+/mo |
| **DataTree** | Title + ownership deep research | Custom pricing |

---

## Core List Types and Pull Criteria

### #1 — High Equity Owners (Best for Wholesale & Creative Finance)
```
Filter Criteria:
- Equity: 50%+ (or "free and clear")
- Owner type: Individual (not LLC/bank)
- Property type: SFR, 1–4 unit
- Owner-occupied OR absentee
- AVM range: $50K–$500K (adjust to market)
```

### #2 — Absentee Owners (High Motivation)
```
Filter Criteria:
- Owner address ≠ Property address
- Owner state ≠ Property state (out-of-state absentee = extra motivated)
- Property type: SFR, small MF
- Years owned: 5+
- No recent listing activity
```

### #3 — Pre-Foreclosure / NOD (Time Pressure = Urgency)
```
Filter Criteria:
- Notice of Default (NOD) filed in last 90 days
- Property type: SFR, 1–4 unit
- Equity: Any (even negative equity owners may want out)
- Owner: Individual, not bank-owned
```

### #4 — Tax Delinquent (See Skill #8 for deep dive)
```
Filter Criteria:
- Delinquent: 2+ years
- Property type: SFR
- County records or PropStream "Tax Delinquent" filter
```

### #5 — Probate / Inherited Properties
```
Filter Criteria:
- Owner deceased (probate court filings)
- Recent title change via inheritance
- Out-of-state heir (highly motivated)
- PropStream: "Inherited" or "Probate" filter
```

### #6 — Vacant Properties
```
Filter Criteria:
- Utility disconnection (where available)
- No current listing
- PropStream "Vacant" flag
- Or combine D4D + county address mismatch
```

### #7 — Pre-MLS / Aged Listings
```
Filter Criteria:
- Expired MLS listing (60+ days on market, then expired)
- Or: Active 90+ days without price reduction
- Seller still owns = they tried and failed to sell retail
```

---

## List Stacking Workflow

### Step 1: Pull Each List Separately
Export each list as CSV from your data source with these minimum fields:
- APN (Parcel Number)
- Owner Name
- Property Address
- Owner Mailing Address
- Phone (if skip traced)
- List Source Tag

### Step 2: Standardize Format
Before merging, standardize address format:
```
NORMALIZATION RULES:
- All caps OR all lower (consistent)
- Expand abbreviations: ST → Street, AVE → Avenue
- Remove unit numbers from street address (keep in separate field)
- Zip: 5-digit only (remove +4)
```

### Step 3: Deduplicate and Stack
Match records by APN (most reliable) or address:
```
STACKING LOGIC:
1. Group all records with same APN
2. Count how many unique lists each property appears on
3. Add column: "Stack Score" = number of lists
4. Add column: "List Tags" = comma-separated list names
5. Sort by Stack Score descending
```

### Step 4: Prioritize Output
```
Stack Score Priority:
3+ lists → Tier 1 (call + mail + SMS)
2 lists  → Tier 2 (mail + SMS)
1 list   → Tier 3 (mail only)
```

---

## Example Prompts

**Building a stack:**
> "I'm targeting Lubbock County TX. Help me build a data stack for wholesaling SFR."

**Source comparison:**
> "Should I use PropStream or ATTOM for my market?"

**Analyzing uploaded lists:**
> "Here are 3 CSVs — my absentee list, tax delinquent list, and probate list. Stack them and show me the overlaps."

**Budget guidance:**
> "I have $150/month for data. What should I buy?"

---

## Deduplication Script Logic

When given multiple CSVs to stack:

```
PROCESSING STEPS:
1. Load all CSVs with source label column added
2. Normalize: lowercase all addresses, remove punctuation
3. Match by: APN (primary) OR normalized address (secondary)
4. Merge matching rows: combine all source tags, keep all unique phone/email fields
5. Add: stack_score = count of distinct sources per property
6. Output: 
   - stacked_master.csv (all records with scores)
   - tier1_priority.csv (stack_score >= 3)
   - tier2_mid.csv (stack_score = 2)
   - tier3_cold.csv (stack_score = 1)
```

---

## Integration Notes

### PropStream Quick Pull Guide
1. Log in → Lists → Build a List
2. Select Geography: County or Zip
3. Apply filters (equity, absentee, etc.)
4. Export → CSV
5. Max 2,000 records per export (free tier); unlimited on paid

### GHL Pipeline Tagging
When uploading stacked lists to GHL:
```
Tags to add:
- "stack-[score]" (e.g., stack-3)
- Each list source (e.g., "absentee", "tax-delinquent", "probate")
- Market tag (e.g., "lubbock-tx")
- Pull date (e.g., "2026-03")
```

### Combine with Other Skills
- **Tax Delinquency Finder (#8)** — Primary list source
- **Skip Trace Enhancer (#10)** — Add contact info to stacked list
- **Driving for Dollars (#7)** — Add D4D addresses as a fourth list layer
- **Deal Analyzer** — Run ARV analysis on top-tier stack leads before calling
