---
name: punch-list-generator
description: Generate punch lists for real estate rehab projects from photos, inspection notes, or a walkthrough description. Use when a rehab is nearing completion and needs a final checklist, when reviewing contractor work quality, or when creating a room-by-room snag list before releasing final payment. Also useful for pre-listing walkthroughs and move-out inspections. Triggers on: punch list, snag list, final walkthrough, contractor checklist, what's left, rehab completion, property inspection list, pre-listing checklist.
---

# Punch List Generator

Create room-by-room punch lists for real estate rehab completion and contractor sign-off.

## Two Modes

**Mode 1: AI-assisted from description / photos**
User describes what they saw on a walkthrough (or provides photos). Generate a punch list from that input.

**Mode 2: Standard template**
User wants a blank punch list to fill out on a walkthrough. Generate a comprehensive room-by-room template.

## Standard Punch List Template

Generate this when user wants a walkthrough guide or no description is provided.

---

```
PUNCH LIST — [Property Address]
Walkthrough Date: ________  Inspector: ________  Contractor: ________

LEGEND: ✅ Complete | ⚠️ Needs Work | ❌ Not Done | N/A

─────────────────────────────────────────────
EXTERIOR
─────────────────────────────────────────────
[ ] Roof — no visible damage, ridgeline straight, all flashing sealed
[ ] Gutters — attached, slope correct, downspouts directed away from foundation
[ ] Siding / paint — no peeling, caulk around all penetrations
[ ] Windows — caulked, screens in, exterior trim painted
[ ] Entry door — weather-stripped, lockset working, threshold sealed
[ ] Garage door — opens/closes, auto-reverse works, keypad programmed
[ ] Driveway / walkway — no cracks, trip hazards addressed
[ ] Landscaping — grading away from foundation, beds cleaned, sod/seed taken

─────────────────────────────────────────────
INTERIOR — ALL ROOMS (repeat per room)
─────────────────────────────────────────────
ROOM: ___________________
[ ] Paint — even coverage, no roller marks, clean edges at trim/ceiling
[ ] Trim & baseboards — caulked, painted, no gaps at floor
[ ] Flooring — no squeaks, no gaps, transitions installed
[ ] Doors — hang level, latch properly, stops installed
[ ] Windows — open/close smoothly, locks work, sills painted
[ ] Outlets & switches — cover plates on, all test live (use outlet tester)
[ ] Light fixtures — installed, all bulbs working
[ ] Ceiling fan — balanced (no wobble), all speeds work, light kit works
[ ] Closet — rod, shelf, light functional

─────────────────────────────────────────────
KITCHEN
─────────────────────────────────────────────
[ ] Cabinets — all doors and drawers aligned, hinges adjusted, soft-close working
[ ] Countertops — no chips, seams tight, caulk at backsplash
[ ] Backsplash — tile level, grout consistent, no lippage
[ ] Sink — no leaks under cabinet, faucet pressure good, garbage disposal works
[ ] Dishwasher — runs full cycle, no leaks, secured to cabinet
[ ] Range/stove — all burners ignite, oven heats, range hood exhausts
[ ] Refrigerator — if included, cools to temp, ice maker works
[ ] Under-cabinet lighting — if installed, all working
[ ] Exhaust fan — ducted to exterior, operates on switch

─────────────────────────────────────────────
BATHROOMS (repeat per bath)
─────────────────────────────────────────────
BATH: ___________________
[ ] Toilet — no rocking, flush strong, no running after 30 sec
[ ] Sink — faucet tight, no drip, P-trap no leak, drain flows
[ ] Shower/tub — faucet works (hot/cold correct), drain flows well
[ ] Tile — grout complete, caulk at tub/shower corners and floor transitions
[ ] Vanity — doors/drawers work, mirror secured
[ ] Exhaust fan — working, ducted to exterior
[ ] GFCIs — test button trips, all outlets on same circuit trip together
[ ] Towel bars / TP holder — anchored in stud or with proper wall anchor
[ ] Caulk — continuous bead at tub/shower surround, no gaps

─────────────────────────────────────────────
MECHANICALS
─────────────────────────────────────────────
[ ] HVAC — system fires up, all vents delivering air, thermostat works
[ ] Filter — new filter installed
[ ] Water heater — set to 120°F, pressure relief valve present
[ ] Electrical panel — all breakers labeled, no double-taps, no open knockouts
[ ] Smoke detectors — one per bedroom, one per floor, test all
[ ] CO detector — installed on each level (required in most states)
[ ] Main water shutoff — accessible, operating
[ ] Hose bibs — no drips, vacuum breakers installed

─────────────────────────────────────────────
FINAL ITEMS
─────────────────────────────────────────────
[ ] All construction debris removed — dumpster emptied
[ ] All windows cleaned inside and out
[ ] All fixtures cleaned (toilets, sinks, tubs, appliances)
[ ] Floors swept and mopped
[ ] All keys, garage codes, lockbox codes provided
[ ] Permit card / CO (Certificate of Occupancy) provided if required
[ ] Final lien waiver from GC and all subs
[ ] Warranty documents — appliances, roof, HVAC
```

