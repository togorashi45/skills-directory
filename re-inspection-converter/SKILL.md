---
name: re-inspection-converter
description: Convert a home inspection report (PDF, text, or pasted notes) into a clean itemized rehab scope of work with cost estimates per line item. Separates must-fix items from optional upgrades. Output is contractor-ready for bidding. Use when you have an inspection report and need a fast SOW and budget to underwrite a deal or negotiate repairs. Triggers on: convert this inspection, turn inspection into scope, inspection to SOW, what does this inspection report mean for rehab cost, inspection scope, inspection to budget.
---

# Inspection Scope Converter — Skill #17

## Description
Convert a home inspection report (PDF, text, or pasted notes) into a clean, itemized rehab scope of work with estimated costs per line item. Separates must-fix items from optional upgrades. Formats output ready to hand to a contractor for bidding.

**Use when:** You have an inspection report and need a fast SOW + budget estimate to underwrite a deal or negotiate repairs.

**Triggers on:** "convert this inspection," "turn inspection into scope," "inspection to SOW," "what does this inspection report mean for rehab cost"

## Inputs
- Inspection report (PDF upload, pasted text, or typed summary of findings)
- Property type (SFR, duplex, condo, multifamily)
- Target use (flip / rental / wholesale)
- Market (affects labor cost assumptions — ask if not provided)

## Outputs
1. **Itemized Scope of Work** — room-by-room, trade-by-trade
2. **Cost-Per-Line-Item Estimates** — low/high range per item
3. **Total Rehab Budget Range** — conservative vs. aggressive
4. **Priority Tiers:**
   - 🔴 Must Fix (safety, code, lender-required)
   - 🟡 Should Fix (functional issues affecting value/rent)
   - 🟢 Optional (cosmetic upgrades)
5. **Negotiation Leverage Summary** — top issues to use in price negotiation

## Steps

### Step 1 — Intake
Ask for the inspection report if not provided. Accept:
- PDF (use pdf tool to extract text)
- Pasted text
- Bullet summary of findings

Also confirm: property type, intended exit strategy (flip/rental), market if known.

### Step 2 — Parse & Categorize
Analyze the report and extract all findings. Group by:
- **Roof** (age, condition, leaks, flashing)
- **Foundation/Structure** (cracks, settlement, waterproofing)
- **Electrical** (panel age, GFCI, open circuits, knob-and-tube)
- **Plumbing** (pipe material, water heater age, leaks, water pressure)
- **HVAC** (furnace/AC age, efficiency, ductwork)
- **Exterior** (siding, windows, doors, grading/drainage)
- **Interior** (flooring, walls, ceilings, bathrooms, kitchen)
- **Appliances** (age and condition)
- **Safety** (CO detectors, smoke detectors, radon, asbestos flags)

### Step 3 — Cost Estimation
Apply the following cost benchmarks (national averages — adjust for market):

**Roof:**
- Full replacement (asphalt shingles): $8,000–$18,000 / 2,000 SF
- Partial repair: $500–$3,000
- Gutters: $1,500–$3,500

**Foundation:**
- Crack injection: $300–$800/crack
- Full waterproofing: $5,000–$15,000
- Structural repair: $10,000–$50,000+

**Electrical:**
- Panel upgrade (100A→200A): $1,500–$3,500
- Rewire whole house: $8,000–$20,000
- GFCI outlets (per room): $150–$300
- Outlet repairs: $100–$400 each

**Plumbing:**
- Water heater replacement: $800–$2,000
- Full replumb (copper): $4,000–$15,000
- Partial repair/leak fix: $300–$1,500

**HVAC:**
- New HVAC system: $4,000–$10,000
- Furnace only: $2,500–$5,000
- AC unit: $2,000–$5,000
- Duct cleaning/repair: $500–$2,000

**Exterior:**
- New windows (per window): $400–$1,200
- Exterior door: $800–$2,500
- Siding repair: $2,000–$8,000
- Full siding replacement: $8,000–$25,000
- Grading/drainage: $500–$3,000

