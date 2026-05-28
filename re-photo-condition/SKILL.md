---
name: re-photo-condition
description: Analyze real estate listing photos using vision to estimate property condition grade (A/B/C/D), identify visible rehab needs, and produce a rough budget estimate. No physical inspection needed. Use when pre-screening deals from MLS, Zillow, or driving-for-dollars photos. Triggers on: analyze these photos, what condition is this property in, estimate rehab from photos, photo condition check, rough rehab from listing photos, condition grade, photo analysis.
---

# Photo Condition Estimator — Skill #18

## Description
Analyze listing photos (MLS, Zillow, driving-for-dollars snaps) using Claude Vision to estimate property condition grade, identify visible rehab needs, and produce a rough budget estimate. No inspection required — just photos.

**Use when:** You want a fast condition read before scheduling a showing, or to pre-screen deals at scale.

**Triggers on:** "analyze these photos," "what condition is this property in," "estimate rehab from photos," "photo condition check," "rough rehab from listing photos"

## Inputs
- Photos (upload directly, or provide URLs/MLS links)
- Property type and approximate square footage (if known)
- Target exit strategy (flip / rental / wholesale)

## Outputs
1. **Condition Grade** (A/B/C/D scale with description)
2. **Visible Issues List** — what's identifiable from photos
3. **Rough Rehab Estimate** — range based on condition grade
4. **Go/No-Go Recommendation** — based on typical deal math
5. **What You Can't See** — important caveat list

## Condition Grade Scale

| Grade | Description | Typical Rehab |
|-------|-------------|---------------|
| **A — Move-In Ready** | Updated kitchen/baths, fresh paint, good mechanicals. No visible issues. | $0–$10K |
| **B — Cosmetic** | Dated but functional. Needs paint, flooring, fixtures, minor updates. | $10K–$35K |
| **C — Moderate** | Deferred maintenance visible. Some systems likely need work. Multiple rooms need updating. | $35K–$75K |
| **D — Heavy Rehab** | Major systems likely at end of life. Structural questions. Extensive updating needed throughout. | $75K–$150K+ |

## Steps

### Step 1 — Collect Photos
Request photos if not provided. Aim for:
- **Exterior:** front, back, all sides, roof visible if possible
- **Interior:** every room, kitchen, all bathrooms, basement/crawl space
- **Mechanicals:** HVAC unit, water heater, electrical panel (if visible)

If only partial photos are available, note gaps in the output.

### Step 2 — Vision Analysis
Use Claude Vision to analyze each photo. Look for:

**Exterior signals:**
- Roof condition (missing shingles, sagging, moss/algae)
- Siding condition (rot, damage, paint peeling)
- Windows (fogged, cracked, original wood = old)
- Foundation visible cracks or displacement
- Landscaping/drainage (grading toward house = red flag)
- Gutters (missing, damaged, disconnected downspouts)
- Driveway/walkway condition

**Kitchen signals:**
- Cabinet condition (doors, hardware, water damage at base)
- Counter material (laminate = dated, granite/quartz = updated)
- Appliance age (black/bisque = old; stainless = newer)
- Flooring type and condition
- Ceiling/soffit evidence of water damage

**Bathroom signals:**
- Tile condition (cracked, missing grout, outdated style)
- Vanity/fixture age
- Tub/shower condition (caulk, grout, surface condition)
- Evidence of water damage (discoloration, swelling)

**General interior signals:**
- Paint condition (stains, cracks, nicotine yellow = heavy smoker)
- Flooring type and visible wear/damage
- Ceiling condition (water stains = active or past leak)
- Windows (style indicates age; fogged = seal failure)
- Lighting fixtures (brass/oak = 1990s; updated = newer)
- Carpet (worn/stained = replace; patterned = old)

**Mechanical clues:**
- HVAC unit visible: check age if nameplate visible (ask user to zoom)
- Water heater: look for age tag (lifespan 8–12 years)
- Electrical panel: look for brand (Zinsco/Federal Pacific = red flag)

### Step 3 — Grade & Estimate

Based on what's visible, assign condition grade using the scale above.

**Estimation Logic by Grade:**

**A — Move-In Ready ($0–$10K)**
- Deep clean: $500–$1,500
- Minor touch-ups: $2,000–$5,000
- Appliance updates if needed: $2,000–$4,000

**B — Cosmetic ($10K–$35K)**
- Interior paint: $3,000–$6,000
- Flooring: $5,000–$12,000
- Kitchen refresh (paint cabinets, new counters, hardware): $5,000–$15,000
- Bathroom refresh: $3,000–$8,000
- Landscaping/curb appeal: $1,000–$3,000

