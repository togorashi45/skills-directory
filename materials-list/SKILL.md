# Skill: Materials List Generator (#55)

## Description
Generates a detailed materials list from a Scope of Work with quantities, specifications, and cost estimates. Outputs a ready-to-use purchasing list that can be taken to Lowe's, Home Depot, or sent to suppliers for pricing.

## Inputs
- **Scope of Work** (required): All work items in the rehab
- **Property Specs** (required): Square footage, number of beds/baths, room dimensions if known
- **Finish Level** (required): Budget / Mid-grade / Premium
- **Existing Condition Notes** (optional): What's staying vs. being replaced
- **Preferred Suppliers** (optional): Lowe's / Home Depot / local supplier / online

## Outputs
- Room-by-room materials list with quantities and specs
- Category-level cost estimate (flooring, paint, cabinets, fixtures, etc.)
- Total estimated materials cost
- Spec notes per item (e.g., "LVP 6mm wear layer, 7-inch plank, click-lock")
- Lowe's/Home Depot product suggestions where applicable
- Items requiring lead time (cabinets, special-order tile, HVAC equipment)

## Steps

### Step 1: Parse SOW into Material Categories
Organize all work into these purchasing categories:

1. **Demo & Disposal** (dumpster, PPE, disposal fees — not materials per se, but budget line)
2. **Framing & Structural** (lumber, hardware, LVL beams if applicable)
3. **Plumbing** (pipe, fittings, water heater, fixtures)
4. **Electrical** (wire, panel, breakers, outlets, switches, fixtures)
5. **HVAC** (equipment, ductwork, vents, thermostats)
6. **Insulation** (batts, spray foam, vapor barrier)
7. **Drywall** (sheets, mud, tape, corner bead, screws)
8. **Paint** (primer, wall paint, trim paint — gallons by room)
9. **Flooring** (LVP, tile, carpet, underlayment, transitions)
10. **Cabinets & Counters** (cabinet boxes, doors, hardware, countertop material)
11. **Plumbing Fixtures** (sinks, faucets, tubs, showers, toilets)
12. **Electrical Fixtures** (light fixtures, ceiling fans, outlets, switches)
13. **Doors & Windows** (interior doors, exterior, hardware)
14. **Trim & Millwork** (baseboard, door casing, window sill, crown)
15. **Tile & Backsplash** (bathroom tile, kitchen backsplash, floor tile)
16. **Exterior** (siding, paint, landscaping, concrete)

### Step 2: Calculate Quantities
Use these standard formulas:

**Flooring:**
- Measure sqft of each room, add 10% waste factor for LVP/hardwood, 15% for tile (diagonal cuts)
- Carpet: measure sqft, add 10%, round up to nearest roll width (12 ft standard)

**Paint:**
- Wall paint: (perimeter × ceiling height) ÷ 350 = gallons needed × 2 coats
- Ceiling: (room sqft ÷ 400) × 2 coats
- Trim: 1 quart per room for baseboards, 1 gallon per 150 LF of trim

**Drywall:**
- (Wall sqft + ceiling sqft) ÷ 32 (4×8 sheet) = sheets needed + 10% waste
- Mud: 1 bucket per 20 sheets
- Tape: 1 roll per 100 LF seam

**Cabinets:**
- Linear footage of upper and lower runs
- Count: base cabinets, upper cabinets, pantry, island if applicable
- Hardware: 2 pulls per door, 1 per drawer

**Tile (bathroom):**
- Wall tile: (perimeter of shower/tub surround × height) ÷ sqft per box + 15% waste
- Floor tile: room sqft + 15% waste

### Step 3: Apply Finish-Level Specs

**Budget Finish** (investor-grade, tenant-proof):
- LVP: 5mm, $1.50–$2.50/sqft
- Paint: Sherwin-Williams SuperPaint or similar, flat walls / eggshell baths
- Cabinets: Stock cabinets (white shaker), RTA or Lowe's/HD
- Counters: Laminate or builder-grade quartz
- Fixtures: Builder-grade (Moen Adler, Kingston Brass)

**Mid-Grade Finish** (flip, retail buyer):
- LVP: 6mm, $2.50–$3.50/sqft, wider plank
- Paint: SW Duration or Emerald, eggshell throughout
- Cabinets: Semi-custom shaker, soft-close
- Counters: Quartz (white/gray), 2cm
- Fixtures: Mid-grade (Delta Trinsic, Moen Brantford)

**Premium Finish** (luxury flip, custom build):
- Hardwood or premium LVP 8mm+, $4–$8/sqft
- Paint: SW Emerald or Benjamin Moore Aura
- Cabinets: Custom or semi-custom with inset doors
- Counters: Thick quartz (3cm) or natural stone
- Fixtures: High-end (Kohler, Grohe, Moen Align)

### Step 4: Flag Long Lead Items
Mark any item needing 2+ weeks lead time:
- Custom cabinets: 4–8 weeks
- Special-order tile: 2–4 weeks
- HVAC equipment (supply chain): 1–4 weeks
- Windows (non-standard sizes): 2–6 weeks
- Appliances (specific models): 1–3 weeks

### Step 5: Output Format
Present as:
- Materials list table: Category | Item | Spec | Quantity | Unit | Est. Unit Cost | Est. Total
- Room-by-room summary
- Total estimated materials cost
- Lead time flags
- Ordering priority list (order these first)
- Shopping list version (simplified, for HD/Lowe's run)

## Example Prompt
```
SOW: Replace all flooring (1,400 sqft LVP), paint entire interior (3/2 SFR), replace kitchen cabinets (12 LF upper, 15 LF lower), new countertops, replace all bathroom fixtures (2 baths), replace all interior doors (8 doors).
Finish level: Mid-grade (flip, targeting $250K ARV)
Property: 3/2 SFR, 1,400 sqft, 8ft ceilings
```

## Notes
- Always flag when quantities require room-by-room measurements to be accurate
- Pricing is estimate-level — always get actual supplier quotes for budgets over $30K
- For Matt Hoover's flips: default to mid-grade finish unless he specifies otherwise
- Track material costs separately from labor — this skill covers materials only
