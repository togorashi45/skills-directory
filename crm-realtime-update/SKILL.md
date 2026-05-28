---
name: crm-realtime-update
description: Capture client/prospect updates from Jake in real-time via chat or voice. When Jake mentions a client status change, follow-up outcome, contract renegotiation, new lead, or SOW sent, immediately update ClickUp and/or GHL. Use whenever Jake says "I talked to [name]", "I followed up with [name]", "[name] is now a client", "I sent a SOW to [name]", or any status update about clients/prospects/team.
---

# CRM Real-Time Update

When Jake mentions a client or prospect update in chat, capture it immediately and update the system of record.

## Triggers
- "I talked to [name]"
- "I followed up with [name]"
- "[name] says they're thinking about it"
- "[name] is now a client"
- "I sent a SOW to [name]"
- "[name] signed"
- "I renegotiated [name]'s contract"
- "[name] is working on [project]"
- Any status update about clients, prospects, or team members

## Capture Template

For each update, record:
1. **Who** — Name of person/company
2. **What changed** — Status, action, decision
3. **When** — Date of update
4. **Next step** — What needs to happen next
5. **Where to log** — ClickUp task? GHL pipeline? Notion page?

## Update Flow

### Step 1: Parse the Update
Extract from Jake's message:
- Person/company name
- New status or action
- Any dollar amounts, dates, or commitments
- Follow-up needed (yes/no, when)

### Step 2: Update ClickUp
If this is a tracked task or project:
```bash
# Update existing task
PATCH https://api.clickup.com/api/v2/task/{task_id}
{
  "status": "new_status",
  "description": "append update",
  "due_date": "timestamp_if_changed"
}
```

If no existing task, create one:
```bash
POST https://api.clickup.com/api/v2/list/901415464417/task
{
  "name": "[Name] — [Status Update]",
  "description": "[Full context from Jake]",
  "status": "in_progress",
  "priority": [1-4]
}
```

### Step 3: Update GHL (if client/prospect)
Check GHL contact and update pipeline stage if changed:
```bash
# Search for contact
GET https://services.leadconnectorhq.com/contacts/search?query={name}

# Update pipeline stage if needed
PUT https://services.leadconnectorhq.com/opportunities/{opportunity_id}
{
  "status": "new_stage"
}
```

### Step 4: Update Brain
Add to `~/brain/sources/clients/STATUS-TRACKER.md` with date and context.

### Step 5: Confirm to Jake
Reply with:
```
✅ Logged update for [Name]:
- Status: [new status]
- ClickUp: [task link or task ID]
- Next step: [what Jake or Marcus needs to do]
```

## Examples

**Example 1: Follow-up outcome**
Jake: "I talked to Billy Alvaro. He says he's still thinking about it."
→ Update ClickUp task for Billy Alvaro (or create if none)
→ Add note with date and outcome
→ Set next follow-up date
→ Confirm: "Logged: Billy Alvaro — still considering. Next follow-up in 3 days?"

**Example 2: New client**
Jake: "Travis Wilcox just signed. He's a client now."
→ Update GHL pipeline to "Contract Signed" or "Active Client"
→ Create ClickUp task for onboarding
→ Update STATUS-TRACKER.md
→ Confirm: "Travis Wilcox → Active Client. ClickUp onboarding task created."

**Example 3: SOW sent**
Jake: "I sent Kyle the scope of work from Club Mini."
→ Update Kyle's ClickUp task to "SOW Sent"
→ Add date and context
→ Set follow-up reminder for 3-5 days
→ Confirm: "Logged: Kyle — SOW sent. Follow-up set for [date]."

**Example 4: Contract renegotiation**
Jake: "Mohammed is now at $5K every 3 weeks, 25 hours, next 9 weeks."
→ Update Mohammed's ClickUp task with new contract terms
→ Log in STATUS-TRACKER.md
→ Confirm: "Logged: Mohammed contract renegotiation. $5K/3 weeks, 25 hrs, 9 weeks."

## Rules
- **Never assume** — if unsure about current status, ask Jake to clarify
- **Always confirm** — reply back showing what was logged
- **Link everything** — ClickUp task ID, GHL contact ID, Notion page
- **Set follow-ups** — if Jake says "still thinking", set a follow-up date
- **Update brain** — add to STATUS-TRACKER.md for long-term memory

## Active Client/Prospect List (CHECK THIS FIRST)
Before updating, check if person exists in:
1. ClickUp tasks (search by name)
2. GHL contacts (search by name)
3. Brain STATUS-TRACKER.md
4. MEMORY.md or recent memory files

If found, update existing. If not found, create new entry.

## Standing Orders
- When Jake mentions a client/prospect, ALWAYS log it
- When Jake mentions a contract or dollar amount, ALWAYS log it
- When Jake mentions a follow-up, ALWAYS set a reminder
- When in doubt, confirm with Jake before logging
