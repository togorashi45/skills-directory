# Hiring Skill

**Manage Jake's hiring pipeline via natural language commands.**

This skill handles all hiring workflow actions: updating candidate status in Notion, drafting emails for Jake to review, and keeping ClickUp and Mission Control current.

> **Rule:** Marcus NEVER sends emails. All email actions create DRAFTS only. Jake reviews and sends.

---

## Trigger Phrases

| Jake says... | Marcus does... |
|---|---|
| "Move [name] to [stage]" | Update Notion status + draft appropriate email |
| "[Name] is a no" | Set Rejected in Notion + draft rejection email |
| "Schedule follow-up with [name]" | Draft follow-up interview scheduling email |
| "Check references for [name]" | Draft reference check request email |
| "Where are we with hiring?" | Pull full pipeline snapshot from Notion |
| "Draft offer for [name]" | Create offer email draft |
| "Who has interviews this week?" | Check calendar for upcoming hiring interviews |

---

## Pipeline Stages (Notion Status Values)

These map directly to the Status select field in the Hiring Tracker:

| Stage | Notion Value | Triggers |
|---|---|---|
| 1. Applied | `Applied` | — |
| 2. Interview Scheduled | `Interview Scheduled` | Draft scheduling confirmation |
| 3. Interviewed | `Interviewed` | — |
| 4. Follow-Up Interview | `Follow-Up Interview` | Draft follow-up scheduling email |
| 5. Offer Extended | `Offer Extended` | Draft offer email |
| 6. Hired | `Hired` | Draft congratulations/onboarding next steps |
| 7. Rejected | `Rejected` | Draft rejection email |
| 8. No-Show | `No-Show` | Draft reschedule email |
| 9. Screening | `Screening` | — |

---

## Notion Database

- **Database ID:** `3204c2ea-4c67-819d-b365-e6684d0cfad1`
- **API Key:** `[YOUR_NOTION_API_KEY]`
- **API Version:** `2022-06-28`

### Key Fields

| Field | Type | Notes |
|---|---|---|
| Candidate Name | title | Primary key |
| Status | select | Pipeline stage |
| Role | select | AI Implementation Technician, Content Specialist, Operations Assistant, Sales Rep |
| Email | email | Candidate's email |
| Rating | select | ⭐ Strong Yes / 👍 Yes / 🤔 Maybe / 👎 No |
| Interview Date | date | |
| Applied Date | date | |
| Notes | rich_text | Jake's notes |
| Source | select | Handshake, LinkedIn, Referral, Indeed, Direct Application |
| Resume Link | url | |

---

## Step-by-Step Workflows

### "Move [Name] to [Stage]"

1. **Find candidate in Notion** — search by name
2. **Update Status field** to the target stage
3. **Draft appropriate email** based on new stage (see templates below)
4. **Log to ClickUp** (Hiring space) if significant stage change
5. **Present draft to Jake** — "Here's the email draft. Review and send when ready."

### "[Name] is a no"

1. **Find candidate in Notion**
2. **Update Status → Rejected**
3. **Draft rejection email** using the rejection template
4. **Present to Jake** for review

### "Schedule follow-up with [Name]"

1. **Find candidate in Notion**
2. **Update Status → Follow-Up Interview**
3. **Draft follow-up scheduling email** with Calendly link
4. **Present draft to Jake**

### "Check references for [Name]"

1. **Find candidate in Notion**
2. **Draft reference request email** to the candidate asking for 2-3 references
3. **Present draft to Jake**

### "Where are we with hiring?"

1. **Query Notion** — get all candidates grouped by Status
2. **Format as pipeline summary** showing counts and names per stage
3. Present cleanly in chat

### "Who has interviews this week?"

1. **Query Notion** — filter by Interview Date = this week AND Status = Interview Scheduled
2. **List candidates** with name, date, time, role

---

## Notion API Operations

### Find Candidate by Name

```bash
curl -s -X POST "https://api.notion.com/v1/databases/3204c2ea-4c67-819d-b365-e6684d0cfad1/query" \
  -H "Authorization: Bearer [YOUR_NOTION_API_KEY]" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{
    "filter": {
      "property": "Candidate Name",
      "title": { "contains": "CANDIDATE_NAME" }
    }
  }'
```

### Update Status

```bash
curl -s -X PATCH "https://api.notion.com/v1/pages/PAGE_ID" \
  -H "Authorization: Bearer [YOUR_NOTION_API_KEY]" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{
    "properties": {
      "Status": { "select": { "name": "STAGE_NAME" } }
    }
  }'
```

### Get Full Pipeline

```bash
curl -s -X POST "https://api.notion.com/v1/databases/3204c2ea-4c67-819d-b365-e6684d0cfad1/query" \
  -H "Authorization: Bearer [YOUR_NOTION_API_KEY]" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{"sorts": [{"property": "Status", "direction": "ascending"}]}'
```

### Create Draft via GOG Gmail

```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail draft \
  --to "CANDIDATE_EMAIL" \
  --subject "SUBJECT" \
  --body "BODY"
```

---

## Email Templates

### Follow-Up Interview Scheduling

**Subject:** `RE Reset - Follow-Up Interview`

```
Hi {first_name},

Great speaking with you. I want to schedule a follow-up interview to go deeper on the role and your experience.

Pick a time that works starting the week of [WEEK]:
https://calendly.com/jakemck/hiring-interview

Looking forward to it.

Jake McKinney
The Real Estate Reset
```

### Rejection (Standard)

**Subject:** `RE: Your Application - RE Reset`

```
Hi {first_name},

We've had a very high volume of interest in this role and have reached the final stages of our hiring process with a few early-round candidates. Because we are moving forward with those individuals, we have decided to close the role.

I sincerely apologize for the timing of this update. We were impressed by your background and will certainly keep your information on file should a suitable position open up.

Thank you for your time and interest in RE Reset.

Jake McKinney
The Real Estate Reset
```

