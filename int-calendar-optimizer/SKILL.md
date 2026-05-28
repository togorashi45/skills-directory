---
name: calendar-optimizer
description: Optimize Jake's calendar for deep work, showing time, and travel. Analyzes the week ahead, identifies fragmented blocks, suggests restructuring, and flags scheduling conflicts. Use when Jake asks to "optimize my calendar", "find me deep work time", "block focus time", or "how's my week looking". Can suggest changes — Jake approves before anything is moved.
---

# calendar-optimizer

Analyze Jake's calendar and suggest optimizations for deep work, showing appointments, and recovery time.

## Access
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=marcus@rspur.com \
  gog calendar list --days 7 --no-input
```

## Jake's Priorities (Real Estate Context)
1. **Showing blocks** — Need 2-3hr contiguous windows for property showings + travel
2. **Deep work** — Uninterrupted time for strategy, content, high-leverage decisions (min 90 min)
3. **Follow-up windows** — 30-60 min after showings/calls to log notes, send follow-ups
4. **Admin batching** — Email, Notion, ClickUp tasks should batch (not scattered all day)
5. **Recovery** — Avoid back-to-back calls all day; need breaks between cognitive work

## Analysis Steps

1. **Pull week's calendar**
2. **Map the week visually** — identify:
   - Fragmented hours (30-45 min gaps between meetings = wasted)
   - Back-to-back call blocks (cognitive drain)
   - Days with no deep work protected
   - Missing buffer after showings for travel
3. **Score the week:** How optimized is it? (0-10)
4. **Generate suggestions** — specific, actionable moves

## Output Format

```
📅 CALENDAR AUDIT — Week of [Date]

📊 WEEK AT A GLANCE
Mon: [brief summary]
Tue: [brief summary]
...

⚠️ ISSUES FOUND
• [Issue 1] — e.g., "Tuesday has 4 back-to-back calls with no buffer"
• [Issue 2] — e.g., "No deep work block this week"
• [Issue 3] — e.g., "Wednesday showing at 2pm but next meeting at 3pm — not enough travel buffer"

🎯 OPTIMIZATION SUGGESTIONS
1. [Specific suggestion] — [Why it helps]
   → Move [Event] to [Better time] to create [X hr] deep work block
2. [Suggestion 2]
3. [Suggestion 3]

🔒 SUGGESTED BLOCKS TO ADD
• [Day/Time] — Deep Work (90 min, no interruptions)
• [Day/Time] — Follow-up batch (30 min post-showings)
• [Day/Time] — Admin block (email, tasks)

📈 OPTIMIZATION SCORE: [X]/10
Before: [What's fragmented/broken]
After: [What improves with changes]

⚡ ONE THING TO DO RIGHT NOW
[The single highest-leverage calendar change]
```

## Rules
- **Never move events without Jake's approval** — suggest only, don't execute
- Respect recurring events (team calls, standing meetings) — work around them
- MST timezone always
- Showings need 30 min travel buffer on each side (assume Lubbock/surrounding area)
- If calendar looks good: say so briefly, don't invent problems
- Flag Calendly link availability gaps (people can't book if showing blocks aren't blocked off)

## Trigger Phrases
"optimize my calendar", "find deep work time", "how's my week looking", "block focus time", "calendar audit", "protect my mornings", "when can I get focused work done"
