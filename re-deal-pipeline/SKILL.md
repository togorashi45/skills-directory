# Skill: Deal Pipeline Visualizer (#98)

## Description
Create a visual pipeline view of all active deals from lead to close. Pulls from GHL (GoHighLevel) CRM and/or Jake's input to show deal status, next actions, and bottlenecks at a glance.

## Trigger Phrases
- "show me the pipeline"
- "deal pipeline"
- "where are all my deals"
- "pipeline update"
- "what's in the pipeline"
- "deal status overview"
- "pipeline visualization"

## What This Skill Does
1. **Pulls live data** from GHL pipeline API
2. **Formats a clean visual summary** suitable for Telegram (text-based) or Drive (formatted doc)
3. **Highlights bottlenecks** — deals stuck in a stage too long
4. **Shows next actions** for each deal
5. **Outputs to chat** (quick view) and optionally to Drive (full report)

## Pipeline Stages (RE Reset Sales Pipeline)
Pipeline ID: `4YToLqGgxqlQMRmeXHRg`

1. **Lead** — Initial inquiry, not yet qualified
2. **Discovery Booked** — Call scheduled
3. **Discovery Completed** — Call happened, evaluating
4. **Proposal Sent** — Offer/LOI submitted
5. **Contract Signed** — Under contract
6. **Onboarding** — Closing/closing prep

## Data Pull Script
```bash
# Pull all opportunities from GHL
GHL_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJsb2NhdGlvbl9pZCI6IkR2UHNTeGpzcktseXRWZFVldkRLIiwidmVyc2lvbiI6MSwiaWF0IjoxNzUyNjc4MDcyODg3LCJzdWIiOiJmdG56UlU0Q043S29rRUEyeWRIUCJ9.NrqYvXin1loWr1zoCSGVIaynzQC0JFSaKwnEHxxX0Ik"

curl -s "https://rest.gohighlevel.com/v1/opportunities/search?location_id=DvPsSxjsrKlytVdUevDK&pipeline_id=4YToLqGgxqlQMRmeXHRg" \
  -H "Authorization: Bearer $GHL_TOKEN" \
  -H "Content-Type: application/json"
```

## Pipeline Visualization Format

### Telegram (text-based)
```
📊 RE RESET DEAL PIPELINE
Updated: [date]

🔵 LEAD (X deals)
  • [Contact Name] — [Property] — [Days in stage]d

📅 DISCOVERY BOOKED (X deals)
  • [Contact Name] — [Property] — [Call date]

✅ DISCOVERY COMPLETED (X deals)
  • [Contact Name] — [Property] — [Offer status]

📋 PROPOSAL SENT (X deals)
  • [Contact Name] — [Property] — $[Offer amount] — [Days pending]d

📝 CONTRACT SIGNED (X deals)
  • [Contact Name] — [Property] — Close: [date]

🏠 ONBOARDING (X deals)
  • [Contact Name] — [Property] — Close: [date]

─────────────────
TOTAL ACTIVE: X deals
⚠️ STUCK: [X] deals >14 days in stage
```

### Drive Doc (full report)
More detailed version with:
- Full contact info per deal
- Offer amounts
- Notes and last activity
- Next action required
- Projected close dates and values

## Bottleneck Detection
Flag deals that have been in the same stage for:
- Lead: >7 days
- Discovery Booked: >3 days (if call not completed)
- Discovery Completed: >5 days (no offer made)
- Proposal Sent: >14 days (no response)
- Contract Signed: >60 days (unusually long close)

Output format:
```
⚠️ BOTTLENECKS — Needs Attention
• [Name] stuck in "Proposal Sent" for 21 days — follow up?
• [Name] stuck in "Lead" for 10 days — qualify or discard?
```

## Usage Instructions

**Step 1: Pull GHL data**
Use the data pull script above. Parse the response for active deals.

**Step 2: Sort by stage**
Group deals by their current pipeline stage.

**Step 3: Calculate days in stage**
Compare `stageChangedAt` to today to find stuck deals.

**Step 4: Format and deliver**
- Quick view → send in chat (text-based pipeline)
- Full report → create `.docx`, upload to Drive, share link

## Response Handling
If GHL API is unavailable, ask Jake:
"GHL API isn't responding. Can you give me a quick rundown of what's in the pipeline? I'll format it for you."

## Bottleneck Sales Pipeline (Also Available)
Pipeline ID: `p71B0C1MQND79sYLztE3`
Stages: Bottleneck Call Booked → Completed → Hot Lead
Use for coaching clients, not investment deals.

## Client Status Pipeline (Also Available)
Pipeline ID: `yOIpQfotGK5xnSCXWV8G`
Stages: Active Client → Past Client
Use for client relationship tracking.

## Notes
- Default to showing only investment deal pipeline (4YToLqGgxqlQMRmeXHRg) unless Jake asks for others
- Don't share pipeline details in group chats — this is private business data
- Update frequency: on-demand (Jake asks) or weekly summary
- Future enhancement: automated weekly pipeline digest via cron