## AI-Assisted Mode (from description or photos)

When user provides a walkthrough description or photos:
1. Parse what they observed by room/area
2. Classify each issue: **Cosmetic** (easy fix) / **Functional** (must fix before occupancy) / **Code** (must fix, potential liability)
3. Assign rough fix cost: Low (<$100) / Medium ($100–500) / High ($500+)
4. Output prioritized punch list

Example output:
```
PUNCH LIST — 123 Main St
Generated from: [walkthrough description / photos]
Date: [Date]

PRIORITY ITEMS (Functional / Code — Fix Before Closing Draw)
─────────────────────────────────────────────────────────────
❌ Master bath — shower pan leaking, water in subfloor. HIGH. Est. $800–1,500.
❌ Kitchen — no GFCI protection within 6ft of sink. CODE. Est. $150.
⚠️ HVAC — system not cooling below 78°F. Possible low refrigerant. HIGH. Est. $150–400.

STANDARD ITEMS (Finish Quality)
─────────────────────────────────────────────────────────────
⚠️ Living room — paint lines ragged at crown molding. Touch up required. LOW.
⚠️ Guest bath — toilet rocks slightly. Reset and re-caulk. LOW.
⚠️ Kitchen — cabinet door alignment off on upper left. Adjust hinge. LOW.

FINAL CLEANUP
─────────────────────────────────────────────────────────────
[ ] Construction dust on all window sills
[ ] Debris in backyard — fill dirt pile remaining
[ ] Replace burned-out bulb in basement stairwell

SUMMARY
Total items: [X] | Priority: [X] | Standard: [X] | Cleanup: [X]
Est. cost to complete: $X,XXX–X,XXX
Contractor release: HOLD — [X] items must be resolved before final payment.
```

## Contractor Communication Template (from punch-list)

```
[Contractor Name],

Final walkthrough complete on [address]. Here are your punch list items:

PRIORITY 1 (Need by [date]):
• [item 1]
• [item 2]

PRIORITY 2 (Need by [date]):
• [item 3]

Final payment of $[amount] will be released when items above are complete and reinspected.

Please confirm receipt and your availability.

— [Your name]
```

## Payment Withhold Strategy
- Hold 10-15% of final payment until punch list complete
- For large contracts: Hold the larger of $2,000 or 10%
- Never pay 100% until walkthrough complete and all P1 items resolved
- Use punch list documentation if dispute arises

## Tips
- Walk with photos — document every item so contractor can't dispute it
- Test every single outlet with a plug-in tester (they're $5 at HD)
- Run every faucet and flush every toilet — watch for leaks under cabinets
- Do the walkthrough with natural light and a flashlight — shows paint quality
- Never release retainage until all items signed off and lien waiver in hand
