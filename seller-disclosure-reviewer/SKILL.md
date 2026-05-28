---
name: seller-disclosure-reviewer
description: "Analyze seller disclosure documents for red flags, negotiation leverage, and risk assessment. Inputs: disclosure text or PDF content. Outputs: green/yellow/red risk assessment per category, negotiation points, estimated repair costs, recommended contingencies."
---

# Skill: Seller Disclosure Reviewer

## Purpose
Turn raw seller disclosure statements into actionable intelligence. Scan for red flags across 12 categories, assign green/yellow/red risk ratings, estimate repair costs, and generate negotiation leverage points. Output is a structured risk report that tells buyers exactly what to push on and what to walk away from.

## Inputs

| Field | Description |
|-------|-------------|
| `disclosure_text` | Full text of seller disclosure (paste directly or provide PDF path) |
| `property_address` | Property address for report header |
| `property_type` | SFR / condo / multifamily / commercial |
| `asking_price` | Seller's asking price (for repair cost % context) |
| `deal_type` | investor_flip / investor_rental / primary_residence / commercial |
| `buyer_tolerance` | conservative / moderate / aggressive (affects risk thresholds) |

If disclosure is a PDF, use the `nano-pdf` or `pdf` skill to extract text first, then pass text to this skill.

## Process

1. **Ingest disclosure text.** Read the full document.
2. **Scan each of the 12 categories** using the criteria below.
3. **Assign risk rating** (🟢 Green / 🟡 Yellow / 🔴 Red) for each category.
4. **Identify specific disclosures** that triggered each rating.
5. **Estimate repair costs** for each flagged item using the cost reference guide.
6. **Generate negotiation points** — specific asks based on the findings.
7. **Recommend contingencies** appropriate to the risk profile.
8. **Calculate total risk exposure** — low/medium/high estimated repair range.
9. **Deliver structured report** using the output template.

## Risk Rating Criteria

### 🟢 GREEN — No action needed
- Item disclosed as "No" or "Not Applicable"
- Disclosed issue is minor, cosmetic, and inexpensive to address
- Issue already remediated with documentation

### 🟡 YELLOW — Monitor / negotiate
- Item disclosed as "Yes" with limited detail
- Issue is older/aging but currently functional
- Repair cost estimated $500–$5,000
- May require further investigation during inspection

### 🔴 RED — High priority / potential deal-breaker
- Structural, foundation, water intrusion, or major system failure
- Undisclosed or vague on significant issues
- Estimated repair cost >$5,000 or indeterminate
- Multiple related issues that compound each other
- History of recurring problems

---

## 12 Category Scan Guide

### 1. ROOF
Look for: Age, past repairs, leaks (current or past), storm damage, insurance claims, material type (asphalt/metal/tile/flat), condition rating.

🔴 Red flags:
- Age >20 years (asphalt shingles typical lifespan 20-25yr)
- Active leaks or known leak history
- Insurance claim paid but repairs not completed
- "Unknown" age
- Multiple repairs or patches

🟡 Yellow flags:
- Age 15-20 years, no known issues
- Minor repairs completed in last 5 years
- Flat roof (shorter lifespan, higher maintenance)

Cost reference:
- Full replacement (SFR, 2,000 SF): $8,000–$18,000 (asphalt) / $20,000–$40,000 (metal)
- Partial repair: $500–$3,500
- Flat roof replacement: $8,000–$20,000

### 2. FOUNDATION / STRUCTURE
Look for: Cracks, settling, heaving, moisture intrusion, previous repairs, pier work, drainage issues.

🔴 Red flags:
- Any "yes" on foundation cracks, settling, or movement
- Pier and beam repairs or "piers added"
- Drainage issues near foundation
- "Structural engineer report" mentioned
- Water intrusion in basement/crawlspace related to foundation

🟡 Yellow flags:
- Cosmetic cracks only (hairline, non-structural)
- Previous drainage improvements completed

Cost reference:
- Foundation repair (minor — crack sealing): $500–$3,000
- Foundation repair (moderate — piers): $5,000–$15,000
- Foundation repair (major — full perimeter): $15,000–$50,000+
- Drainage correction: $2,000–$8,000

