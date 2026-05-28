---
name: daily-briefing
description: Generate a morning briefing for Jake McKinney at The Real Estate Reset. Aggregates market news, GHL pipeline updates, ClickUp tasks due today, calendar events, and key alerts into a single daily digest. Use when Jake asks for a morning briefing, daily summary, what's on the agenda today, or start of day rundown. Triggers on: daily briefing, morning brief, what's today, start of day, daily rundown, what do I have today.
---

# Daily Briefing Generator (#106)

Generate a concise, actionable morning briefing for Jake. Pull from live sources, synthesize into one clean message. No fluff — just what matters.

## Output Format

```
DAILY BRIEFING — [Day, Month Date]

📅 CALENDAR
• [Time] — [Event Name] ([location/link])
• ...

🔥 PIPELINE (Top 3 by stage)
• [Contact Name] — [Stage] — [Last activity X days ago]
• ...

✅ TASKS DUE TODAY
• [Task name] — [List/Space]
• ...

📈 MARKET PULSE
• [1-2 sentence RE market headline]

⚠️ ALERTS
• [Anything time-sensitive — overdue tasks, meetings in <2h, etc.]
```

## Data Sources (Pull In This Order)

### 1. Calendar — jake@rspur.com
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog calendar list --from TODAY --to TODAY --no-input
```
Show events with times. Flag any within 2 hours.

### 2. GHL Pipeline
- Use v2 PIT: `op item get "GoHighLevel API" --vault Openclaw --fields "v2 PIT"`
- Location ID: `DvPsSxjsrKlytVdUevDK`
- Fetch contacts updated in last 7 days: `GET /contacts?locationId=DvPsSxjsrKlytVdUevDK&sortBy=dateUpdated&sortDirection=desc&limit=10`
- Show top 3 active opportunities. Flag anyone idle >5 days.

### 3. ClickUp Tasks Due Today
- Token: from TOOLS.md ClickUp section
- `GET /team/8461113/task?due_date_lt=[end_of_today_ms]&due_date_gt=[start_of_today_ms]&status[]=to do&status[]=in progress`
- Show task name + space/list. Max 5.

### 4. Market Pulse
- `web_search("real estate investor news [today's date]")` — 1 headline only
- OR skip if internet unavailable

### 5. Alerts
Auto-generate from above data:
- Any meeting starting in <2h
- Tasks overdue (due_date < today)
- Pipeline contacts idle >7 days
- Unread urgent emails (check Gmail if time permits)

## Delivery Rules

- **Format**: Telegram-friendly — bold headers, bullet lists, no markdown tables
- **Length**: Aim for ~20-30 lines. Scannable, not exhaustive
- **Tone**: Direct. Jake's morning is busy — get to the point
- **Errors**: If a source fails, skip it and note "Pipeline unavailable" etc. Never block the whole briefing on one failure

## When Jake Asks Follow-Up Questions

If Jake asks "tell me more about [deal/task/event]" — pull the specific record and expand. Don't regenerate the full briefing.
