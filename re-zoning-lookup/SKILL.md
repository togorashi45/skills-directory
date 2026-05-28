# zoning-lookup

**Skill #72 — Zoning Lookup Assistant**

Determine permitted uses, ADU potential, variance options, and investment viability for a property based on its zoning classification. Guides investors through zoning research without needing to wade through municipal code.

## Trigger Phrases
- "What can I do with this property zoned [X]?"
- "Can I add an ADU to this property?"
- "Is this property zoned for multi-family?"
- "Zoning lookup for [address]"
- "Can I convert this to commercial use?"
- "What are the variance options for this property?"
- "Is this property legal non-conforming?"

## Inputs
- Property address or zoning code
- Intended use (STR, long-term rental, ADU, conversion, commercial, subdivision)
- Current property type and structure
- County/municipality name
- State

## Outputs
- Zoning classification explanation
- Permitted uses list
- Conditional/special use permits available
- ADU eligibility assessment
- Variance and rezoning options
- Red flags and deal considerations
- Links/resources for municipal code lookup
- Next steps for zoning verification

## Steps

### Step 1: Decode Zoning Classification

**Standard Residential Zones:**
| Code | Typical Meaning | Key Notes |
|------|----------------|-----------|
| R-1, RS, SF | Single-family residential | One unit per lot; ADU often allowed with permit |
| R-2, RD | Two-family / duplex | Duplex or 2 units typically permitted |
| R-3, RT | Low-density multi-family | 3-4 units typically permitted |
| R-4, RM, MF | Medium-high density multi | Apartments, condos permitted |
| R-5, RH | High density residential | High-rise apartments |
| MH, RMH | Mobile home / manufactured | Manufactured housing zones |

**Commercial Zones:**
| Code | Typical Meaning |
|------|----------------|
| C-1, NC, NB | Neighborhood commercial | Small retail, office, services |
| C-2, CC, GC | General commercial | Larger retail, auto, services |
| C-3, HC | Heavy commercial | Auto dealers, warehouses, big box |
| B-1, O-1 | Office/business | Professional offices |
| MU, MXD | Mixed-use | Residential + commercial combo |

**Industrial Zones:**
| Code | Typical Meaning |
|------|----------------|
| I-1, LI | Light industrial | Warehouse, light manufacturing |
| I-2, HI | Heavy industrial | Manufacturing, storage yards |

**Agricultural Zones:**
| Code | Typical Meaning |
|------|----------------|
| A-1, AG, RR | Agricultural / rural residential | Large lots, farming, some residential |

**Note:** Zoning codes vary significantly by municipality. Always verify with the local planning department.

### Step 2: Permitted Use Analysis

Based on zoning, determine:

**Residential Investor Uses:**
- Single-family rental allowed? (almost always yes in residential zones)
- Duplex/triplex allowed by right?
- Accessory Dwelling Unit (ADU) allowed?
- Short-term rental (STR) allowed? (increasingly regulated)
- Home occupation/business allowed?
- Group home / assisted living allowed? (special permits often required)

**Value-Add Uses:**
- Subdivision of lot possible?
- Lot coverage / FAR (floor area ratio) — can you add square footage?
- Setback requirements — can you build an addition, garage, pool?
- Height restrictions — limits on second story additions
- Parking requirements for multi-family

**Commercial Conversion:**
- Live-work unit allowed?
- Mixed-use conversion possible?
- What commercial uses are permitted in this zone?

### Step 3: ADU Eligibility Assessment

**Key ADU Questions:**
1. Does the base zoning allow ADUs?
2. Is there minimum lot size requirement?
3. Minimum distance from main structure?
4. Can ADU be detached or only attached/garage conversion?
5. Owner-occupancy requirement (some cities require owner to live on-site)?
6. Separate utility connections allowed?
7. STR use of ADU allowed?

**California ADU Note:** California SB 9 (2022) allows ministerial ADU approval statewide for single-family zones — many cities cannot deny ADU permits.

**Texas ADU Note:** Most Texas cities have no state ADU law — check local ordinances. Houston has no zoning at all; deed restrictions control.

**ADU Value Add Framework:**
- ADU adds rental income stream
- Average ADU rent: $800-2,500/month depending on market
- ADU construction cost: $80k-$300k+ depending on type
- Detached studio (500 sq ft) → typically $100k-180k
- Garage conversion → typically $60k-120k
- JADU (Junior ADU, < 500 sq ft interior room) → $20k-60k

### Step 4: Variance and Rezoning Options

**Variance (small departure from zoning rules):**
- Use variance → allows non-permitted use
- Area variance → allows different setback, height, lot coverage
- Process: Apply with planning department, public hearing, neighbor notification
- Timeline: 60-180 days typically
- Approval not guaranteed — neighbor opposition can kill it

