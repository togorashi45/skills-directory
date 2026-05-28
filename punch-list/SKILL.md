# Skill: Punch List Generator (#56)

## Description
Generates a comprehensive end-of-project punch list from walkthrough notes. Organizes deficiencies by category (cosmetic vs. functional vs. safety), assigns contractor responsibility, and formats for clear contractor communication.

## Inputs
- **Walkthrough Notes** (required): Raw notes from the property walkthrough — can be voice-to-text, bullet points, or a description of what you observed room by room
- **SOW Reference** (optional): Original scope of work — used to cross-check items that were supposed to be done but aren't
- **Contractor List** (optional): Names/trades of contractors on the job — used for assignment
- **Property Address** (optional): For formatted header

## Outputs
- Organized punch list by room and category
- Each item classified: Cosmetic / Functional / Safety
- Priority level: Must Fix (blocking CO, listing, or sale) / Fix Before Closing / Optional
- Contractor assignment for each item
- Summary count: X items, X critical, X assigned to [contractor]
- Contractor-ready version (single-trade view, e.g., "Electrician punch list")

## Steps

### Step 1: Parse Walkthrough Notes
Extract all deficiency items from the notes. Don't editorialize — capture exactly what was observed.

Common item types to listen for:
- Paint issues (missed spots, drips, wrong color, overspray)
- Flooring issues (gaps, transitions missing, lippage, scratches)
- Door issues (not closing, not latching, missing hardware, paint on hinges)
- Trim issues (gaps, nail holes not filled, not caulked)
- Cabinet issues (doors misaligned, hardware missing, soft-close not working)
- Fixture issues (drips, no hot water, low pressure, loose, not working)
- Electrical issues (outlet not working, switch not labeled, fixture not installed)
- HVAC issues (not cooling/heating, vent covers missing, thermostat not working)
- Window issues (not opening, screen missing, caulk missing)
- Cleaning issues (debris, overspray, dust, stickers not removed)
- Safety items (exposed wiring, missing GFCI, no CO detectors, handrail missing)

### Step 2: Classify Each Item

**Cosmetic** — Appearance only, doesn't affect function or safety:
- Paint touch-ups, nail holes, caulk gaps, overspray, cleaning

**Functional** — Affects use but not a safety issue:
- Door not latching, window not opening, outlet not working, fixture dripping

**Safety** — Must fix before occupancy:
- Exposed wiring, missing GFCI in wet areas, no CO/smoke detectors, structural issues, trip hazards

### Step 3: Assign Priority

**P1 — Must Fix Before CO/Listing** (safety items, anything inspector will flag)
**P2 — Fix Before Closing** (functional items, cosmetic items buyer will notice)
**P3 — Optional / Nice to Have** (minor cosmetic, preference items)

### Step 4: Assign Contractor Responsibility
Match each item to the trade that created the deficiency:
- Paint contractor → all paint items
- Flooring contractor → all flooring items
- GC / carpenter → doors, trim, drywall holes, hardware
- Plumber → all plumbing fixtures, leaks
- Electrician → all electrical items
- HVAC → heating/cooling, vents
- Cleaning crew → debris, final clean

If no contractors are provided, tag by trade type.

### Step 5: Output Format

**Full Punch List** (owner/PM view):
Table: Item | Room | Category | Priority | Assigned To | Status

**Contractor View** (per-trade):
Filtered list for each trade — only their items.

**Summary**:
- Total items: X
- P1 (Must Fix): X
- P2 (Fix Before Close): X
- P3 (Optional): X
- By contractor: Painter (X), Electrician (X), etc.

## Example Prompt
```
Walkthrough notes from 4521 Maple St:
- Kitchen: two paint drips on cabinet doors, outlet near sink not working, missing caulk under backsplash
- Master bath: toilet runs constantly, GFCI not installed at vanity, shower head drips, missing towel bar
- Bedroom 2: door won't latch, nail hole in wall near window not patched
- Living room: paint overspray on LVP near baseboard, one recessed light not working
- Hallway: baseboard gap at floor transition, missing transition strip between LVP and tile

Contractors: Carlos (paint), Mike (electrical), Dave (plumbing/fixtures), GC is Tom
```

Expected output: ~12-item punch list, 2 P1 safety items (GFCI, running toilet), organized by room and contractor.

## Scripts
- `scripts/punch-list-template.md` — blank punch list template for field use
- `scripts/contractor-assignment-rules.md` — trade-to-deficiency matching reference

## Notes
- If walkthrough notes mention anything that sounds like a code violation, flag it as P1 automatically
- For investor flips: focus on P1 and P2. Don't let perfect be the enemy of done — P3 items are judgment calls.
- Punch list is a communication tool. Keep language clear and specific — "paint touch-up at kitchen cabinet door #3, drip at lower right corner" not "paint looks bad."
- Always ask if there's a warranty/hold-back on contractor payment — punch list items often need to be cleared before final payment release.