### 3. WATER DAMAGE / MOISTURE / FLOODING
Look for: Past flooding, water intrusion, roof leaks causing interior damage, plumbing leaks causing damage, FEMA flood zone status, sump pump presence.

🔴 Red flags:
- Any confirmed flooding (interior)
- Mold or mildew disclosed
- Water damage in basement/crawlspace/walls
- Insurance claim for water damage
- Property in FEMA 100-year flood zone (AE, VE zones)

🟡 Yellow flags:
- Minor moisture in crawlspace (addressed)
- Sump pump present (may indicate moisture history)
- FEMA flood zone X (moderate/minimal risk)

Cost reference:
- Mold remediation (minor): $1,500–$5,000
- Mold remediation (major): $5,000–$30,000+
- Water damage restoration: $3,000–$15,000
- Flood insurance (annual, if required): $800–$3,000/yr (affects buyer carrying costs)

### 4. PEST / TERMITE HISTORY
Look for: Termite damage, active infestation, past treatment, wood-destroying insects (WDI), rodents.

🔴 Red flags:
- Active termite infestation disclosed
- Structural termite damage noted
- Multiple past treatments suggesting recurring problem
- Wood rot related to pest activity

🟡 Yellow flags:
- Past treatment completed, no active infestation
- Wood rot disclosed (minor, non-structural)

Cost reference:
- Termite treatment: $500–$2,500
- Minor wood rot repair: $500–$2,000
- Structural wood damage (sill plates, joists): $3,000–$15,000+

### 5. HVAC (HEATING & COOLING)
Look for: Age of furnace/AC units, last service date, repairs, condition, fuel type, zoning, known issues.

🔴 Red flags:
- System age >15 years (furnace) / >12 years (AC)
- "Unknown" age
- Known malfunction or recent repair
- "As-is" or "replaced compressor" language

🟡 Yellow flags:
- Age 10-15 years, currently functional
- System serviced but old
- Window units only (no central HVAC)

Cost reference:
- AC unit replacement (per ton, 3-ton avg): $3,500–$7,500
- Furnace replacement: $2,500–$5,500
- Full HVAC system replacement: $8,000–$15,000
- Ductwork repair/replacement: $2,000–$8,000

### 6. ELECTRICAL
Look for: Panel age/brand, amp service, knob-and-tube or aluminum wiring, GFCI/AFCI presence, code violations, permits.

🔴 Red flags:
- Federal Pacific (Stab-Lok) or Zinsco panels (fire hazard — major issue)
- Knob-and-tube wiring (pre-1950 homes)
- Aluminum branch circuit wiring (fire hazard)
- Known electrical code violations
- < 100 amp service (modern minimum is 200 amp)
- Unpermitted electrical work disclosed

🟡 Yellow flags:
- Panel age >30 years, no known issues
- 100 amp service (functional but dated)
- Some outlets lacking GFCI in wet areas

Cost reference:
- Panel replacement (200 amp): $2,500–$5,000
- Full rewire (SFR): $8,000–$20,000
- Knob-and-tube remediation: $10,000–$30,000+
- GFCI outlet installation: $200–$800

### 7. PLUMBING
Look for: Pipe material (galvanized, polybutylene, lead), water heater age, leaks (past or present), sewer line condition, low water pressure, drain issues.

🔴 Red flags:
- Polybutylene (grey plastic) pipes — class action settlement material, known failure rate
- Lead pipes or lead solder (pre-1986 construction)
- Active leaks or leak history
- Sewer line issues (roots, bellies, breaks)
- Water heater >12 years old
- "Slow drains throughout" or similar

🟡 Yellow flags:
- Galvanized pipes (aging, pre-1970s)
- Water heater 8-12 years old
- Single past plumbing leak, repaired

Cost reference:
- Water heater replacement: $1,000–$2,500
- Full repipe (SFR, polybutylene): $4,000–$12,000
- Sewer line repair: $3,000–$10,000
- Sewer line replacement: $8,000–$25,000+
- Leak repair: $200–$2,000

