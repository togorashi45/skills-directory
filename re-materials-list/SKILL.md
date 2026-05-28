---
name: materials-list
description: Generate a detailed materials list from a rehab scope of work with quantities, specifications, and estimated costs. Use when building a rehab budget, ordering materials, or preparing for a Home Depot/Lowe's run.
---

# materials-list

Generate a detailed materials list with quantities, specs, and cost estimates from your rehab scope of work. Organized by category for easy ordering and cost tracking.

## When to Use

- Pre-rehab: Build your full materials budget before starting
- Mid-rehab: Order the next phase's materials
- Contractor check: Verify contractor's materials list against your budget
- Bid comparison: Compare material specs across contractor bids

## Inputs Required

Ask the user for:
1. **Property specs** — sqft, # bedrooms/baths, any unusual features
2. **Scope of work** — what's being replaced/installed
3. **Quality tier** — Budget (C-class), Standard (B-class), or Premium (A-class)
4. **Any specific brands/specs** already decided

## Quality Tier Guide

| Item | Budget (C-class) | Standard (B-class) | Premium (A-class) |
|------|-----------------|-------------------|------------------|
| Flooring | LVP $1.50-2/sqft | LVP $2.50-3.50/sqft | Hardwood/tile $4-8/sqft |
| Cabinets | Stock RTA $800-1,500 | Semi-custom $1,500-3,000 | Custom $3,000+ |
| Countertops | Laminate $15-25/sqft | Quartz/granite $35-55/sqft | Premium quartz $60+/sqft |
| Paint | 1 coat flat $15-20/gal | 2 coat eggshell $25-35/gal | Premium $40-50/gal |
| Fixtures | Builder basic | Mid-grade (Moen, Delta) | High-end (Kohler, Grohe) |
| Lighting | Builder basic | Mid (Home Depot $50-150/fixture) | Designer ($150+/fixture) |
| Hardware | Contractor pack ($1-3/piece) | Mid-grade ($4-8/piece) | Premium ($10+/piece) |

## AI Prompt Template

```
You are a construction estimator. Generate a detailed materials list for this rehab.

PROPERTY: [address, sqft, bed/bath]
SCOPE OF WORK: [full list of work]
QUALITY TIER: [Budget / Standard / Premium]
SPECIAL REQUIREMENTS: [any specific brands or specs]

For each item in the scope, provide:
1. Material description and spec
2. Quantity needed (with formula used — e.g., sqft + 10% waste)
3. Unit of measure
4. Estimated unit cost (current market)
5. Total estimated cost
6. Supplier suggestion (Home Depot / Lowe's / specialty)

Organize by category:
- Flooring
- Paint & Drywall
- Kitchen (cabinets, countertops, fixtures)
- Bathrooms (tile, fixtures, vanity)
- Doors & Hardware
- Lighting
- Plumbing Materials
- Electrical Materials
- HVAC Materials
- Exterior
- Miscellaneous

At the end: Total material cost estimate, plus 10-15% contingency.
```

## Output Format

```
MATERIALS LIST — [Property Address]
Scope: [Brief description] | Quality: [Tier] | Date: [Date]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FLOORING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Item            | Spec              | Qty    | Unit  | Unit $ | Total $
LVP Flooring    | 7mm, waterproof   | 850sqft| sqft  | $2.50  | $2,125
Underlayment    | 3mm foam          | 850sqft| sqft  | $0.35  | $298
Transition strips| T-bar, 36"      | 5      | each  | $12    | $60
Quarter round   | White paint-grade | 220lf  | lf    | $0.85  | $187
Subtotal Flooring: $2,670

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PAINT & DRYWALL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Item            | Spec              | Qty    | Unit  | Unit $ | Total $
Interior paint  | Sherwin-Williams  | 8gal   | gal   | $45    | $360
Primer          | PVA drywall primer| 4gal   | gal   | $25    | $100
Exterior paint  | 100% acrylic      | 4gal   | gal   | $50    | $200
Joint compound  | Pre-mixed, 5gal   | 3      | bucket| $25    | $75
Drywall tape    | Paper, 500ft roll | 2      | roll  | $8     | $16
Subtotal Paint/Drywall: $751

[Continue for all categories...]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
COST SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Flooring:          $2,670
Paint/Drywall:     $751
Kitchen:           $4,200
Bathrooms:         $2,800
Doors/Hardware:    $1,100
Lighting:          $850
Plumbing:          $600
Electrical:        $400
Miscellaneous:     $500
━━━━━━━━━━━━━━━━━━━━
Subtotal:          $13,871
Contingency (12%): $1,665
TOTAL ESTIMATE:    $15,536
```

## Quantity Calculators

### Flooring (LVP/Hardwood)
```
Sqft to order = (Room sqft × 1.10) for straight lay
              = (Room sqft × 1.15) for diagonal lay
Waste factor: add 10-15% for cuts and waste
```

### Paint
```
Coverage: 1 gallon = ~400 sqft (1 coat, smooth walls)
          1 gallon = ~350 sqft (1 coat, textured walls)
Formula: (Wall perimeter × ceiling height) ÷ 350 = gallons per coat
Don't forget: ceilings, trim (add 20%), doors, exterior
```

### Tile
```
Order: sqft needed × 1.10 (10% waste for straight)
       sqft needed × 1.15 (15% waste for diagonal or pattern)
Grout: ~1 lb per 2 sqft (varies by tile size and joint width)
```

### Drywall
```
Sheets needed = (Total wall sqft ÷ 32) × 1.10
Standard sheet = 4×8 = 32 sqft
Mud: 1 bucket (4.5 gal) per 400-500 sqft of drywall
```

## Supplier Notes

- **Home Depot / Lowe's:** Great for paint, drywall, basic flooring, fixtures, hardware
- **Floor & Decor:** Better pricing on tile, LVP, and hardwood
- **Cabinets To Go / RTA Cabinet Store:** Budget cabinets shipped flat-pack
- **BuildDirect:** Bulk flooring and tile pricing
- **Contractor accounts:** Open accounts with local suppliers (Sherwin-Williams, ABC Supply for roofing) for contractor pricing
