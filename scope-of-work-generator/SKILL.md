---
name: scope-of-work-generator
description: "Generate detailed contractor-ready rehab scope of work from property assessment. Inputs: property type, sqft, beds/baths, condition notes per area. Outputs: line-item SOW with description, quantity, unit cost, total per item, category subtotals, grand total with 10% contingency."
---

# Skill: Scope of Work Generator

## Purpose
Turn a property walkthrough assessment into a complete, contractor-ready scope of work (SOW) with line-item costs, quantities, subtotals by category, and a grand total with 10% contingency. Output is ready to send to contractors for bids or to use for rehab budgeting.

## Inputs

### Property Info
| Field | Description | Example |
|-------|-------------|---------|
| `property_address` | Property address | "4512 Birch St, Dallas TX 75201" |
| `property_type` | SFR / duplex / multifamily | "SFR" |
| `sqft` | Total living area square footage | 1,850 |
| `beds` | Number of bedrooms | 3 |
| `baths` | Number of bathrooms | 2 |
| `stories` | Number of stories | 1 |
| `year_built` | Approximate year built | 1978 |
| `rehab_level` | light / medium / heavy / gut | "medium" |
| `deal_type` | flip / rental / primary / brrrr | "flip" |
| `target_arv` | After repair value target | 285000 |
| `budget_target` | Max rehab budget (optional) | 55000 |
| `notes_general` | Any overall notes from walkthrough | "Vacant 6 months, some vandalism" |

### Condition Notes by Area
For each area, describe current condition and what needs to be done. Use phrases like:
- "good — no work needed"
- "replace / full gut"
- "cosmetic only — paint and clean"
- "[specific issue] — needs [specific fix]"

| Area | Input Field | Example Notes |
|------|-------------|---------------|
| Exterior / Siding | `cond_exterior` | "Vinyl siding — faded, 2 panels cracked. Needs paint and repair." |
| Roof | `cond_roof` | "2015 roof, 2 missing shingles, gutters clogged." |
| Driveway / Concrete | `cond_concrete` | "Cracked driveway, front walkway settling." |
| Landscaping | `cond_landscaping` | "Overgrown, needs full cleanup and sod." |
| Garage | `cond_garage` | "1-car attached, door functional, floor stained." |
| Living / Common Areas | `cond_living` | "Carpet stained and torn, popcorn ceiling, walls need paint." |
| Kitchen | `cond_kitchen` | "Original 1978 cabinets, no dishwasher, counters laminate, needs full gut." |
| Primary Bathroom | `cond_bath_primary` | "Tub/shower combo, tile cracked, vanity original, needs full remodel." |
| Secondary Bath(s) | `cond_bath_secondary` | "Hall bath — cosmetic only, new vanity and fixtures." |
| Bedrooms | `cond_bedrooms` | "All 3 need new flooring and paint." |
| Flooring | `cond_flooring` | "Carpet in bedrooms, vinyl in kitchen, hardwood in living (salvageable)." |
| Interior Paint | `cond_paint` | "Full interior repaint needed, walls scuffed throughout." |
| Electrical | `cond_electrical` | "100-amp panel, Federal Pacific — needs replacement." |
| Plumbing | `cond_plumbing` | "Galvanized supply lines, needs repipe. Water heater 2008." |
| HVAC | `cond_hvac` | "AC unit 2009, furnace 2005 — both functional but aging." |
| Water Heater | `cond_water_heater` | "2008, 40-gallon, needs replacement." |
| Windows / Doors | `cond_windows` | "Single-pane throughout, 3 broken windows, front door needs replacement." |
| Insulation | `cond_insulation` | "Attic insulation thin — add blown-in." |
| Other / Misc | `cond_other` | "Smoke detectors missing, no CO detectors." |

## Process

