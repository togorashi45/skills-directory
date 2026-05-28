---
name: calendar-optimizer
description: Analyze and optimize Jake McKinney's Google Calendar (jake@rspur.com) for deep work blocks, showing/travel time, and scheduling conflicts. Audits the current week or a target period, identifies fragmented time, suggests restructuring, and can create properly configured calendar events. Use when Jake wants to optimize his schedule, find time for deep work, reorganize his week, check for scheduling conflicts, or add buffer time between calls. Triggers on: optimize my calendar, find time for deep work, restructure my week, schedule audit, add buffer time, calendar review, when should I schedule X, find me time for X.
---

# Calendar Optimizer (#109)

Audit Jake's calendar, identify scheduling problems, and propose a better structure. Time is the most valuable asset — protect it.

## Common Problems to Detect and Fix

| Problem | Fix |
|---|---|
| Back-to-back calls | Add 15-min buffer after each |
| Fragmented mornings | Block 9-11am for deep work |
| Calls during showing time | Flag conflicts with property visits |
| No lunch/break block | Recommend 30-min midday block |
| Calendly not blocked | Ensure events have `--transparency opaque` |
| Same-day meeting pile-ups | Suggest moving lower-priority meetings |

## Execution

### Step 1: Pull Calendar
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog calendar list --from [START_DATE] --to [END_DATE] --no-input
```
Default: current week (Monday-Friday).

### Step 2: Analyze Schedule
For each day, map out:
- Total meeting/call time (hours)
- Longest uninterrupted block (ideal: 90+ min for deep work)
- Back-to-back meetings (no gap between events)
- Early morning and late evening commitments
- Days with >4 hours of meetings (high-tax days)

### Step 3: Output Analysis

```
📅 CALENDAR AUDIT — [Week of Date]

[Day]:
  • [Time] [Event] → [flag if issue]
  • [Time] [Event]
  🕳️ Longest free block: [X hours]
  ⚠️ Issues: [back-to-back calls, no deep work window, etc.]

SUMMARY:
• Total meeting hours: [X]
• Days with >4h meetings: [list]
• Deep work opportunities: [Day/time slots]

💡 RECOMMENDATIONS:
1. [Specific suggestion with day/time]
2. [...]
```

### Step 4: Apply Changes (When Requested)

If Jake says "do it" or "make those changes":

**Add deep work block:**
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog calendar create \
  --title "Deep Work" \
  --start "[DATE]T09:00:00" \
  --end "[DATE]T11:00:00" \
  --transparency opaque \
  --no-input
```

**Add buffer between calls:**
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog calendar create \
  --title "Buffer / Wrap-Up" \
  --start "[end_of_prev_meeting]" \
  --end "[15_min_later]" \
  --transparency opaque \
  --no-input
```

**CRITICAL RULES for event creation:**
- ALWAYS use `--transparency opaque` — this marks Jake as Busy and blocks Calendly slots
- ALWAYS check for existing events before creating (no double-booking)
- Show the plan before executing multiple changes

### Step 5: RE-Specific Context

Jake's schedule has these priorities:
1. **Prospect/client calls** — non-negotiable, protect these
2. **Content creation** — needs 90+ min uninterrupted blocks
3. **Deal analysis** — morning is best (sharp thinking)
4. **Admin/follow-ups** — afternoon when energy is lower
5. **Showing time** — flag any weekday property showings to avoid call conflicts

## Delivery Rules

- **Telegram format**: Bullets, no tables in chat output
- **Show plan before executing changes** — never modify calendar without confirmation
- **When asked "find me time for X"**: Return 2-3 specific slot options with context
- **Time zone**: Always work in MST (America/Denver)

## Quick Commands Jake Might Use

- "Optimize my week" → Full audit + recommendations
- "Find 2 hours for deep work tomorrow" → Check tomorrow, propose best slot
- "Add buffers to my Tuesday" → Pull Tuesday, add 15-min buffers after each meeting
- "Am I free [time]?" → Check specific slot for conflicts
