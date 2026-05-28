# Skill: Tax Delinquency Finder (#8)

## Description
Guides real estate investors through finding, pulling, and working tax-delinquent property lists. Covers county-by-county lookup workflows, delinquency threshold criteria, list parsing, and outreach prioritization. High-distress seller indicator — owners who can't pay taxes are often motivated to sell.

## Trigger Phrases
- "find tax delinquent properties"
- "pull tax delinquency list"
- "how do I find tax delinquent owners"
- "county tax records"
- "delinquent tax leads"
- "analyze this tax delinquent list"

## Inputs
- **County + State** — Target county and state for the search
- **Delinquency threshold** — Minimum years/amount delinquent (default: 2+ years)
- **Property type filter** — SFR, MF, land, commercial (default: SFR)
- **CSV upload** — Existing delinquency list for analysis/prioritization

## Outputs
1. **County Lookup Guide** — Step-by-step instructions for pulling delinquent list in target county
2. **Prioritized Lead List** — Sorted by delinquency amount, years owed, and property value
3. **Outreach Sequence** — First touch mailer/call scripts tailored to tax-delinquent sellers
4. **Red Flag Filter** — Removes properties with active foreclosure, IRS liens, or title issues

---

## Steps

### Step 1: Identify the County Data Source

Most counties publish delinquent tax rolls publicly. Lookup methods by source type:

**Online County Portals (most common):**
```
Search: "[County Name] [State] delinquent tax list"
OR: "[County Name] tax assessor delinquent property"
OR: "[County Name] treasurer delinquent taxes"
```

**Common Portal Names by State:**
- Texas: County Appraisal District (CAD) sites — e.g., lubbockcad.org
- Oklahoma: County Treasurer sites
- Colorado: County Treasurer / Public Trustee
- California: County Tax Collector
- Florida: County Property Appraiser + Tax Collector

**If No Online Portal:**
1. Call the county treasurer/tax collector office
2. Request the delinquent tax roll under public records law
3. Fee typically $0–$100 for the full list (often available as CSV or Excel)

---

### Step 2: Filter the List

Apply these filters to isolate high-priority leads:

**Include:**
- Delinquent 2+ years (motivated, running out of time)
- SFR or small multifamily (1–4 units) unless targeting commercial
- Assessed value: $40K–$400K (sweet spot for investor deals)
- Owner address ≠ property address (absentee owner = more motivated)

**Exclude:**
- Already in foreclosure (check county records)
- Banks/lenders as owner (they won't negotiate like motivated sellers)
- Properties with $0 assessed value (data errors)
- Owner = government/city/state (won't sell conventionally)
- Mobile homes without land (financing complications)

---

### Step 3: Score and Prioritize

Score each property 1–10 based on:

| Factor | Points |
|--------|--------|
| 3+ years delinquent | +3 |
| 2 years delinquent | +2 |
| Absentee owner | +2 |
| Taxes > $5,000 owed | +2 |
| Assessed value $75K–$250K | +1 |
| No mortgage/lien on record | +2 |

**Priority tiers:**
- 8–10: Immediate outreach (call + mail)
- 5–7: First mail wave
- 1–4: Secondary list, mail only

---

### Step 4: Data Enrichment

Before outreach, enrich each record:

1. **Owner Name + Mailing Address** — From county records (often included in delinquent list)
2. **Property Characteristics** — Beds/baths/sqft from county assessor
3. **Estimated ARV** — Pull from Zillow/Redfin or run through ARV Analyzer skill
4. **Mortgage Status** — Run through county recorder for open liens
5. **Skip Trace** — If mailing address is missing, use Skip Trace Enhancer (#10)

---

### Step 5: Outreach Sequence

**Recommended 4-touch sequence for tax delinquent leads:**

**Touch 1 (Day 1): Yellow Letter / Handwritten-Style Postcard**
```
Subject: Your Property at [Address]

Hi [Owner Name],

I'm a local investor and noticed your property may have some tax challenges. 
I help homeowners in situations like yours — I can close quickly, pay all 
costs, and potentially help with the back taxes.

No obligation. Just call or text me: [Your Number]

[Your Name]
```

**Touch 2 (Day 14): Direct Mail Letter**
```
[Owner Name],

I reached out a couple weeks ago about [Address]. 

I know tax situations can be stressful. I work with homeowners who need 
a fast, private solution. I can often close in 2–3 weeks and handle the 
back taxes at closing.

If you'd like to talk — even just to understand your options — call me:
[Your Number]
```

**Touch 3 (Day 30): Postcard with Urgency**
```
Final notice — if taxes remain unpaid, the county may initiate 
a tax sale on your property at [Address].

I may be able to help. Call today: [Your Number]
```

**Touch 4 (Day 60): Final Letter**
```
[Owner Name] — This is my last attempt to reach you regarding [Address].

If you're still interested in a private, quick sale, I'm ready to move fast.
Call or text: [Your Number]
```

---

## Example Prompts

**Finding the list:**
> "How do I pull the delinquent tax list for Lubbock County, Texas?"

**Analyzing an uploaded list:**
> "Here's my tax delinquent CSV — sort it and tell me who to call first" [file attached]

**Outreach scripts:**
> "Write me a yellow letter for a tax delinquent owner in Amarillo TX"

**Threshold guidance:**
> "How many years delinquent should I focus on?"

---

## County-Specific Notes

### Texas
- County Appraisal Districts publish searchable databases
- Key site: [CountyCAD].org (e.g., lubbockcad.org, taad.org)
- Texas tax sales are trustee sales, very investor-friendly
- Redemption period: None for investment properties after tax sale

### Oklahoma
- County Treasurer sites — often have online delinquent lists
- Oklahoma has a 2-year redemption period — target pre-sale

### General Rule
The earlier you contact a delinquent owner (before county sends formal notices), the more motivated they are and the less desperate the conversation feels. Years 2–3 of delinquency = sweet spot.

---

## Data Parser Script

When given a CSV/spreadsheet of tax delinquent records, apply this parsing logic:

```
PARSING SEQUENCE:
1. Remove duplicates (same APN/parcel number)
2. Remove rows where: Owner = Bank/LLC/Government
3. Add column: "Absentee" = YES if Owner Address ≠ Property Address
4. Add column: "Years Delinquent" = (Current Year - First Delinquent Year)
5. Add column: "Priority Score" = (Years × 1.5) + (Absentee × 2) + (Amount/1000 × 0.5)
6. Sort by Priority Score descending
7. Export top 100 as "Priority List" and remaining as "Secondary List"
```

---

## Integration Notes

### GHL Pipeline
Add delinquent tax leads to the "Ready to Reset Sales" pipeline at "Lead" stage:
```
POST https://rest.gohighlevel.com/v1/contacts/
Tags: ["tax-delinquent", "[county]", "year-[YYYY]", "priority-[level]"]
Custom fields: years_delinquent, taxes_owed, first_delinquent_year
```

### Combine with Other Skills
- **Skip Trace Enhancer (#10)** — Find owner contact info from property records
- **Driving for Dollars (#7)** — Cross-reference D4D list with delinquent list for double-motivated leads
- **Investor Data Stack (#9)** — Layer tax delinquency with other data sources