### 8. INSURANCE CLAIMS HISTORY
Look for: Number of claims, claim types, dates, amounts paid, whether issues were fully remediated.

🔴 Red flags:
- 2+ claims in last 5 years (may affect insurability)
- Large claim amounts ($10,000+)
- Claims for water, fire, or mold
- Claim paid but repairs not documented/completed

🟡 Yellow flags:
- 1 claim, fully remediated with documentation
- Minor claim (< $5,000) for routine issue

Note: Request CLUE report (Comprehensive Loss Underwriting Exchange) during due diligence. Seller is required to disclose known claims. CLUE report reveals 7-year claim history.

### 9. ENVIRONMENTAL HAZARDS
Look for: Lead paint (pre-1978), asbestos, radon, underground storage tanks (UST), contamination, proximity to Superfund sites.

🔴 Red flags:
- Known asbestos in living areas (not encapsulated)
- Lead paint in deteriorating condition
- Radon levels >4 pCi/L
- UST on property (oil tanks, gas tanks)
- Any environmental contamination disclosed

🟡 Yellow flags:
- Pre-1978 construction (lead paint present but intact)
- Asbestos in non-disturbed areas (attic insulation, floor tiles under carpet)
- Radon tested, 2-4 pCi/L

Cost reference:
- Radon mitigation system: $800–$2,500
- Asbestos abatement (minor): $1,500–$5,000
- Asbestos abatement (major): $10,000–$50,000+
- Lead paint remediation: $3,000–$15,000
- UST removal: $5,000–$30,000+

### 10. NEIGHBORHOOD / EXTERNAL ISSUES
Look for: Noise complaints, nuisance neighbors, traffic issues, flight paths, industrial proximity, crime history, neighborhood association disputes.

🔴 Red flags:
- Ongoing nuisance neighbor situations
- Litigation with neighbors
- Proximity to industrial or commercial noise/odor sources
- Known drug activity or crime concentration

🟡 Yellow flags:
- Minor neighbor disputes (resolved)
- General traffic noise (no active complaint)

Note: Cross-reference with public records and community feedback. Disclosure doesn't always capture full picture.

### 11. HOA / COMMUNITY ISSUES
Look for: HOA violations, pending assessments, litigation, financial health of HOA, special assessments.

🔴 Red flags:
- Active HOA violations against property
- Pending special assessment (can be thousands)
- HOA in litigation
- HOA underfunded or in financial distress

🟡 Yellow flags:
- Resolved HOA violations
- Recent HOA dues increase

Note: Request HOA financials, meeting minutes (last 2 years), reserve study, and any pending violation letters during due diligence.

### 12. PERMITS / UNPERMITTED WORK
Look for: Additions, renovations, converted spaces (garage, basement, attic) — ask if permits were obtained.

🔴 Red flags:
- Known unpermitted additions or conversion (adds lender/insurance risk)
- "Work done without permits" disclosed
- Work done by owner or unlicensed contractor

🟡 Yellow flags:
- Permits obtained but final inspection pending
- Minor cosmetic work without permits

Note: Always verify permits with local building department during due diligence. Unpermitted work can affect financing (FHA/VA especially), insurance, and resale.

---

## Output Template