**Interior:**
- Full paint (interior): $3,000–$8,000
- Flooring (LVP, per SF): $3–$8 installed
- Bathroom remodel (cosmetic): $3,000–$8,000
- Full bathroom remodel: $8,000–$20,000
- Kitchen remodel (cosmetic): $5,000–$15,000
- Full kitchen: $15,000–$50,000+

**Appliances:**
- Washer/Dryer: $600–$1,500 pair
- Refrigerator: $500–$1,500
- Range/Oven: $500–$1,500
- Dishwasher: $400–$900

### Step 4 — Format Output

Use this structure:

```
INSPECTION SCOPE OF WORK — [Property Address]
Generated: [Date]
Inspector's Report Date: [if known]

═══════════════════════════════════════
SUMMARY
═══════════════════════════════════════
Total Items Found: XX
🔴 Must Fix: XX items (~$XX,XXX–$XX,XXX)
🟡 Should Fix: XX items (~$XX,XXX–$XX,XXX)
🟢 Optional: XX items (~$XX,XXX–$XX,XXX)

TOTAL REHAB ESTIMATE: $XX,XXX – $XX,XXX
(Conservative: $XX,XXX | Aggressive: $XX,XXX)

═══════════════════════════════════════
DETAILED SCOPE
═══════════════════════════════════════

[CATEGORY - e.g., ROOF]
Priority: 🔴 Must Fix
Finding: [Inspector finding]
Scope: [What to do]
Estimated Cost: $X,XXX – $X,XXX
Notes: [Trade needed, permit required, etc.]

[repeat for each item]

═══════════════════════════════════════
NEGOTIATION LEVERAGE
═══════════════════════════════════════
Top 3 items to use in price reduction request:
1. [Item] — ~$X,XXX
2. [Item] — ~$X,XXX
3. [Item] — ~$X,XXX
Suggested price reduction request: $XX,XXX
```

### Step 5 — Deliver
Present the completed scope. Ask if they want:
- A contractor-ready formatted version (plain text with no priority labels)
- An export to Google Docs / Drive
- Integration with Deal Analyzer / Quick Underwrite (#19)

## Example Prompts

**Basic:**
> "Here's my inspection report. Convert it to a scope of work with costs: [paste text]"

**With strategy:**
> "I'm flipping this house. Inspection report attached. Give me must-fix items and flag anything the lender might require."

**Negotiation focus:**
> "What are the biggest issues in this inspection I can use to negotiate the price down?"

## Scripts

### cost-estimator.md
Regional adjustment multipliers (apply to national averages):
- High cost markets (CA, NY, MA, WA): 1.4–1.8x
- Mid-tier (TX, FL, CO, AZ): 0.9–1.1x
- Low cost (OH, IN, KY, TN, AR): 0.7–0.9x
- Rural: 0.6–0.8x (lower labor, but higher material shipping)

When market is known, apply multiplier to all estimates.

### scope-to-sow-formatter.md
To generate a clean contractor-ready SOW (no priority labels):
1. Extract all 🔴 Must Fix + 🟡 Should Fix items
2. Format as numbered list: `[Trade]: [Description of work]`
3. Group by trade: Roofing / Electrical / Plumbing / HVAC / General Contractor
4. Add note: "All work to meet current local building codes. Permits required where applicable."

## Integration
- Feeds into: **Quick Underwrite (#19)** — use rehab budget output as rehab cost input
- Pairs with: **Photo Condition Estimator (#18)** — cross-check photo vs. inspection findings
- Outputs to: **Rehab Budget Tracker** — paste scope into tracker template

## Notes
- Always add 10–15% contingency to final estimate
- "Inspector findings" ≠ "contractor bids" — actual bids may vary 20–40%
- Lender-required repairs typically include: active leaks, electrical hazards, structural issues, missing HVAC
- For wholesale deals, focus only on 🔴 Must Fix to calculate minimum rehab