**C — Moderate ($35K–$75K)**
- All of Grade B, plus:
- HVAC replacement (likely): $5,000–$10,000
- Roof repair or partial replacement: $3,000–$12,000
- Plumbing repairs: $2,000–$8,000
- Electrical updates: $2,000–$5,000
- Bathroom full remodel: $8,000–$15,000
- Kitchen remodel: $10,000–$25,000

**D — Heavy Rehab ($75K–$150K+)**
- All of Grade C, plus:
- Full roof replacement
- Possible full replumb/rewire
- Structural repairs
- Foundation work
- Full kitchen gut
- All bathrooms
- Possibly windows/siding

### Step 4 — Format Output

```
PHOTO CONDITION ANALYSIS — [Property Address or "Unnamed Property"]
Photos Analyzed: [#]
Date: [Today's Date]

══════════════════════════════════
CONDITION GRADE: [A / B / C / D]
[Grade Description]
══════════════════════════════════

VISIBLE ISSUES IDENTIFIED:
Exterior:
• [Finding 1]
• [Finding 2]

Kitchen:
• [Finding 1]

Bathrooms:
• [Finding 1]

General Interior:
• [Finding 1]

Mechanicals (if visible):
• [Finding 1]

WHAT YOU CAN'T SEE FROM PHOTOS:
⚠️ Foundation condition (need walkthrough)
⚠️ Electrical panel (get inspector)
⚠️ Roof age/remaining life
⚠️ Plumbing material and condition
⚠️ Moisture/mold behind walls
⚠️ Crawl space / basement (if not shown)
[Add any property-specific unknowns]

══════════════════════════════════
ROUGH REHAB ESTIMATE
══════════════════════════════════
Based on visible condition:
Conservative: $[X]
Aggressive: $[X]
(+10–15% contingency recommended)

NOTE: Photos show [X]% of the property. 
Inspection strongly recommended before locking in numbers.

══════════════════════════════════
GO / NO-GO SIGNAL
══════════════════════════════════
At current ask price of $[X] (if provided):
ARV assumption: $[X] (if provided)
Implied MAO at 70% rule: $[X]
Rehab estimate: $[X]–$[X]
Cushion: $[X] / [%]

→ [GREEN: Looks worth pursuing | YELLOW: Narrow — verify before offering | RED: Math doesn't work at ask]
```

### Step 5 — Follow-Up
Ask if they want to:
- Feed this into **Quick Underwrite (#19)** for full deal math
- Schedule an inspection (suggest 3rd party)
- Generate a comp pull to validate ARV assumption

## Example Prompts

**Basic photo drop:**
> "Here are the Zillow photos for 123 Main St. What condition is it in and rough rehab estimate?"

**With deal context:**
> "Analyzing photos for a flip target. Seller wants $180K, ARV is around $265K. Photos attached. Does this pencil?"

**Quick screen:**
> "I'm driving for dollars and snapped these. Is it worth stopping to door knock?"

## Scripts

### condition-score-rubric.md
Quick scoring sheet (0–10 per category, average = overall grade):

| Category | Score (0–10) | Notes |
|----------|-------------|-------|
| Roof | | |
| Exterior/Siding | | |
| Windows/Doors | | |
| Kitchen | | |
| Bathrooms | | |
| Flooring | | |
| Paint/Walls | | |
| Mechanicals (visible) | | |
| Curb Appeal | | |

**Score Key:**
- 8–10: Grade A
- 6–7: Grade B
- 4–5: Grade C
- 0–3: Grade D

### photo-input-handler.md
If user pastes Zillow/Redfin URL:
1. Attempt to fetch page and extract photo URLs
2. If blocked, ask user to download and upload photos directly
3. Maximum useful photos: 20–30 (cover all rooms)
4. If < 5 photos: flag as "limited data — estimate confidence: LOW"

## Integration
- Pairs with: **Inspection Scope Converter (#17)** — use after inspection for more precise numbers
- Feeds into: **Quick Underwrite (#19)** — use condition grade to set rehab estimate
- Pairs with: **ARV Drift Alert (#16)** — monitor if condition affects resale assumptions

## Confidence Levels
Always state confidence based on photo count:
- **HIGH:** 15+ photos covering all rooms + exterior
- **MEDIUM:** 8–14 photos, most areas covered
- **LOW:** < 8 photos or major areas missing (no bathrooms, no exterior, etc.)

## Important Disclaimer
Photos are a screening tool only. They reveal surface conditions but hide:
- Structural issues
- Electrical panel problems
- Plumbing material/condition
- Moisture/mold
- Roof life remaining
- Foundation details

Always get a professional inspection before finalizing offer price.