**Conditional Use Permit (CUP) / Special Use Permit (SUP):**
- Allows uses that aren't permitted by right but can be approved with conditions
- Common for: STR in residential zone, group home, childcare, small business
- Less certain than rezoning; conditions may be onerous

**Rezoning:**
- Changes the actual zoning designation
- Requires city council or planning commission approval
- Most viable when: adjacent properties already have target zoning ("spot zoning" concern otherwise)
- Timeline: 3-12 months
- Cost: $5k-50k+ in fees and consultant costs for complex rezonings

**Non-Conforming Use:**
- Property was legally built under old zoning and current use doesn't comply
- "Grandfathered" — can usually continue non-conforming use
- Cannot usually expand or rebuild to non-conforming standards if >50% destroyed
- Investment risk: if property burns down, may not be able to rebuild same footprint

### Step 5: Zoning Research Workflow

**Step-by-Step Research Process:**

1. **Find the zoning code:** Go to [municipality] + "GIS zoning map" or "parcel viewer"
   - Most cities: search property address on city GIS portal
   - Result: zoning code like "R-2" or "B-1"

2. **Look up the code:** Search "[city name] zoning code" + the code
   - Most cities have their municipal code online (Municode.com covers many)
   - Find the chapter defining permitted uses for that zone

3. **Check overlay zones:** Some properties have additional restrictions
   - Flood zone overlay
   - Historic district overlay
   - Airport noise zone
   - Urban renewal / redevelopment zone

4. **Call the planning department:** For anything unclear
   - "I'm looking at [address], zoned [code]. Is [intended use] permitted by right, or does it need a CUP?"
   - Get the name of who you spoke with and document it

**Free Lookup Resources:**
- City/county GIS parcel viewer (search "[city name] parcel viewer" or "zoning map")
- Municode.com — searchable municipal codes
- FEMA Flood Map: msc.fema.gov
- Realtor.com/Zillow — sometimes shows zoning on listing pages
- Regrid.com — parcel data with zoning attributes

### Step 6: Output Zoning Report

```
ZONING ANALYSIS — [Property Address]
Municipality: [City/County, State]
Zoning Code: [Code]
Zone Classification: [Residential / Commercial / Industrial / Mixed-Use]

PERMITTED USES (By Right):
✅ [Use 1]
✅ [Use 2]

CONDITIONAL/SPECIAL PERMIT USES:
⚠️  [Use 1] — requires CUP (approx. X months, $X)
⚠️  [Use 2] — requires variance

PROHIBITED USES:
❌ [Use 1]
❌ [Use 2]

ADU POTENTIAL:
[Yes / No / Conditional]
[Details: detached/attached, size limits, owner-occupancy requirement]

INVESTMENT ASSESSMENT:
[Favorable / Acceptable / Challenging / Deal Issue]
Reason: [Brief rationale]

RED FLAGS:
• [Flag 1]
• [Flag 2]

NEXT STEPS:
1. Verify on [city name] GIS portal: [search URL if known]
2. Call planning department to confirm [specific question]
3. [Additional step]
```

## Example Prompts

### Basic Zoning Decode
```
I'm looking at a property in Phoenix zoned R1-6. I want to build an ADU and rent the main house long-term. What can I do with this property?
```

### ADU Feasibility Check
```
I have a 6,500 sq ft lot in Austin zoned SF-3. The house is 1,400 sq ft. Can I add a detached ADU? What are the rules?
```

### Commercial Conversion
```
I found a house zoned MU-2 (mixed use) in Kansas City. Can I convert the first floor to commercial and rent the second floor as a residential unit?
```

### Non-Conforming Use Check
```
I'm buying a 4-plex in a neighborhood that's now zoned R-1 (single family). The 4-plex was built in 1958. Is this a problem? Can I keep renting it as 4 units?
```

## Scripts

### Zoning Category Decoder
Input any standard zoning code. Output:
1. What zone type this likely is (residential/commercial/industrial)
2. Typical permitted uses
3. Key investment considerations
4. Warning that local codes vary and verification is required

### Municipal Lookup Workflow
For any property address:
1. Construct search URL: "[city] + zoning map" or "[city] + parcel viewer"
2. Suggest Municode.com search for code definitions
3. Provide 3 specific questions to ask the planning department

### ADU Value Calculator (Quick Estimate)
Input: location, lot size, garage presence
Output:
- ADU type options (detached, attached, garage conversion, JADU)
- Estimated construction cost range
- Estimated monthly rent range
- Simple payback period estimate

## Notes
- Zoning codes are hyperlocal — always verify with the actual municipality
- Texas is unique: Houston has no zoning; deed restrictions and setback ordinances control
- Some states preempt local zoning for certain uses (affordable housing, ADUs, group homes)
- Historic districts add a layer of restrictions beyond zoning
- Always check for deed restrictions separately — HOAs and deed restrictions override or add to zoning
