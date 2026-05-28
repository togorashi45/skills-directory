---
name: rehab-budget-generator
description: Generate detailed rehab budgets for real estate investment properties from a scope of work, photos, or inspection notes. Use when someone needs a rehab cost estimate, renovation budget, fix-and-flip budget, or wants to break down repair costs by category (foundation, roof, electrical, plumbing, HVAC, kitchen, bathrooms, flooring, exterior, landscaping). Outputs itemized line-item budgets with labor, materials, contingency, and totals. Triggers on: rehab budget, renovation estimate, repair costs, fix and flip budget, scope of work cost, what will it cost to fix up, estimate repairs.
---

# Rehab Budget Generator

Generate detailed, itemized rehab budgets for real estate investment properties.

## Inputs to Gather

Ask for any combination of:
- Property address and type (SFR, duplex, MF)
- Scope of work description OR inspection report OR photos
- Target ARV (After Repair Value) — used to sanity-check the budget
- Investor's rehab strategy: light cosmetic, mid-range flip, full gut, luxury finish
- Market: lower-cost rural vs. metro — affects labor rates

If the user provides photos, use vision to assess condition of each room/system.

## Budget Categories

Build line items across these categories:

### Structure & Systems
| Category | Line Items |
|----------|-----------|
| Foundation | Crack repair, pier leveling, drainage |
| Roof | Replace, repair, gutters, flashing |
| Electrical | Panel upgrade, rewire, outlets, fixtures |
| Plumbing | Supply lines, drain lines, water heater |
| HVAC | Replace unit, ductwork, mini-splits |
| Windows | Replace, repair, egress |
| Insulation | Attic, walls, crawlspace |

### Interior
| Category | Line Items |
|----------|-----------|
| Kitchen | Cabinets, countertops, appliances, tile |
| Bathrooms | Vanity, toilet, tub/shower, tile, fixtures |
| Flooring | LVP, carpet, hardwood, tile (per sqft) |
| Drywall | Hang, tape, mud, texture |
| Paint | Interior (per sqft), exterior |
| Doors & Trim | Interior doors, baseboards, casing |
| Lighting & Fans | Fixtures throughout |

### Exterior
| Category | Line Items |
|----------|-----------|
| Siding | Replace, repair, paint |
| Deck/Porch | Build, repair, stain |
| Driveway | Concrete, asphalt, gravel |
| Landscaping | Grade, sod, beds, tree removal |
| Garage | Door, opener, concrete |

### Soft Costs
- Permits (typically 1-2% of hard costs)
- Dumpsters / debris removal
- Contingency (10-15% for unknowns)

## Output Format

Produce a clean budget table:

```
REHAB BUDGET — [Address]
Strategy: [Cosmetic / Mid / Full Gut]
Sq Ft: [X] | Bedrooms: [X] | Bathrooms: [X]

CATEGORY          ITEM                  LABOR     MATERIALS   TOTAL
─────────────────────────────────────────────────────────────────────
Structure         Roof replacement      $3,500    $4,200      $7,700
Electrical        Panel upgrade 200A    $1,800    $1,200      $3,000
...

SUBTOTAL (Hard Costs):                                        $XX,XXX
Permits (1.5%):                                               $X,XXX
Contingency (12%):                                            $X,XXX
─────────────────────────────────────────────────────────────────────
TOTAL BUDGET:                                                 $XX,XXX

ARV Check: Budget = [X]% of ARV (target <15-20% for flips)
```

## Cost Benchmarks (National Averages — adjust ±30% for market)

**Per-sqft costs:**
- Paint interior: $1.50–2.50/sqft
- LVP flooring install: $3–5/sqft installed
- Carpet: $3–4/sqft installed

**System replacements:**
- HVAC (central): $4,000–8,000
- Water heater: $800–1,500
- Roof (asphalt, 2,000sqft): $8,000–15,000
- Electrical panel: $2,000–4,000
- Kitchen gut (mid): $15,000–25,000
- Bathroom remodel (mid): $5,000–10,000

## Key Rules
- Always include 10-15% contingency — rehabs always have surprises
- Flag if budget exceeds 20% of ARV — deal math likely doesn't work
- Separate "needs" (safety/code issues) from "wants" (upgrades for resale)
- Note items that require licensed contractors (electrical, plumbing, HVAC, structural)
- If photos are provided, call out deferred maintenance you can see
