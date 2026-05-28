---
name: task-prioritizer
description: Eisenhower matrix + revenue impact scoring for daily task prioritization. Pulls tasks from ClickUp, scores them, and gives Jake a ranked list of what to actually work on today. Use when Jake asks "what should I work on today", "prioritize my tasks", "what's most important right now", or feels overwhelmed by the list.
---

# task-prioritizer

Score and rank Jake's tasks so he works on the right things — not just the loudest things.

## Input Sources

**ClickUp tasks:**
```bash
# All open tasks in RSPUR workspace
curl -s "https://api.clickup.com/api/v2/team/8461113/task?statuses[]=to%20do&statuses[]=in%20progress" \
  -H "Authorization: [YOUR_CLICKUP_API_TOKEN]"
```

**Notion Task Board:**
```bash
NOTION_KEY="[YOUR_NOTION_API_KEY]"
curl -s -X POST "https://api.notion.com/v1/data_sources/3244c2ea-4c67-818e-b12d-000b2a8af7f3/query" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d '{"filter": {"or": [{"property":"Status","select":{"equals":"To Do"}},{"property":"Status","select":{"equals":"In Progress"}}]}}'
```

Jake may also just list tasks verbally — accept that too.

## Scoring Framework

**Eisenhower Quadrant:**
- Q1: Urgent + Important → DO NOW
- Q2: Not Urgent + Important → SCHEDULE (this is the gold zone)
- Q3: Urgent + Not Important → DELEGATE
- Q4: Not Urgent + Not Important → DELETE/DEFER

**Revenue Impact Score (1-5):**
- 5: Directly closes a deal or generates a lead today
- 4: Moves an active deal forward
- 3: Builds systems that generate future revenue
- 2: Operational (necessary but not revenue-generating)
- 1: Administrative, nice-to-have

**Effort Score (1-5):**
- 1: <15 min
- 2: 15-30 min
- 3: 30-60 min
- 4: 1-2 hrs
- 5: Half day+

**Priority Score = (Revenue × 2) + Urgency - Effort**
Higher = do first.

## Output Format

```
🎯 TODAY'S PRIORITY LIST — [Date]
[X] tasks reviewed | Recommending top [5]

🔥 DO FIRST (Q1 — Urgent + High Revenue)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. [Task] — Score: [X] | Est: [time]
   Why: [1 sentence on impact]

2. [Task] — Score: [X] | Est: [time]
   Why: [1 sentence]

📈 SCHEDULE TODAY (Q2 — Important, Not Urgent)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. [Task] — Score: [X] | Est: [time]
   Why: [1 sentence]

🤝 DELEGATE OR BATCH (Q3)
━━━━━━━━━━━━━━━━━━━━━━
4. [Task] — Could VA handle this? Or batch for later?

🗑️ SKIP TODAY (Q4 or Low Score)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• [Task] — defer to [day]
• [Task] — consider removing

⚡ ONE THING: If Jake only does ONE thing today, it's:
→ [Top task]

🕐 SUGGESTED SEQUENCE
[Time] — [Task 1] ([duration])
[Time] — [Task 2] ([duration])
[Time] — [Task 3] ([duration])
```

## Rules
- Max 5 tasks on the "do today" list — more than that is noise
- Revenue-generating tasks always beat administrative tasks
- If a task has a hard deadline today → auto-promote to Q1
- If Jake seems overwhelmed → lead with the ONE THING, explain the rest after
- Real estate context: showings, follow-ups, and active deals always rank high
- Don't judge Jake's task list — just score and rank it

## Trigger Phrases
"what should I work on today", "prioritize my tasks", "what's most important", "I have too much to do", "daily priorities", "where do I start", "task prioritization"
