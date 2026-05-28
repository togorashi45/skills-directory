---
name: calendar-photo
description: Extract events from a photo of a physical wall calendar and create them on Google Calendar. Use when a user sends a photo of a whiteboard calendar, wall calendar, or any handwritten/printed monthly calendar and wants those events added to their digital calendar. Triggers on calendar photo, snap calendar, read calendar, sync wall calendar.
---

# Calendar Photo → Google Calendar

Extract events from a photo of a physical calendar and create them on Google Calendar via `gog` CLI.

## Workflow

1. **Receive photo** — user sends image of their wall/whiteboard calendar
2. **Extract events with vision** — analyze the image, read all handwritten/printed entries
3. **Apply naming rules** — translate wall shorthand to proper calendar names
4. **Confirm with user** — show extracted events in a table, ask for corrections
5. **Create on Google Calendar** — use `gog calendar create` for each event

## Step 1: Vision Extraction

When analyzing the calendar photo, extract:

- **Month and year** — from the header. If year is missing, infer from current date context
- **Day layout** — which day of the week starts the month, map grid positions to dates
- **Each event** — read every entry on every day cell
- **Marker colors** — note which color is used for each entry

For each event, determine:
- **Date** — from grid position
- **Title** — the text written (will be translated in Step 2)
- **Time** — if a specific time is noted (e.g., "4:30 Tutor" → 4:30 PM). Default to all-day if no time
- **Duration** — default 1 hour for timed events, all-day for untimed
- **Multi-day** — arrows (→) indicate spanning events. Track start and end dates

## Step 2: Apply Naming & Routing Rules

### Name Translation Table (wall → digital)

| Wall Calendar | Digital Calendar Name | Calendar | Notes |
|---------------|----------------------|----------|-------|
| Soccer | Connor- Soccer | Family | Time as written (e.g., 5-6 PM) |
| Tutor / tutoring | Benjamin- Tutor | Family | Usually 4:30 PM, 1hr |
| Wayfinders | Benjamin Wayfinders | Family | All day or as written |
| Clean | Cleaners | Family | All day, every Monday |
| Trash | Trash Day | Family | All day, every Friday |
| NO SCHOOL | No School | Family | All day |
| [Name] Bday [age] | [Name]'s Birthday! | Family | All day |
| Board Mtg | Board Meeting | Family | All day |

- **ALL events go to the Family calendar** regardless of marker color
- Marker colors are for visual organization on the wall only — do not use for routing

### Recurring Events

Trash (Fridays) and Clean (Mondays) repeat every single week. When detected:
- Ask user: "Create as individual events, or set up weekly recurring?"
- If recurring: use `--rrule "RRULE:FREQ=WEEKLY;BYDAY=FR"` (or MO for Clean)
- User may stop writing these on the wall since they never change

### Multi-Day Events

Arrows (→) indicate trips or multi-day events:
- "Steamboat →" on Sat = trip starts Saturday
- Look for "→ home" or "← " on a later day = trip ends
- Create as single all-day event spanning the full range
- If no clear end date, ask user

## Step 3: Confirm with User

Present extracted events grouped by week:

```
📅 January 2026 — 23 events extracted

Week 1 (Jan 1-3):
  Fri 2: Trash Day (all day) → Family

Week 2 (Jan 5-10):
  Mon 5: Cleaners (all day) → Family
  Mon 5: [Name]'s Birthday! (all day) → Family
  Mon 5: Connor- Soccer (5:00-6:00 PM) → Family
  Tue 6: Back to School (all day) → Family
  ...

Create all? Or reply with corrections.
```

## Step 4: Create Events

See `references/gog-commands.md` for full CLI syntax.

### Execution Rules

- Create events one at a time to catch errors
- Use `--no-input --force` flags
- All-day: `--all-day --from=YYYY-MM-DD --to=YYYY-MM-DD`
- Timed: `--from=YYYY-MM-DDTHH:MM:00-07:00 --to=YYYY-MM-DDTHH:MM:00-07:00` (MST = -07:00)
- Multi-day: `--all-day --from=start --to=end`
- Report progress every 5 events
- On error: log, continue, report failures at end

### Calendar ID

ALL events go to the Family calendar:
`c_5f1567741273c7afd12a74a3649b3292c14e613103cec3f06962e013a73228c9@group.calendar.google.com`

## Accuracy Notes (calibrated from 3 months of data)

- Vision detection rate on wall+digital overlap events: high (zero confirmed misreads across 87 events in testing)
- Wall calendar is often MORE complete than digital — not all wall events were ever entered digitally
- Trust the wall calendar as source of truth for times and dates
- Name translation is the main gap — always apply the mapping table above
