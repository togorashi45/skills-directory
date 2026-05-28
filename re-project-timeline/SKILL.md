---
name: project-timeline
description: Generate Gantt-style rehab project timelines from scope of work, crew size, and start date. Sequences trades in the correct order, identifies the critical path, and flags scheduling risks. Use when planning a rehab, estimating completion dates, or coordinating subcontractors.
---

# project-timeline

Generate a Gantt-style rehab project timeline from your scope of work, crew size, and start date. Outputs a sequenced trade schedule with durations, dependencies, critical path, and milestone dates.

## Inputs Required

Ask the user for:
1. **Property address** (for context)
2. **Scope of work** — what trades/tasks are needed (paste list or describe)
3. **Start date** — when work begins
4. **Crew size** — how many workers per trade (helps estimate durations)
5. **Working days per week** (default: 5)

## Trade Sequencing Logic

Standard rehab trade order (critical path follows this sequence):

```
Phase 1 — Demo & Structural
  Demo / Gut → Structural Repairs → Foundation Work

Phase 2 — Rough-In (must complete before drywall)
  Rough Plumbing → Rough Electrical → HVAC Rough-In → Insulation

Phase 3 — Drywall
  Drywall Hang → Drywall Mud/Tape/Finish → Prime

Phase 4 — Finishes (can partially overlap)
  Paint → Cabinets/Millwork → Flooring → Tile
  Trim / Doors / Hardware

Phase 5 — Mechanical Finish (after walls closed)
  Plumbing Trim-Out → Electrical Trim-Out → HVAC Trim-Out

Phase 6 — Final
  Fixtures (light, plumbing) → Appliances → Touch-Up Paint
  Landscaping / Exterior (can overlap Phase 4-5)
  Final Clean → Punch List Walk → Photos
```

## Duration Estimates by Crew Size

| Task | 1-2 Workers | 3-4 Workers |
|------|-------------|-------------|
| Demo (full gut) | 3-5 days | 1-3 days |
| Structural repairs | 3-7 days | 2-5 days |
| Rough plumbing | 3-5 days | 2-3 days |
| Rough electrical | 3-5 days | 2-3 days |
| HVAC rough | 2-4 days | 1-3 days |
| Insulation | 1-2 days | 1 day |
| Drywall hang | 3-5 days | 2-3 days |
| Drywall finish (mud/tape/sand) | 5-7 days | 4-5 days |
| Prime + Paint | 3-5 days | 2-3 days |
| Cabinets | 2-4 days | 1-2 days |
| Flooring (LVP/hardwood) | 3-5 days | 2-3 days |
| Tile (kitchen/bath) | 3-5 days | 2-4 days |
| Trim/doors/hardware | 2-4 days | 1-3 days |
| Plumbing trim-out | 1-2 days | 1 day |
| Electrical trim-out | 1-2 days | 1 day |
| HVAC trim-out | 1-2 days | 1 day |
| Fixtures + appliances | 1-2 days | 1 day |
| Final clean | 1-2 days | 1 day |
| Punch list | 2-3 days | 1-2 days |

## AI Prompt Template

Use this prompt to generate the timeline:

```
You are a rehab project manager. Generate a detailed Gantt-style project timeline.

PROPERTY: [address]
SCOPE OF WORK: [list all tasks/trades]
START DATE: [date]
CREW SIZE: [# per trade]
WORKING DAYS/WEEK: [5]

Instructions:
1. Sequence all tasks in the correct trade order (demo → rough-in → drywall → finishes → trim-out → final)
2. Assign realistic durations based on crew size
3. Note dependencies (what must finish before next starts)
4. Identify the critical path (longest sequence)
5. Flag any scheduling risks (long lead materials, permit waits, etc.)
6. Calculate estimated completion date
7. Output as a numbered list with: Task | Start Day | Duration | End Day | Depends On

Format output as a table, then summarize:
- Total project days
- Estimated completion date
- Critical path tasks
- 3 biggest scheduling risks
```

## Output Format

