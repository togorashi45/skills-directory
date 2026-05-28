---
name: material-cost-estimator
description: Estimate material costs for real estate rehab and renovation projects. Use when someone needs to price out materials for a flip, rental rehab, or new construction — including flooring, cabinets, countertops, paint, drywall, roofing, windows, plumbing fixtures, electrical supplies, HVAC equipment, and exterior materials. Triggers on: material cost, material estimate, how much does flooring cost, price out materials, supply cost, Home Depot estimate, Lowe's quote, material takeoff, rehab materials.
---

# Material Cost Estimator

Estimate material costs for real estate rehab and renovation projects.

## How to Use This Skill

1. User provides property specs (sqft, rooms, scope)
2. Ask about finish level: Budget / Mid-range / Premium
3. Estimate quantities and price at current market rates
4. Output itemized material list with costs

## Finish Level Guidance

| Level | Description | Target ARV Use |
|-------|-------------|----------------|
| **Budget** | Builder grade, functional, nothing fancy | Rentals, wholesale, low ARV |
| **Mid-range** | Flip grade — LVP floors, quartz or granite, updated fixtures | Most fix-and-flips |
| **Premium** | Designer finishes, custom cabinets, high-end appliances | Luxury flips, high ARV markets |

## Material Pricing Reference

*National averages. Adjust ±30% for market. Prices exclude installation/labor.*

### Flooring (per sqft, material only)
| Type | Budget | Mid | Premium |
|------|--------|-----|---------|
| LVP (luxury vinyl plank) | $1.50–2.50 | $2.50–4.00 | $4–6 |
| Carpet (bedroom) | $1–1.50 | $1.50–2.50 | $3–5 |
| Ceramic tile | $1–2 | $2–4 | $4–8 |
| Engineered hardwood | $3–5 | $5–8 | $8–15 |
| Underlayment | $0.25–0.50/sqft across all types |

### Kitchen Materials
| Item | Budget | Mid | Premium |
|------|--------|-----|---------|
| Cabinets (10x10 kitchen) | $800–1,500 | $2,000–4,000 | $6,000–15,000 |
| Countertops (laminate/granite/quartz) | $20/sqft | $45–60/sqft | $80–150/sqft |
| Tile backsplash | $1–3/sqft | $3–6/sqft | $6–15/sqft |
| Appliance package (range/fridge/DW) | $1,200–1,800 | $2,500–4,000 | $5,000–10,000 |
| Sink + faucet | $150–250 | $300–500 | $600–1,500 |

### Bathroom Materials
| Item | Budget | Mid | Premium |
|------|--------|-----|---------|
| Vanity (single) | $150–300 | $350–600 | $800–2,000 |
| Toilet | $100–150 | $200–350 | $400–800 |
| Tub/shower surround | $200–400 | $500–900 | $1,500–4,000 |
| Tile (floor + walls) | $1–2/sqft | $3–6/sqft | $6–15/sqft |
| Faucet/shower fixtures | $80–150 | $200–400 | $500–1,500 |

### Walls, Paint & Drywall
| Item | Reference | Price |
|------|-----------|-------|
| Drywall (4x8 sheet) | ~32sqft | $12–18/sheet |
| Joint compound (5-gal) | ~200sqft | $18–25 |
| Paint — interior (gal) | ~400sqft | $25–60/gal |
| Paint — exterior (gal) | ~300sqft | $30–70/gal |

### Windows & Doors
| Item | Budget | Mid | Premium |
|------|--------|-----|---------|
| Window (double-hung, standard) | $150–250 ea | $300–500 ea | $600–1,200 ea |
| Exterior door (pre-hung) | $200–400 ea | $500–900 ea | $1,200–3,000 ea |
| Interior door (pre-hung) | $80–120 ea | $150–250 ea | $300–600 ea |

### Roofing
| Item | Price |
|------|-------|
| Architectural shingles (per square = 100sqft) | $80–150/square |
| Underlayment | $20–35/roll (4 squares) |
| Ice & water shield | $50–80/roll (2 squares) |
| Roofing nails, flashing, ridge cap | ~$200–400 for standard house |

### HVAC & Mechanical
| Item | Price Range |
|------|-------------|
| Central AC + furnace (2.5 ton) | $1,500–3,000 (equipment) |
| Mini-split (12k BTU) | $700–1,500 (equipment) |
| Water heater (40 gal electric) | $350–500 |
| Water heater (40 gal gas) | $500–700 |
| Bathroom exhaust fan | $25–80 ea |

### Electrical & Plumbing Supplies
| Item | Price |
|------|-------|
| Outlet/switch (per device) | $2–5 each |
| LED light fixture (basic) | $20–60 ea |
| Ceiling fan | $60–200 ea |
| Recessed light (LED, 6") | $15–40 ea |
| PVC pipe (10 ft) | $5–15 |
| SharkBite fittings | $5–15 ea |

## Material Takeoff Calculator

When given room dimensions, calculate quantities:

**Flooring:** Length × Width × 1.10 (10% waste factor)
**Paint:** (Perimeter × Wall Height) / 400 per gallon + (Ceiling sqft / 400)
**Drywall:** Wall area ÷ 32 sqft per sheet (round up)
**Tile:** Area × 1.15 (15% waste for cuts)

## Output Format

```
MATERIAL ESTIMATE — [Property] — [Finish: Mid-range]

Item                  Qty        Unit Cost    Total
─────────────────────────────────────────────────────
LVP Flooring          1,200 sqft  $3.00/sqft   $3,600
Underlayment          1,200 sqft  $0.35/sqft   $420
Kitchen cabinets      1 set       $2,800       $2,800
Quartz countertops    28 sqft     $55/sqft     $1,540
...
─────────────────────────────────────────────────────
TOTAL MATERIALS:                               $XX,XXX

Note: Add 15-20% for local price variation and delivery.
Prices current as of [Month Year] — verify at HD/Lowes before finalizing.
```

## Pro Tips
- Get quotes at **Home Depot Pro Desk** and **Lowe's Pro** for 5-10% discount on large jobs
- Buy flooring, paint, and cabinets in full project quantities to avoid dye lot mismatches
- Budget 10-15% above material estimate for overage, damage, and surprises
- Compare **BuildZoom** and **Material Bank** for contractor pricing on specialty items
