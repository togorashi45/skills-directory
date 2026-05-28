---
name: permit-tracker
description: Track permit applications, inspections, and approvals by property. Use when managing one or more rehab projects that require permits. Logs permit status, inspection dates, and flags overdue or expiring permits.
---

# Permit Tracker — Skill #64

Permits kill timelines when they're not managed. A missed inspection or expired permit can halt your project, require rework, or kill a sale. This skill keeps every permit for every property in one place.

## What This Skill Does

- Logs permit applications by property and type
- Tracks status: Applied → Approved → Active → Inspections → Final → Closed
- Records inspection dates and results
- Flags permits approaching expiration
- Generates a per-property permit summary

---

## Permit Types to Track

| Permit Type | When Required |
|-------------|--------------|
| Building (General) | Structural changes, additions, full remodel |
| Electrical | Panel upgrades, rewiring, new circuits |
| Plumbing | Drain re-routes, water heater replacement, new fixtures |
| HVAC / Mechanical | New system, ductwork changes, gas lines |
| Roofing | Full replacement (most jurisdictions) |
| Demolition | Full gut, structure removal |
| Fence/Structure | Detached structures, fences over 6 ft |

---

## Usage

### Log a New Permit

> "Log a permit for 123 Main St. Type: Electrical. Applied April 2. Permit #: EL-2025-4821. Inspector: City of Lubbock."

Marcus records:
- Property
- Permit type
- Application date
- Permit number
- Jurisdiction / inspector
- Status: Applied

### Update Permit Status

> "Update 123 Main St electrical permit — approved April 5, work starts April 8"

### Log an Inspection

> "Log rough-in inspection for 123 Main St electrical — April 15, PASSED"

### Flag Expiring Permits

> "Any permits about to expire across all active properties?"

Marcus checks all active permits and flags any within 30 days of expiration.

---

## Permit Lifecycle

```
Applied → Approved → Work Active → Inspections → Final Inspection → Permit Closed
```

**Applied:** Submitted to city, waiting for approval  
**Approved:** Permit in hand, can begin permitted work  
**Work Active:** Work underway  
**Inspections:** Rough-in inspections scheduled/completed  
**Final:** Final inspection requested  
**Closed:** Final inspection passed, permit closed out  

---

## Inspection Types (Most Jurisdictions)

### Electrical
1. Rough-In — before closing walls
2. Final — all devices installed, power on

### Plumbing
1. Underground — before slab pour (if applicable)
2. Rough-In — before closing walls
3. Final — all fixtures installed

### HVAC / Mechanical
1. Rough-In — ductwork before drywall
2. Final — system operational

### Building (General)
1. Framing — before insulation/drywall
2. Insulation — before drywall
3. Drywall — after hang, before finish (some jurisdictions)
4. Final — project complete

---

## Permit Log Format

```
PERMIT TRACKER — 123 Main St, Lubbock TX
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ELECTRICAL — Permit #EL-2025-4821
  Status: Work Active
  Applied: Apr 2 | Approved: Apr 5 | Expires: Oct 5
  Inspections:
    □ Rough-In — Scheduled: Apr 15 — PASSED ✓
    □ Final — Not yet scheduled
  Notes: Panel upgrade + rewire bedrooms

PLUMBING — Permit #PL-2025-3192
  Status: Applied
  Applied: Apr 3 | Approved: Pending | Expires: —
  Inspections: Not yet scheduled
  Notes: Drain re-route under slab + water heater replacement

BUILDING — Permit #BL-2025-2847
  Status: Approved
  Applied: Mar 28 | Approved: Apr 1 | Expires: Oct 1
  Inspections:
    □ Framing — Not yet scheduled
    □ Final — Not yet scheduled
  Notes: Full kitchen and 2 bath remodel

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ EXPIRATION ALERTS: None within 30 days
```

---

## Multi-Property Summary

> "Give me a permit status summary for all active properties"

```
PERMIT STATUS — ALL PROPERTIES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

123 Main St     3 permits | 1 passed inspection | 2 pending
456 Oak Ave     1 permit  | Final inspection pending ⚠️
789 Elm Dr      2 permits | Both approved, work active

ACTION NEEDED:
• 456 Oak Ave — Schedule final inspection (permit expires May 15)
• 123 Main St — Schedule plumbing rough-in before closing walls
```

---

## Common Mistakes to Avoid

- **Starting work before permit is in hand** — Jurisdictions can red-tag and stop work
- **Forgetting to call for inspections** — Work passes inspection by being inspected, not by being done
- **Letting permits expire** — Re-application fees + possible re-inspection of completed work
- **Not pulling the permit yourself** — Contractors sometimes pull in their name and disappear; pull in yours when possible
- **Skipping "non-required" permits** — Buyers' lenders and inspectors often flag unpermitted work; it kills deals

---

## Tips

- **Call the city early** — Some jurisdictions have 2–3 week approval backlogs
- **Keep permit posted on-site** — Required by most codes; inspectors look for it
- **Schedule inspections 3–5 days out** — Don't wait until work is done; book while you still have a day or two
- **Get the inspector's card** — Some inspectors prefer a call-ahead, not just the city scheduler
- **Final = done** — Don't list a property until the permit is closed; it shows up in title searches
