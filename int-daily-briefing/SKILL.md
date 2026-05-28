---
name: daily-briefing
description: Morning briefing generator for Jake. Aggregates market news, GHL pipeline updates, ClickUp tasks due today, and Google Calendar events. Use when Jake asks for a morning briefing, daily summary, or "what's on my plate today". Outputs a concise, scannable daily briefing.
---

# daily-briefing

Produce a morning briefing for Jake. Pull from multiple sources and format it cleanly.

## What to Include

**1. Calendar — Today's Schedule**
- Pull from Google Calendar (marcus@rspur.com via gog CLI)
- Show all events today with time (MST) and title
- Flag any back-to-back blocks or conflicts

```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=marcus@rspur.com \
  gog calendar list --today --no-input
```

**2. Tasks Due Today**
- Pull from ClickUp (token: see TOOLS.md)
- Filter by due date = today, status != done

```bash
curl -s "https://api.clickup.com/api/v2/team/8461113/task?due_date=$(date +%s%3N)&due_date_gt=$(date -v-1d +%s%3N)&status=to%20do" \
  -H "Authorization: [YOUR_CLICKUP_API_TOKEN]"
```

**3. Pipeline — GHL Hot Leads**
- Pull from GoHighLevel (token: see TOOLS.md)
- Focus on Discovery Booked + Proposal Sent stages (most urgent)

```bash
curl -s "https://rest.gohighlevel.com/v1/pipelines/4YToLqGgxqlQMRmeXHRg/opportunities" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  --data-urlencode "stage=Discovery Booked"
```

**4. AI Intel Digest**
Pull yesterday's AI newsletters from Jake's inbox and synthesize the top insights. This is NOT optional. Jake subscribes to these specifically to stay current.

```bash
# Pull AI newsletters from past 24h
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail ls "newer_than:1d (from:joinsuperhuman.ai OR from:ship30for30.com OR from:jonocatliff.com OR from:aiprm.com OR from:aiforbusiness.com OR from:okara.ai OR from:wispr.ai OR from:virlo.ai OR from:googleaistudio OR from:resimpli.com OR from:deepstash.com)" --limit 15 --no-input
```

For each newsletter found:
1. Read the full body (`gog gmail get <id>`)
2. Extract the 1-2 most relevant insights (prioritize: AI tools Jake could use, AI in RE, competitor moves, new models/capabilities)
3. Skip pure promotional content

**Known AI Newsletter Senders:**
- Superhuman (Zain Kahn) — `joinsuperhuman.ai` — AI news digest
- Ship30/PGA (Mitch Harris, Nicolas Cole, Dickie) — `ship30for30.com` — AI writing + content
- Jono Catliff — `jonocatliff.com` — Claude Code, AI tools
- AIPRM — `aiprm.com` — AI prompts and tools
- AI For Business (Francis) — `aiforbusiness.com` — AI implementation
- Okara — `okara.ai` — AI competitor intel
- Wispr Flow — `wispr.ai` — AI voice tools
- Virlo (Deniz) — `virlo.ai` — AI video tools
- Google AI Studio — `googleaistudio` — Gemini updates
- REsimpli — `resimpli.com` — RE tech
- Deepstash — `deepstash.com` — productivity/AI

**Update this list** when Jake subscribes to new AI newsletters. Check every 2 weeks for new senders.

**5. Market Pulse (optional, use web_search)**
- 2-3 headlines relevant to real estate, interest rates, or local market
- Query: `"real estate market" OR "mortgage rates" today site:bloomberg.com OR site:biggerpockets.com`

## Output Format

```
☀️ MORNING BRIEFING — [Day, Date]

📅 TODAY'S SCHEDULE
• [Time] — [Event]
• [Time] — [Event]
⚠️ [Flag any conflicts]

✅ TASKS DUE TODAY
• [Task 1]
• [Task 2]
(none if clear)

🔥 PIPELINE ALERTS
• [Lead Name] — [Stage] — [Next action]

🤖 AI INTEL (from yesterday's newsletters)
• [Source]: [Key insight — 1-2 sentences max]
• [Source]: [Key insight]
• [Source]: [Key insight]
💡 What this means for RE Reset: [1 sentence connecting the dots]

📰 MARKET PULSE
• [Headline 1]
• [Headline 2]

🎯 FOCUS FOR TODAY: [1-sentence recommendation based on above]
```

## Rules
- Keep it scannable — no walls of text
- Prioritize by urgency: meetings first, then tasks, then pipeline
- If a source fails, skip it and note "(unavailable)" — don't block the briefing
- Deliver in MST timezone always
- Don't repeat yesterday's briefing — pull fresh data each time

## Trigger Phrases
"morning briefing", "daily briefing", "what's on my plate", "daily summary", "what do I have today", "morning update"
