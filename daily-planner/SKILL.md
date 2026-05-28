# Skill: Daily Priorities Planner (#111)

## Description
Generates a focused daily priority plan for Jake based on his task board, calendar, and current project state. Cuts through the noise and surfaces the 3-5 things that actually matter today. REI-operator context baked in.

## When to Use
- Start of day — "What should I focus on today?"
- When Jake feels overwhelmed with too many open threads
- After a busy week to reset and re-prioritize
- Before a work block to get focused fast

## Inputs
- Date (today's date or target day)
- Optional: any specific context or constraints ("back-to-back calls until noon", "need to close X deal today")
- Optional: current blockers or energy level ("low energy", "only 2 hours")

## Outputs
- The Big 3 (top 3 priorities for the day — non-negotiable)
- Supporting tasks (2-3 things that matter but can slide if needed)
- Items to defer (explicitly call out what NOT to do today)
- Time blocking suggestion if applicable

## How It Works

### Step 1 — Gather Context
Pull from:
1. `mind/STATE.md` — current open loops and next actions
2. ClickUp or Notion Marcus Task Board — overdue or high-priority tasks
3. Calendar — what's already scheduled today
4. `mind/PROJECTS.md` — active project next steps

### Step 2 — Apply the Hierarchy
Rank tasks by:
1. **Deadline pressure** — is something due or overdue today?
2. **Bottleneck status** — is anyone/anything blocked waiting on Jake?
3. **Revenue impact** — does this move money or deals forward?
4. **Momentum** — what's in motion and needs a push today?

### Step 3 — Output the Plan
Format:

```
TODAY'S PRIORITIES — [Day, Date]

THE BIG 3:
1. [Task] — [why it matters today in one line]
2. [Task] — [why it matters today in one line]
3. [Task] — [why it matters today in one line]

ALSO TODAY (if time):
- [Task]
- [Task]

NOT TODAY (consciously defer):
- [Task] → [when to revisit]

TIME BLOCKS (if provided context):
[Morning / Afternoon suggestion if schedule context is available]
```

## Example Prompts
- "Build my priority list for today. Check my task board and calendar."
- "What are the 3 things I must get done today?"
- "I have 2 hours free this afternoon. What should I work on?"
- "I'm back from vacation — what needs my attention first?"

## Rules
- Never list more than 3 Big 3 items. If Jake has 10 urgent things, that's the problem to name, not hide.
- Always state WHY each item is the top priority. Obvious reasons are still worth saying.
- The defer list is as important as the do list. Protect Jake's focus.
- Don't recommend tasks already delegated to Marcus unless Jake needs to review/approve.

## Notes
- Pairs well with `int-daily-briefing` for morning context
- Can be run as a cron job at 7:30 AM MST with STATE.md + calendar data
- REI-specific weight: deals in motion outrank housekeeping tasks
