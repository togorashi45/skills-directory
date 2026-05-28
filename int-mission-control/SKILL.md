# Mission Control Integration

Push agent activity to Mission Control dashboard in real time.

## API Endpoint
`https://cheery-ibis-634.convex.site`

## When to Log

**ALWAYS log to Mission Control when:**
- Starting a new task → POST task with status `in_progress`
- Completing a task → POST task with status `done`
- Task needs Jake's review → POST task with status `review`
- Planning future work → POST task with status `backlog`

## Quick Reference

### Create/Log a Task
```bash
bash scripts/mc-sync.sh task "Task title" "Description" in_progress medium Rusticus
```
Status: `backlog` | `in_progress` | `review` | `done`
Priority: `low` | `medium` | `high` | `urgent`
Agent: `Rusticus` (local) or `Marcus` (VPS) or advisor name

### Update Agent Status
```bash
bash scripts/mc-sync.sh status Rusticus online 1
```

### Push Memory Snapshot
```bash
bash scripts/mc-sync.sh memory Rusticus "2026-03-12.md" "Summary of today's work..."
```

### Create Calendar Event
```bash
bash scripts/mc-sync.sh event "Morning Brief" "Daily email to Jake" 1710230400 cron Rusticus
```
Event types: `cron` | `meeting` | `deadline` | `other`

## Direct curl (if script unavailable)
```bash
curl -s -X POST "https://cheery-ibis-634.convex.site/api/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"...","description":"...","status":"in_progress","priority":"medium","assignedAgent":"Marcus"}'
```

## Rules
1. Log EVERY task you work on — Jake expects real-time visibility
2. Use `in_progress` when you START, `done` when you FINISH
3. Use `review` for anything that needs Jake's approval
4. Keep descriptions short but useful (what + why)
5. Always set assignedAgent to your name
