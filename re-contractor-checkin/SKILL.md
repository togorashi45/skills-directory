# Contractor Check-In Automation — Skill #25

## Description
Automated weekly check-in system for active contractors on rehab projects. Sends check-in texts asking for progress photos, tracks responses, and escalates silent contractors at 48 hours. Keeps rehab projects on schedule without manual follow-up.

## When to Use
- You have active contractors on rehab projects
- You need progress documentation without calling every contractor
- A contractor has gone silent and you need to escalate
- You want automated accountability built into your project workflow
- You're managing multiple rehabs simultaneously and can't babysit each one

## Inputs
- Contractor name + phone number
- Property address
- Project phase (demo, framing, electrical, plumbing, drywall, paint, finishing)
- Expected milestones for the week
- GHL contact ID (if using GHL workflow)

## Outputs
- Weekly check-in SMS (Monday morning)
- 48-hour silence escalation alert to you
- Photo documentation prompt
- Milestone confirmation or flag
- Weekly project status summary

## Check-In SMS Templates

### Monday Check-In (Send 8:00 AM Monday)
```
Hey {contractor_name}, quick Monday check-in on {address}. 
How are we looking for the week? Can you send a few photos 
of where things stand? Thanks — {your_name}
```

### Wednesday Follow-Up (If no response by Tuesday EOD)
```
{contractor_name} — following up on {address}. 
Haven't heard back. How's progress looking? 
Photo update when you get a chance.
```

### 48-Hour Escalation (Internal alert to you)
```
🚨 CONTRACTOR SILENT: {contractor_name} on {address} 
hasn't responded in 48 hours. Last contact: {last_contact_date}.
Phase: {project_phase}. Action needed.
```

### Milestone Check (Phase-specific)
```
Hey {contractor_name} — are we still on track to finish 
{current_phase} by {milestone_date}? 
Want to make sure we're good before the inspector comes.
```

### Good News Response (When photos received)
```
Thanks {contractor_name}! Photos look good. 
Keep it up — let me know if you hit any issues or need anything. 
On track for {completion_date}?
```

## Phase-Specific Check-In Questions

| Phase | Check-In Focus |
|-------|---------------|
| Demo | What's been removed? Any surprises (mold, structural, hidden damage)? |
| Rough-In (Electrical/Plumbing) | Inspection scheduled? Permit pulled? |
| Drywall | Hang or finish stage? Any tape issues? |
| Paint | Colors confirmed? How many coats? |
| Flooring | Materials on-site? Installation started? |
| Finishing | Cabinet delivery? Fixture timeline? |
| Final Punch | What's left on the punch list? ETA on completion? |

## GHL Workflow Setup

### Workflow: "Contractor Weekly Check-In"
1. **Trigger:** Contact tag = `active-contractor` + Day of week = Monday
2. **Action 1:** Send SMS → Monday Check-In template
3. **Wait:** 48 hours
4. **Condition:** Has sent a message in last 48 hours?
   - **Yes** → Add tag `contractor-responded` → End
   - **No** → Action 2: Send Wednesday follow-up SMS
5. **Wait:** 24 hours
6. **Condition:** Has sent a message in last 24 hours?
   - **Yes** → End
   - **No** → Action 3: Send internal alert to you via SMS/email: "CONTRACTOR SILENT"
7. **Add tag:** `contractor-escalation-needed`

### Contact Tags to Use
- `active-contractor` — triggers weekly check-in
- `contractor-responded` — cleared weekly, shows response received
- `contractor-escalation-needed` — needs your direct attention
- `contractor-completed` — removes from check-in loop

### Custom Fields (GHL Contact)
- `contractor_type` (framer, plumber, electrician, GC, etc.)
- `active_project_address`
- `project_phase`
- `milestone_date`
- `completion_date`

## Manual Workflow (Without GHL)
1. Every Monday morning: run this skill with active contractor list
2. For each contractor: send check-in text (use templates above)
3. Set phone reminder for 48 hours
4. If no response at 48h: escalate (call, show up, or contact backup contractor)
5. Log response + photos in project folder

## Escalation Protocol
When a contractor goes silent:
1. **48h:** Send follow-up text
2. **72h:** Phone call (if no text response)
3. **96h:** Show up at property or call project manager
4. **5 days:** Formal notice — "We need to discuss your contract"
5. **7 days:** Begin contractor replacement process

## Integration Map
- **GHL:** Primary workflow engine + SMS delivery
- **Notion (Rehab Tracker):** Log check-in status + photo links
- **Google Drive:** Store photos in property folder `/Projects/{Address}/Progress Photos/{Date}/`
- **ClickUp:** Flag overdue milestones when contractor is silent

## Tracking Metrics
- Response rate by contractor (target: >90% within 24h)
- Average days to respond
- Escalations per project
- Correlation: silent contractors → project delays

## Notes
- Always confirm contractor's preferred communication method (some prefer calls)
- Save all photos with date + project phase in filename
- Weekly check-in is not a replacement for site visits — supplement, don't substitute
- Flag contractors with 2+ escalations in a project for replacement consideration
