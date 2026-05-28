# Rehab Scope of Work — Skill #48

**Skill ID:** rehab-scope-of-work  
**Category:** Rehab & Project Management  
**Status:** Built  
**Target Users:** RE investors, flippers, rehabbers

## Description

Generate detailed, room-by-room Scopes of Work (SOW) from walkthrough notes, inspection reports, or voice-to-text observations. Outputs a trade-broken-down SOW with line items suitable for contractor bidding, lender review, or internal budgeting.

## When to Use

- After a property walkthrough before putting the deal under contract
- After receiving an inspection report on an acquisition
- Before soliciting contractor bids (SOW ensures apples-to-apples comparison)
- When preparing a lender rehab package (hard money, private money)

## Inputs

1. **Property address** — for header/reference
2. **Walkthrough notes** — free-form text, voice-to-text, or bullet list of observations by room
3. **Deal type** — flip / BRRRR / rental hold (affects finish level)
4. **Target ARV** — informs finish spec decisions (entry-level, mid, premium)
5. **Inspection report** (optional) — attach PDF or paste key findings

## Outputs

- **Room-by-room SOW** — each room listed with specific tasks
- **Trade breakdown** — tasks grouped by GC, Plumbing, Electrical, HVAC, Roofing, Landscaping
- **Line-item cost estimates** — rough ranges based on national averages (contractor to confirm)
- **Materials specification notes** — finish level guidance per item
- **Total estimated rehab range** — low / mid / high

## Steps

1. **Collect inputs** — gather walkthrough notes and any inspection report
2. **Run SOW Prompt** (see Example Prompts below)
3. **Review output** — verify all rooms and systems are covered
4. **Attach to bid requests** — send SOW to contractors for apples-to-apples bids
5. **Update after bids** — refine cost column once actual bids come in

## Example Prompts

### Standard SOW Generation
```
You are a real estate rehab specialist. Generate a detailed Scope of Work for the following property.

Property: [ADDRESS]
Deal Type: [Flip / BRRRR / Rental]
Target ARV: $[XXX,XXX]
Finish Level: [Entry / Mid / Premium]

Walkthrough Notes:
[PASTE NOTES HERE]

Format the SOW as follows:
1. Room-by-room breakdown (list every room observed)
2. For each room: specific tasks required, materials needed, finish spec
3. Trade summary section: GC, Plumbing, Electrical, HVAC, Roofing, Other
4. Line-item cost estimate column (use national averages, flag unknowns)
5. Total estimated rehab: Low / Mid / High range
6. Notes on items requiring specialist quotes (foundation, mold, structural)
```

### From Inspection Report
```
I have an inspection report for a property I'm considering. Extract all repair items and organize them into a contractor-ready Scope of Work.

Property: [ADDRESS]
Inspection Report:
[PASTE KEY FINDINGS]

Prioritize items as:
- Critical (must fix before close or immediately after)
- Important (fix before listing/renting)
- Cosmetic (optional for value-add)

Group by trade. Estimate cost ranges for each item.
```

### Quick Voice Note SOW
```
I just walked a property and recorded voice notes. Transcribe and organize these into a professional Scope of Work for contractor bidding.

Voice Notes:
[PASTE TRANSCRIPTION]

Output: Room-by-room SOW with trade breakdown and rough cost estimates.
```

## Scripts

### `estimate-line-items.md` — Cost Range Reference

| Item | Low | Mid | High | Notes |
|------|-----|-----|------|-------|
| Full kitchen remodel | $8,000 | $18,000 | $40,000+ | Per size/spec |
| Kitchen cabinet refresh | $1,500 | $4,000 | $8,000 | Paint + hardware |
| Bathroom full gut | $4,000 | $8,000 | $18,000 | Per fixture quality |
| Bathroom cosmetic | $800 | $2,500 | $5,000 | |
| New roof (1,500 sq ft) | $6,000 | $10,000 | $18,000 | Per material |
| HVAC system replace | $5,000 | $9,000 | $15,000 | Per zone/size |
| Electrical panel upgrade | $1,500 | $3,000 | $6,000 | |
| Full rewire (per room) | $500 | $1,200 | $2,500 | |
| Plumbing rough-in | $2,000 | $5,000 | $12,000 | |
| Flooring (per sq ft) | $2 | $5 | $12 | LVP to hardwood |
| Interior paint (per room) | $200 | $400 | $800 | |
| Exterior paint | $2,500 | $6,000 | $12,000 | |
| Windows (per unit) | $300 | $600 | $1,200 | |
| Foundation repair | $3,000 | $12,000 | $50,000+ | Get specialist quote |
| Landscaping/cleanup | $500 | $2,500 | $8,000 | |

### Trade Breakdown Template

```
SCOPE OF WORK — [ADDRESS]
Date: [DATE] | Deal Type: [FLIP/BRRRR/RENTAL] | ARV: $[XXX,XXX]

=== GC / GENERAL ===
[ ] Item:                Cost Est:
[ ] Item:                Cost Est:

=== PLUMBING ===
[ ] Item:                Cost Est:
[ ] Item:                Cost Est:

=== ELECTRICAL ===
[ ] Item:                Cost Est:

=== HVAC ===
[ ] Item:                Cost Est:

=== ROOFING ===
[ ] Item:                Cost Est:

=== LANDSCAPING ===
[ ] Item:                Cost Est:

TOTAL ESTIMATED REHAB: $[LOW] – $[HIGH]
Contingency (10–15%): $[AMT]
TOTAL WITH CONTINGENCY: $[AMT]

Specialist quotes needed: [LIST ITEMS]
```

## Tips

- Always add 10–15% contingency — surprises happen
- For flips: use mid finish unless ARV demands premium
- For rentals: entry/mid only — avoid over-improving
- Items requiring specialist quotes: foundation, mold remediation, structural, asbestos/lead
- Send SOW to minimum 3 contractors; use Contractor Bid Analyzer skill to compare

## Related Skills

- `contractor-bid-analyzer` — compare bids against this SOW
- `rehab-budget-tracker` — track actuals vs. this SOW estimate
- `draw-schedule` — build milestone-based payment schedule from this SOW
