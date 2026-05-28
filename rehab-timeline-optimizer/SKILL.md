---
name: rehab-timeline-optimizer
description: Optimize rehab sequencing for fastest completion. Use when planning a renovation project and need to schedule contractors, avoid bottlenecks, and minimize days on market. Outputs a sequenced task list with dependencies and a realistic timeline.
---

# Rehab Timeline Optimizer — Skill #61

Plan your rehab in the right order. The difference between a 45-day flip and a 90-day nightmare is usually sequencing — not contractor speed. This skill maps out the critical path and tells you what to start first.

## What This Skill Does

- Generates a sequenced rehab schedule based on your scope of work
- Identifies the critical path (tasks that delay everything if they slip)
- Flags dependency conflicts (e.g., don't schedule drywall before rough-in passes inspection)
- Estimates total days based on scope and crew size
- Outputs a week-by-week calendar you can hand to your GC

---

## The Standard Rehab Sequence

Most full rehabs follow this order. Skipping steps creates rework.

```
Phase 1 — Demo & Structural (Days 1–5)
  □ Full demo (demoers)
  □ Structural repairs (framing, beams, load-bearing)
  □ Roof / foundation if needed

Phase 2 — Rough-In (Days 6–15)
  □ HVAC rough-in
  □ Plumbing rough-in
  □ Electrical rough-in
  □ Rough-in inspections (CRITICAL — must pass before closing walls)

Phase 3 — Insulation & Drywall (Days 16–22)
  □ Insulation
  □ Drywall hang
  □ Drywall finish (mud, tape, texture)

Phase 4 — Paint (Days 23–27)
  □ Prime all walls
  □ Paint walls, ceilings, trim
  □ Cabinets (if painting vs. replacing)

Phase 5 — Hard Surfaces (Days 28–35)
  □ Flooring (hardwood, LVP, tile)
  □ Tile work (bathrooms, backsplash)
  □ Countertops (measure → fabricate → install = 7–10 days lead time)

Phase 6 — Finish Work (Days 36–42)
  □ Cabinet installation
  □ Trim and doors
  □ Fixtures (lighting, plumbing, hardware)
  □ Appliance installation

Phase 7 — Final (Days 43–47)
  □ Touch-up paint
  □ Deep clean
  □ Final inspections
  □ Punch list
```

**Standard full rehab: 45–60 days (single crew)**
**With overlapping crews: 30–40 days**

---

## Usage

### Generate a Timeline

Tell Marcus your scope:
> "Build a rehab timeline for 123 Main St. Scope: full kitchen, 2 baths, new flooring throughout, paint, HVAC replacement, roof repair. Start date: April 1."

Marcus will output:
- Week-by-week schedule
- Critical path items flagged
- Lead time items to order now (countertops, specialty tile, appliances)
- Estimated completion date

### Check for Conflicts

> "I'm scheduling drywall for April 10 but rough-in inspection is April 12 — is that a problem?"

Marcus will flag the dependency conflict and suggest a corrected sequence.

### Optimize for Speed

> "How do I get this done in 35 days instead of 45?"

Marcus will identify:
- Tasks that can overlap with parallel crews
- Items to pre-order now to avoid delays
- Tasks on the critical path to prioritize

---

## Lead Time Items (Order Early)

These items have long lead times and must be ordered before you think you need them:

| Item | Lead Time |
|------|-----------|
| Granite/quartz countertops | 7–14 days after measure |
| Specialty tile | 5–10 days (if not in stock) |
| Custom cabinets | 3–6 weeks |
| HVAC equipment | 3–7 days |
| Windows | 2–4 weeks (if non-standard) |
| Appliances | 3–14 days (delivery) |

**Rule:** Order countertops the day you demo the kitchen. Measure as soon as cabinets are in.

---

## Critical Path Concepts

The **critical path** = the sequence of tasks where any delay pushes back your finish date.

Typical critical path on a full rehab:
```
Demo → Structural → Rough-In → Rough-In Inspection → Drywall → Paint → Flooring → Trim → Final Inspection
```

Tasks NOT on the critical path (can slip without delaying finish):
- Landscaping
- Exterior paint (if weather cooperates)
- Garage work
- Fencing

---

## Contractor Scheduling Tips

- **Book inspectors early** — inspectors are often 3–5 days out
- **Stagger trades** — HVAC and plumbing rough-in can overlap; electrical usually needs clearance first
- **Flooring goes in AFTER paint** — never before
- **Countertops go in AFTER cabinets** — measure when cabinets are installed, not before

---

## Output Format

When generating a timeline, Marcus outputs:

```
123 Main St — Rehab Timeline
Start: April 1 | Target Completion: May 15 (45 days)

Week 1 (Apr 1–5):   Demo, structural assessment
Week 2 (Apr 8–12):  Rough-in — HVAC, plumbing, electrical
                    ⚠️ ORDER: countertops (measure after cabinets)
Week 3 (Apr 15–19): Rough-in inspection | Insulation | Drywall hang
Week 4 (Apr 22–26): Drywall finish | Paint begins
Week 5 (Apr 29–3):  Flooring | Tile | Cabinet install
Week 6 (May 6–10):  Trim | Fixtures | Appliances
Week 7 (May 13–15): Punch list | Final inspection | Clean

CRITICAL PATH: Rough-In Inspection (Apr 12) — schedule inspector Apr 8
LEAD TIMES: Countertops order by Apr 22 for May 3 install
```