1. **Collect all inputs.** Ask for any missing condition notes before generating.
2. **Interpret condition notes** to determine specific work items for each area.
3. **Select line items** from the cost library below for each area.
4. **Calculate quantities** based on sqft, unit counts, and condition notes.
5. **Assign unit costs** from the cost reference guide (adjust for local market if indicated).
6. **Total each line item** (quantity × unit cost).
7. **Subtotal each category.**
8. **Calculate grand total** then add 10% contingency.
9. **Format the SOW** using the output template.
10. **Flag any items** that need contractor quotes vs. standard cost estimates.

## Cost Reference Guide

Use these as baseline estimates for the Denver/Dallas/Phoenix/Houston markets. Note if local market adjustment needed.

### EXTERIOR
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Paint exterior (per SF of wall) | SF | $1.50 | $3.00 |
| Vinyl siding repair (per panel) | panel | $75 | $200 |
| Vinyl siding replacement (per SF) | SF | $4 | $8 |
| Power wash exterior | house | $250 | $500 |
| Fascia/soffit repair (per LF) | LF | $8 | $18 |
| Gutters — clean/repair | house | $150 | $400 |
| Gutters — replace (per LF) | LF | $6 | $14 |
| Exterior door replacement | ea | $600 | $1,500 |
| Garage door replacement | ea | $900 | $2,200 |

### ROOF
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Shingle replacement (per SQ=100SF) | SQ | $350 | $600 |
| Full roof replacement (per SQ) | SQ | $400 | $700 |
| Roof repair — minor (patch) | job | $300 | $1,500 |
| Gutters — see exterior | — | — | — |

### CONCRETE / HARDSCAPE
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Driveway replacement (per SF) | SF | $6 | $12 |
| Driveway crack repair | job | $300 | $1,200 |
| Sidewalk/walkway (per SF) | SF | $7 | $14 |
| Patio concrete (per SF) | SF | $6 | $10 |

### LANDSCAPING
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Cleanup / haul debris | job | $500 | $1,500 |
| Sod installation (per SF) | SF | $1.00 | $2.00 |
| Mulch installation (per CY) | CY | $80 | $150 |
| Tree trimming (per tree) | ea | $150 | $400 |
| Tree removal (per tree) | ea | $400 | $1,500 |
| Sprinkler system repair | job | $300 | $1,000 |
| Sprinkler system installation | zone | $300 | $600 |

### FLOORING
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| LVP/LVT installation (per SF) | SF | $3.50 | $6.00 |
| Carpet installation (per SF) | SF | $2.50 | $5.00 |
| Hardwood refinish (per SF) | SF | $3.00 | $6.00 |
| Hardwood replacement (per SF) | SF | $8.00 | $15.00 |
| Tile installation (per SF) | SF | $6.00 | $14.00 |
| Subfloor repair (per SF) | SF | $4.00 | $10.00 |
| Carpet removal/disposal | SF | $0.50 | $1.00 |

### INTERIOR PAINT
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Full interior paint (per SF livable) | SF | $1.50 | $3.00 |
| Ceiling paint only (per SF) | SF | $0.75 | $1.50 |
| Texture/popcorn removal (per SF) | SF | $1.50 | $3.00 |
| Drywall repair (per patch) | ea | $100 | $400 |
| Drywall replacement (per SF) | SF | $3.00 | $6.00 |

### KITCHEN
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Cabinet replacement — stock (per LF) | LF | $150 | $350 |
| Cabinet replacement — semi-custom | LF | $300 | $600 |
| Cabinet repaint/reface (per LF) | LF | $75 | $200 |
| Countertop — laminate (per LF) | LF | $35 | $75 |
| Countertop — quartz (per SF) | SF | $60 | $120 |
| Countertop — granite (per SF) | SF | $50 | $100 |
| Sink + faucet (supply/install) | ea | $400 | $1,000 |
| Dishwasher (supply/install) | ea | $600 | $1,200 |
| Range/oven (supply/install) | ea | $700 | $2,000 |
| Microwave over-range (supply/install) | ea | $300 | $700 |
| Backsplash tile (per SF) | SF | $8 | $20 |
| Kitchen gut/demo | job | $500 | $1,500 |

