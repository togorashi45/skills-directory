---
name: task-prioritizer
description: Prioritize Jake McKinney's task list using the Eisenhower Matrix combined with revenue impact scoring for The Real Estate Reset. Pulls tasks from ClickUp, scores them, and returns a ranked daily action plan. Use when Jake needs to know what to work on first, has too many tasks, wants his day prioritized, or asks what should I focus on. Triggers on: prioritize my tasks, what should I work on, what's most important today, task priority, rank my to-dos, what do I focus on, daily action plan, help me triage my tasks.
---

# Task Prioritizer (#110)

Score Jake's open tasks by urgency, importance, and revenue impact. Return a ranked action plan — not a list dump.

## Scoring Framework

### Eisenhower Matrix Quadrants
- **Q1 — Do Now**: Urgent + Important (deadline today, client-facing, deal-critical)
- **Q2 — Schedule**: Not urgent + Important (deep work, strategy, content, systems)
- **Q3 — Delegate**: Urgent + Not important (admin, notifications, coordination)
- **Q4 — Delete**: Not urgent + Not important (busywork, nice-to-haves)

### Revenue Impact Score (0-10)
- **10**: Directly closes or advances a deal (send contract, follow up with hot lead)
- **7-9**: Builds pipeline or revenue system (content, lead gen, CRM updates)
- **4-6**: Supports operations (team communication, tool setup)
- **1-3**: Admin, maintenance, low-leverage
- **0**: No revenue connection

### Final Priority Score
```
Priority = (Urgency × 3) + (Importance × 2) + Revenue Impact
```
Where Urgency and Importance are scored 1-5 based on context.

## Execution

### Step 1: Pull Tasks from ClickUp
```bash
# Token: [YOUR_CLICKUP_API_TOKEN]
# Team ID: 8461113
GET https://api.clickup.com/api/v2/team/8461113/task?status[]=to%20do&status[]=in%20progress&include_closed=false&due_date_lt=[end_of_week_ms]
Authorization: [YOUR_CLICKUP_API_TOKEN]
```
Limit to tasks due this week + overdue. Max 30 tasks.

Also accept tasks from:
- Jake's message ("here's my list: ...")
- Notion Marcus Task Board (if asked)
- Manual list pasted by Jake

### Step 2: Score Each Task

For each task, determine:
- **Due date**: Today = high urgency. Overdue = maximum urgency.
- **Task name keywords**: "client", "contract", "call", "follow-up", "close" → high importance
- **List/Space**: RE Reset Sales space = higher weight than Admin space
- **Revenue connection**: Use task name + description to infer

### Step 3: Output Format

```
🎯 DAILY ACTION PLAN — [Date]

🔴 DO NOW (Q1 — Urgent + Important)
1. [Task name] — [Why: deadline/client/deal] — [Revenue: X/10]
2. ...

🟡 SCHEDULE TODAY (Q2 — Important, not urgent)
3. [Task name] — [Why it matters long-term] — [Revenue: X/10]
4. ...

🔵 DELEGATE OR BATCH (Q3)
5. [Task name] — [Who could handle this / batch with similar tasks]

⚫ DEFER (Q4)
• [Task name] — defer to [day]

💡 FOCUS RECOMMENDATION:
Start with [Task #1]. If you only get 3 things done today, make it #1, #2, and #3.
```

### Step 4: Add Context if Jake Asks

"Why is [X] high priority?" → explain scoring: urgency + revenue connection + consequences of delay.

"Move [X] down" → re-score with lower urgency and re-output.

"I only have 2 hours" → return top 3 tasks that fit within time estimate.

## Delivery Rules

- **Max 10 tasks in output** — if more exist, show top 10 and note the rest
- **No tasks without scoring rationale** — every Q1 item needs a reason
- **Telegram format**: Bullets, no tables, bold Q labels
- **ClickUp pull failure**: Accept manual list from Jake instead
- **Time zone**: MST — due date "today" = midnight-to-midnight America/Denver

## RE Business Priority Rules

Auto-score these task types regardless of due date:
- **Always Q1**: Sending/reviewing contracts, following up with hot prospects (Discovery/Proposal stage in GHL), responding to client issues
- **Always Q2**: Content creation, pipeline review, lead nurturing sequences, skill/system builds
- **Always Q3**: Scheduling confirmations, invoice follow-ups, CRM data entry
- **Always Q4**: Researching tools not yet committed to, low-priority admin backlog