```
SELLER DISCLOSURE REVIEW REPORT
=====================================
Property:      [PROPERTY_ADDRESS]
Asking Price:  $[ASKING_PRICE]
Property Type: [PROPERTY_TYPE]
Buyer Type:    [DEAL_TYPE]
Reviewed By:   Marcus AI (RE Reset)
Date:          [DATE]
=====================================

RISK SUMMARY
Overall Risk Level: [LOW / MEDIUM / HIGH]
Estimated Repair Range: $[LOW] – $[HIGH]
Critical Issues: [COUNT]
Items to Investigate: [COUNT]

CATEGORY RATINGS
-----------------
1. Roof             [🟢/🟡/🔴] — [ONE LINE SUMMARY]
2. Foundation       [🟢/🟡/🔴] — [ONE LINE SUMMARY]
3. Water/Moisture   [🟢/🟡/🔴] — [ONE LINE SUMMARY]
4. Pest/Termite     [🟢/🟡/🔴] — [ONE LINE SUMMARY]
5. HVAC             [🟢/🟡/🔴] — [ONE LINE SUMMARY]
6. Electrical       [🟢/🟡/🔴] — [ONE LINE SUMMARY]
7. Plumbing         [🟢/🟡/🔴] — [ONE LINE SUMMARY]
8. Insurance Claims [🟢/🟡/🔴] — [ONE LINE SUMMARY]
9. Environmental    [🟢/🟡/🔴] — [ONE LINE SUMMARY]
10. Neighborhood    [🟢/🟡/🔴] — [ONE LINE SUMMARY]
11. HOA             [🟢/🟡/🔴] — [ONE LINE SUMMARY]
12. Permits         [🟢/🟡/🔴] — [ONE LINE SUMMARY]

DETAILED FINDINGS
-----------------
[For each RED or YELLOW category, provide:]

CATEGORY NAME [RATING]
Disclosed: [Exact quote or paraphrase from disclosure]
Risk: [Why this matters]
Estimated Cost: $[RANGE]
Action Required: [What to do — inspect, request credit, walk away, etc.]

NEGOTIATION LEVERAGE
-----------------
Based on findings, recommend the following negotiation points:

1. [ITEM] — Ask for $[AMOUNT] credit at closing OR seller to complete repair prior to closing.
   Justification: [Brief rationale]

2. [ITEM] — Request documentation of [repair/treatment/permit] before removing inspection contingency.

3. [ITEM] — If [X] is confirmed during inspection, reserve right to renegotiate or terminate.

TOTAL ESTIMATED NEGOTIATION RANGE: $[LOW] – $[HIGH]

RECOMMENDED CONTINGENCIES
-----------------
Based on this disclosure, include the following in your purchase agreement:
[ ] Standard inspection contingency (minimum [X] days)
[ ] Sewer scope inspection (if plumbing issues noted)
[ ] Roof inspection by licensed roofing contractor
[ ] Foundation inspection by licensed structural engineer
[ ] Environmental assessment (Phase I if commercial; radon/lead test if residential)
[ ] CLUE report review (insurance claims history)
[ ] HOA document review and special assessment inquiry
[ ] Permit verification with local building department
[ ] [OTHER SPECIFIC TO THIS DEAL]

DUE DILIGENCE CHECKLIST — Additional Items to Request
-----------------
[ ] Past inspection reports (if any)
[ ] Receipts/documentation for all disclosed repairs
[ ] Warranty documents for major systems (HVAC, roof, appliances)
[ ] CLUE report (7-year insurance history)
[ ] HOA financials + reserve study (if applicable)
[ ] Permit history from building department
[ ] Utility bills (last 12 months)
[ ] Survey (if boundary or easement concerns)
=====================================
```

---

## Examples

### Example 1: Clean SFR — Mostly Green
**Disclosure says:** New roof 2022, HVAC replaced 2020, no known leaks, no foundation issues, no HOA, no claims in 5 years, pre-1978 construction.
**Output:** Green on most categories. Yellow on environmental (pre-1978 = lead paint possible). Recommend: standard inspection, lead paint test. Negotiation leverage: minimal.

### Example 2: High-Risk Flip — Multiple Red Flags
**Disclosure says:** "Foundation — yes, some cracking — repaired with piers in 2019." "Roof — yes, leak repaired 2021." "Insurance claim 2021 — water damage, $18,000." "HVAC — unknown age." "Electrical — original panel, 1964 construction." "Plumbing — some galvanized, some updated."
**Output:** Foundation RED ($5,000-15,000), Roof YELLOW ($500-3,500), Water/Moisture RED (claim + roof = elevated), HVAC RED (unknown = budget replacement $8-15K), Electrical RED (1964 panel = likely Federal Pacific, full rewire possible $15-25K), Plumbing YELLOW. Total risk exposure: $35,000–$75,000. Recommend: structural engineer, licensed electrician inspection, full due diligence. Negotiate $30,000+ price reduction or walk.