```
PROJECT TIMELINE — [Address]
Start Date: [Date] | Crew: [Size] | Working Days/Week: [#]

PHASE 1 — DEMO & STRUCTURAL
Task                    | Start   | Days | End     | Depends On
Demo / Gut              | Day 1   | 3    | Day 3   | —
Structural Repairs      | Day 4   | 5    | Day 8   | Demo

PHASE 2 — ROUGH-IN
Rough Plumbing          | Day 9   | 3    | Day 11  | Structural
Rough Electrical        | Day 9   | 3    | Day 11  | Structural
HVAC Rough              | Day 9   | 2    | Day 10  | Structural
Insulation              | Day 12  | 1    | Day 12  | Rough-in complete

[Continue for all phases...]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SUMMARY
Total Calendar Days: [X]
Estimated Completion: [Date]
Critical Path: Demo → Structural → Rough-In → Drywall Finish → Paint → Floors
Scheduling Risks:
  1. [Risk 1 — e.g., permit approval delay]
  2. [Risk 2 — e.g., cabinet lead time 3-4 weeks]
  3. [Risk 3 — e.g., drywall mud requires 3 dry coats minimum]
```

## Python Script — Timeline Calculator

Save as `scripts/timeline_calc.py` and run locally:

```python
#!/usr/bin/env python3
"""
Project Timeline Calculator
Usage: python3 timeline_calc.py
"""
from datetime import date, timedelta

def add_working_days(start, days, days_per_week=5):
    """Add working days to a date, skipping weekends."""
    current = start
    added = 0
    while added < days:
        current += timedelta(days=1)
        if current.weekday() < days_per_week:
            added += 1
    return current

DEFAULT_SCHEDULE = [
    # (task, phase, duration_days, depends_on_index)
    ("Demo / Gut", "Demo & Structural", 3, []),
    ("Structural Repairs", "Demo & Structural", 5, [0]),
    ("Rough Plumbing", "Rough-In", 3, [1]),
    ("Rough Electrical", "Rough-In", 3, [1]),
    ("HVAC Rough-In", "Rough-In", 2, [1]),
    ("Insulation", "Rough-In", 1, [2, 3, 4]),
    ("Drywall Hang", "Drywall", 3, [5]),
    ("Drywall Mud/Tape/Finish", "Drywall", 6, [6]),
    ("Prime", "Drywall", 1, [7]),
    ("Paint", "Finishes", 4, [8]),
    ("Cabinets", "Finishes", 2, [8]),
    ("Flooring", "Finishes", 4, [9]),
    ("Tile", "Finishes", 4, [9]),
    ("Trim / Doors / Hardware", "Finishes", 3, [11, 12]),
    ("Plumbing Trim-Out", "Mechanical Finish", 1, [13]),
    ("Electrical Trim-Out", "Mechanical Finish", 1, [13]),
    ("HVAC Trim-Out", "Mechanical Finish", 1, [13]),
    ("Fixtures + Appliances", "Final", 2, [14, 15, 16]),
    ("Final Clean", "Final", 1, [17]),
    ("Punch List", "Final", 2, [18]),
]

def build_timeline(start_date, schedule=DEFAULT_SCHEDULE, days_per_week=5):
    ends = {}
    results = []
    for i, (task, phase, duration, deps) in enumerate(schedule):
        if deps:
            start = max(ends[d] for d in deps)
        else:
            start = start_date
        end = add_working_days(start, duration, days_per_week)
        ends[i] = end
        results.append({
            "task": task, "phase": phase,
            "start": start, "end": end, "duration": duration
        })
    return results

if __name__ == "__main__":
    start = date(2026, 3, 25)
    timeline = build_timeline(start)
    current_phase = ""
    for item in timeline:
        if item["phase"] != current_phase:
            current_phase = item["phase"]
            print(f"\n── {current_phase} ──")
        print(f"  {item['task']:<30} {item['start'].strftime('%b %d')} → {item['end'].strftime('%b %d')} ({item['duration']}d)")
    print(f"\n✅ Estimated Completion: {timeline[-1]['end'].strftime('%B %d, %Y')}")
```

## Usage Notes

- **Long lead items to flag:** Cabinets (2-4 week lead), windows (2-6 weeks), specialty fixtures
- **Permit wait times:** Add 5-15 days if permits required (varies by jurisdiction)
- **Weather buffer:** Add 5-10% for outdoor/roofing work
- **Always confirm** drywall mud dry time — cold weather extends this significantly