### BATHROOMS
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Full bath remodel — cosmetic | ea | $3,000 | $6,000 |
| Full bath remodel — full gut | ea | $6,000 | $15,000 |
| Vanity + faucet (supply/install) | ea | $400 | $1,200 |
| Toilet (supply/install) | ea | $300 | $700 |
| Tub replacement (supply/install) | ea | $1,500 | $3,500 |
| Tub/shower tile surround | ea | $1,200 | $3,500 |
| Shower conversion (tub to walk-in) | ea | $3,000 | $8,000 |
| Tile floor (per SF) | SF | $8 | $16 |
| Mirror + light fixture | ea | $200 | $600 |
| Bath demo | ea | $300 | $800 |

### ELECTRICAL
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Panel replacement — 200 amp | ea | $2,000 | $4,500 |
| Panel replacement — 100 amp | ea | $1,500 | $3,000 |
| Circuit addition | ea | $200 | $500 |
| Outlet/switch replacement (per ea) | ea | $100 | $250 |
| GFCI outlets (per ea, supply/install) | ea | $125 | $275 |
| Light fixture (supply/install, ea) | ea | $150 | $400 |
| Ceiling fan (supply/install) | ea | $200 | $500 |
| Smoke/CO detectors (per ea) | ea | $75 | $150 |
| Full rewire (per SF) | SF | $5.00 | $12.00 |

### PLUMBING
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Water heater — 40gal (supply/install) | ea | $900 | $1,800 |
| Water heater — 50gal (supply/install) | ea | $1,100 | $2,200 |
| Full repipe — per SF | SF | $3.00 | $7.00 |
| Sewer line repair | job | $2,500 | $8,000 |
| Sewer line replacement | job | $6,000 | $20,000 |
| Faucet replacement (per ea) | ea | $200 | $500 |
| Drain cleaning | job | $150 | $400 |
| Shut-off valve replacement | ea | $150 | $350 |

### HVAC
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| AC unit — 3 ton (supply/install) | ea | $3,500 | $6,500 |
| AC unit — 4 ton (supply/install) | ea | $4,000 | $7,500 |
| Furnace — 80,000 BTU (supply/install) | ea | $2,200 | $4,500 |
| Furnace — 100,000 BTU (supply/install) | ea | $2,800 | $5,500 |
| Full HVAC system (AC + furnace) | job | $6,000 | $14,000 |
| Ductwork repair | job | $500 | $2,500 |
| Ductwork replacement | job | $2,500 | $8,000 |
| Thermostat (supply/install) | ea | $150 | $400 |
| HVAC service/tune-up | ea | $150 | $300 |

### WINDOWS / DOORS
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Window replacement — standard (ea) | ea | $400 | $900 |
| Window repair — glass only | ea | $150 | $400 |
| Interior door — hollow core (ea) | ea | $200 | $450 |
| Interior door — solid core (ea) | ea | $350 | $700 |
| Exterior door (supply/install) | ea | $600 | $1,500 |
| Door hardware set | ea | $50 | $200 |

### INSULATION
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Attic blown-in insulation (per SF) | SF | $1.00 | $2.50 |
| Crawlspace encapsulation | job | $3,000 | $8,000 |
| Wall insulation (spray foam, per SF) | SF | $1.50 | $3.00 |

### GENERAL / MISC
| Line Item | Unit | Unit Cost (Low) | Unit Cost (High) |
|-----------|------|----------|-----------|
| Dumpster rental (per haul) | ea | $400 | $800 |
| Full demo / junk haul | job | $1,000 | $3,000 |
| Deep clean (per SF) | SF | $0.25 | $0.50 |
| Permits (estimate) | job | $500 | $2,500 |
| General labor / misc repairs | job | $500 | $2,000 |

---

## Output Template

