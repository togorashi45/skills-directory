# Skill: Goal Tracker for REI Milestones (#112)

## Description
Tracks Jake's real estate investing milestones, business goals, and personal KPIs. Surfaces progress, flags stalls, and generates weekly check-in reports. Keeps the big picture visible while the daily grind runs.

## When to Use
- Weekly check-in ("how am I tracking against my goals?")
- Monthly review
- Before strategic planning sessions
- When Jake wants to know if he's on pace for annual targets
- After closing a deal — log the win

## Inputs
- Goal category: deals, revenue, portfolio, business, personal
- Timeframe: week / month / quarter / year
- Optional: specific goal to check on
- Optional: new achievement to log

## Outputs
- Progress summary per goal (% complete, on-pace/behind/ahead)
- Key wins since last check
- Warning flags for goals that are stalling
- Recommended action if a goal is at risk
- Celebration callout for goals hit

## Goal Categories

### Deals
- Wholesale deals closed (monthly/annual target)
- Creative finance acquisitions
- Total deals in pipeline vs. target
- Assignment fee revenue

### Revenue
- Gross revenue YTD vs. target
- Consulting revenue (RE Reset clients)
- Passive income / rental cash flow

### Portfolio
- Units owned
- Monthly cash flow
- Equity captured

### Business (RE Reset)
- Clients onboarded
- Leads in pipeline
- Course/product revenue

### Personal
- Health metrics (steps, workouts)
- Learning goals (books read, courses)
- Custom goals Jake sets

## How It Works

### Step 1 — Pull Current Numbers
Check:
- ClickUp for deal pipeline counts
- Notion for client/revenue tracking
- `mind/PROJECTS.md` for project milestones
- Any logged metrics in Notion health/stats databases

### Step 2 — Compare to Targets
For each tracked goal:
- What's the target?
- Where are we now?
- What % of the year/quarter has passed?
- Are we on pace?

### Step 3 — Output the Report
Format:

```
GOAL TRACKER CHECK-IN — [Date]

ON TRACK ✅
- [Goal]: [current] / [target] ([X]% complete, [Y]% of period elapsed)

BEHIND ⚠️
- [Goal]: [current] / [target] — [X] behind pace
  → Recommended action: [one specific thing]

WINS THIS PERIOD 🏆
- [Achievement]
- [Achievement]

FOCUS FOR NEXT PERIOD:
1. [Highest-leverage action to move lagging goal forward]
```

## Example Prompts
- "How am I tracking against my annual deal goals?"
- "Show me a quick scorecard on all my goals."
- "Log that I just closed a wholesale deal for $15K."
- "What goals are at risk this quarter?"
- "Monthly goal check-in."

## Notes
- Pairs with `int-daily-briefing` for a weekly rollup in morning brief
- Goal targets should be set in `mind/PROFILE.md` or a dedicated Notion Goals page
- If no targets are formally set, ask Jake for them on first run and save to PROFILE.md
- Tone: direct. Celebrate wins clearly. Don't soften bad news — name the gap and the fix.