### Rejection (Before Interview Scheduled)

**Subject:** `Application Update - RE Reset`

```
Hi {first_name},

Thank you for applying to RE Reset. After reviewing your application, we've decided to move forward with candidates whose experience more closely matches our current needs.

We appreciate your interest and wish you the best in your search.

Jake McKinney
The Real Estate Reset
```

### Reschedule / No-Show

**Subject:** `Follow up to Reschedule`

```
Hello {first_name},

I wanted to follow up about rescheduling your hiring interview. I'm sorry for any inconvenience. Please grab a time that works for you — I've opened additional slots.

https://calendly.com/jakemck/hiring-interview

Thanks so much!

Jake McKinney
The Real Estate Reset
📞 970-500-0449
📩 jake@rspur.com
```

### Reference Check Request

**Subject:** `RE Reset - Reference Information`

```
Hi {first_name},

We're moving forward in the process and would like to speak with a few of your professional references.

Could you please provide 2-3 references with:
- Name
- Title / Company
- Relationship to you
- Best phone number or email

Thank you — looking forward to continuing the conversation.

Jake McKinney
The Real Estate Reset
```

### Offer Extended

**Subject:** `Offer - {role} at RE Reset`

```
Hi {first_name},

I'm excited to extend an offer for the {role} position at RE Reset.

[JAKE TO ADD OFFER DETAILS]

Please review and let me know if you have any questions. I'd love to have you on the team.

Jake McKinney
The Real Estate Reset
📞 970-500-0449
📩 jake@rspur.com
```

---

## Calendly Links

- **Primary scheduling link:** https://calendly.com/jakemck/hiring-interview
- **15-min intro:** https://calendly.com/jakemck/15-min-intro-interview

---

## ClickUp Integration

- **Space:** Hiring
- **API Token:** `[YOUR_CLICKUP_API_TOKEN]`
- Log significant moves (to Finalist, Offer, Hired, Rejected) as tasks

```bash
bash /Users/marcusaureliusmolt/.openclaw/workspace/scripts/mc-sync.sh task \
  "Hiring: [Name] → [Stage]" "Updated [Name] to [Stage] in Notion" done medium Marcus
```

---

## Post-Interview Workflow (Granola → Decision → Email Draft)

This is the full automated workflow Jake asked for. After interviewing a candidate, Marcus:
1. Pulls the Granola meeting notes for recent 1:1 interviews
2. Cross-references the Notion hiring tracker (status + rating + notes)
3. Decides: **reject** or **follow-up** based on combined signals
4. Drafts the right email for Jake to review

### Trigger Phrases

| Jake says... | Marcus does... |
|---|---|
| "Process my interviews" | Run post-interview review on last 7 days |
| "Review interviews from this week" | Same, last 7 days |
| "Draft emails for recent candidates" | Same |
| "Process [name]'s interview" | Single-candidate review |

### Decision Logic

| Signal | → Outcome |
|---|---|
| Granola notes contain "no show", "reject", "not a fit", "pass" | Reject |
| Notion rating = 👎 No | Reject |
| Granola notes contain "follow up", "next round", "strong candidate" | Follow-Up |
| Notion rating = ⭐ Strong Yes or 👍 Yes | Follow-Up |
| Notion rating = 🤔 Maybe | Unclear — ask Jake |
| No notes, no rating | Unclear — ask Jake |

### Script

```bash
# Dry run — print drafts, don't send
python3 /Users/marcusaureliusmolt/.openclaw/workspace/scripts/post-interview-review.py

# With --draft flag: creates Gmail drafts + updates Notion status
python3 /Users/marcusaureliusmolt/.openclaw/workspace/scripts/post-interview-review.py --draft

# Single candidate
python3 /Users/marcusaureliusmolt/.openclaw/workspace/scripts/post-interview-review.py --name "Suma"

# Look back further
python3 /Users/marcusaureliusmolt/.openclaw/workspace/scripts/post-interview-review.py --days 14
```

### What the script does (with --draft)

1. Fetches all 1:1 Granola meetings (Jake + one candidate) from last N days
2. Reads `notes_markdown` from each meeting
3. Looks up candidate in Notion by name/email
4. Reads Notion `Rating` and `Notes` fields
5. Skips candidates already at Rejected / Follow-Up Interview / Hired
6. Decides outcome based on combined signals
7. Creates Gmail draft via `gog gmail draft` (Jake reviews + sends)
8. Updates Notion status to match action taken
9. Prints summary

### Manual Override (When Outcome is Unclear)

If Marcus marks a candidate "Unclear", Jake just says:
- `"Reject [name]"` → Marcus drafts rejection + updates Notion
- `"Follow up with [name]"` → Marcus drafts follow-up scheduling email + updates Notion

---

## Files

```
skills/hiring/
├── SKILL.md                    # This file — the workflow
├── templates/                  # Email templates (reference)
│   ├── rejection.txt
│   ├── follow_up_scheduling.txt
│   ├── reschedule.txt
│   ├── reference_check.txt
│   └── offer.txt
├── scripts/                    # Automation scripts
│   ├── post-interview-review.py  # ← NEW: Granola → decision → email draft
│   ├── screen_resume.py
│   └── extract_resume.py
└── criteria/                   # Role scoring criteria
    ├── backend_dev.json
    └── template.json
```

---

## Notes

- Always use first name only in emails
- Jake signs all emails as "Jake McKinney / The Real Estate Reset"
- Never include phone/email signature unless it's a scheduling or rescheduling email
- Jake's tone: warm but concise, direct, no fluff
- When in doubt on stage, ask Jake before updating Notion