```
SCOPE OF WORK
=========================================
Property:     [PROPERTY_ADDRESS]
Type:         [PROPERTY_TYPE] | [BEDS]BR / [BATHS]BA | [SQFT] SF | Built [YEAR_BUILT]
Rehab Level:  [REHAB_LEVEL]
Deal Type:    [DEAL_TYPE]
Target ARV:   $[TARGET_ARV]
Budget Target: $[BUDGET_TARGET]
Prepared By:  Marcus AI (RE Reset)
Date:         [DATE]
=========================================

NOTE: Unit costs are estimates based on [MARKET] averages. Obtain [X] contractor bids before finalizing budget. Items marked [GET QUOTE] require contractor assessment before pricing.

-----------------------------------------
CATEGORY 1: EXTERIOR
-----------------------------------------
[LINE ITEM #] | [DESCRIPTION]
  Qty: [X] [UNIT]  |  Unit Cost: $[X]  |  Total: $[X]
  Notes: [Any specifics or specs]

[Repeat for each line item]

CATEGORY SUBTOTAL: $[X]
-----------------------------------------

-----------------------------------------
CATEGORY 2: ROOF
-----------------------------------------
[Line items]
CATEGORY SUBTOTAL: $[X]
-----------------------------------------

[...repeat for all applicable categories...]

=========================================
COST SUMMARY
=========================================
Exterior:               $[X]
Roof:                   $[X]
Concrete/Hardscape:     $[X]
Landscaping:            $[X]
Flooring:               $[X]
Interior Paint:         $[X]
Kitchen:                $[X]
Bathrooms:              $[X]
Electrical:             $[X]
Plumbing:               $[X]
HVAC:                   $[X]
Windows/Doors:          $[X]
Insulation:             $[X]
General/Misc:           $[X]
-----------------------------------------
SUBTOTAL:               $[X]
Contingency (10%):      $[X]
-----------------------------------------
GRAND TOTAL:            $[X]
=========================================

NOTES & FLAGS
-----------------------------------------
[List any items that need:
- Contractor quotes before finalizing
- Permit pull required
- Unknown scope pending inspection
- Potential hidden issues to investigate]

SUGGESTED CONTRACTOR SEQUENCE
-----------------------------------------
Phase 1 (Rough Work — do first):
  Demo, structural, foundation, electrical rough, plumbing rough, HVAC rough, insulation, drywall

Phase 2 (Finish Work — do after Phase 1 complete):
  Paint, cabinets, counters, flooring, trim, fixtures, hardware

Phase 3 (Final / Curb Appeal — last):
  Landscaping, exterior touch-up, deep clean, photos
=========================================
```

---

## Examples

### Example 1: Medium Flip — 3/2 SFR, 1,600 SF, 1982
**Condition notes:** Roof 2012 (fair, 2 missing shingles), HVAC — AC replaced 2018, furnace 2005 (functional). Kitchen — outdated cabinets, needs counters/appliances. Baths — cosmetic only. Flooring — carpet throughout, needs LVP. Paint — full repaint. Electrical — 100 amp, functional. Plumbing — good, water heater 2010. Windows — all functional. Landscaping — trim/cleanup only.

**Output:** Line-item SOW estimating $32,000–$48,000 with contingency. Kitchen and flooring are the biggest line items. Flag: furnace age (budget possible replacement in Year 2 for rental OR replace now for flip).

### Example 2: Heavy Flip / Gut — 4/2 SFR, 2,200 SF, 1965
**Condition notes:** Federal Pacific panel (must replace), galvanized pipes (repipe needed), original plaster walls, kitchen and both baths full gut, roof 8 years old (ok), AC 2017, furnace unknown. Full repaint, all new flooring, windows mostly single-pane (replace 8).

**Output:** Line-item SOW estimating $75,000–$110,000 with contingency. Red flags: electrical and plumbing are major line items. Flag: permits will be required for electrical and plumbing work — budget $1,500–$2,500.
