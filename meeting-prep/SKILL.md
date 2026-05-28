---
name: meeting-prep
description: Generate a pre-meeting briefing for Jake McKinney before sales calls, discovery calls, client meetings, or investor conversations at The Real Estate Reset. Researches the attendee, pulls relevant deal history from GHL, suggests talking points, and flags key context. Use when Jake has a call coming up and needs to prep. Triggers on: prep for my call, meeting brief, who am I talking to, call prep, prep for [name], what do I know about [person], briefing for [meeting name].
---

# Meeting Prep Bot (#107)

Research the attendee, surface deal history, and generate sharp talking points before any call. Jake walks in ready — not scrambling.

## Output Format

```
📋 MEETING PREP — [Meeting Name]
[Date/Time] | [Duration] | [Meeting link/location]

👤 WHO YOU'RE MEETING
• Name: [Full name]
• Company/Context: [Company or RE background]
• Online presence: [LinkedIn, website, or notes if found]

📁 DEAL HISTORY (from GHL)
• Status: [Pipeline stage]
• Last contact: [X days ago — channel]
• Key notes: [Relevant CRM notes]
• Open loops: [Any pending follow-ups or promises]

🎯 SUGGESTED TALKING POINTS
1. [Point 1 — tie to their situation/context]
2. [Point 2]
3. [Point 3]

❓ QUESTIONS TO ASK
• [Discovery question relevant to their stage]
• [Question based on last interaction]

⚠️ WATCH OUTS
• [Objections likely based on stage/history]
• [Anything sensitive or relevant]
```

## Execution Steps

### Step 1: Get Meeting Context
Pull from calendar or Jake's message:
- Attendee name
- Meeting time and duration
- Meeting type (discovery, follow-up, client check-in, etc.)

### Step 2: Search GHL CRM
```
Token: op item get "GoHighLevel API" --vault Openclaw --fields "v2 PIT"
Base URL: https://services.leadconnectorhq.com
```
- Search contacts: `GET /contacts/search?locationId=DvPsSxjsrKlytVdUevDK&query=[name]`
- Pull contact detail + notes: `GET /contacts/[contactId]`
- Pull conversation history: `GET /conversations/search?locationId=DvPsSxjsrKlytVdUevDK&contactId=[id]`
- Pull opportunity stage: `GET /opportunities/search?contact_id=[id]`

### Step 3: Research the Person
- `web_search("[Name] real estate investor [city]")` or their company
- Check LinkedIn if available via web search
- 2-3 sentences max — enough context to build rapport

### Step 4: Generate Talking Points
Tailor to meeting type:
- **Discovery call**: Focus on their pain points, qualifying questions, RE background
- **Follow-up**: Reference last conversation, move them forward, address open loops
- **Client check-in**: Progress, wins, next milestone, relationship reinforcement
- **Investor meeting**: ROI angles, track record, credibility signals

### Step 5: Flag Watch-Outs
Based on pipeline stage and notes:
- If no recent contact → acknowledge gap, don't assume they're still warm
- If objections were logged → prepare reframe
- If they ghosted before → note and suggest a re-engagement opener

## Delivery Rules

- **Telegram format**: Bold headers, bullets, no tables
- **Length**: Concise. This is a brief, not a dossier
- **If GHL search fails**: Note it, proceed with web research only
- **If no meeting found**: Ask Jake for the name/context

## Quick Trigger

If Jake just says "prep me for [Name]" with no more context — search GHL first, then ask one follow-up if needed: "Is this a discovery call or follow-up?"
