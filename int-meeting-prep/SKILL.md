---
name: meeting-prep
description: Pre-meeting briefing generator. Given a meeting name, attendee, or calendar event, researches the person/company, pulls relevant deal history from GHL, and generates talking points + agenda. Use when Jake has a call coming up and wants to be prepared. Triggers on "prep me for my call with X", "meeting prep", "what do I know about X before my call".
---

# meeting-prep

Build a pre-meeting briefing before Jake gets on a call.

## Input
Jake will provide one of:
- Attendee name or company
- Meeting title from calendar
- Time (e.g. "my 2pm call")

## Steps

### 1. Find the Meeting
If given a time or vague reference, check calendar:
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=marcus@rspur.com \
  gog calendar list --today --no-input
```

### 2. Research the Attendee
Use web_search to find:
- LinkedIn profile or company website
- Recent news about the person/company
- Any public real estate activity (buying, selling, investing)

Search queries to try:
- `"[Name]" real estate investor [City]`
- `"[Company]" site:linkedin.com`
- `"[Name]" [Company] news 2025 OR 2026`

### 3. Pull Deal History from GHL
Check if this person is in the CRM:
```bash
curl -s "https://rest.gohighlevel.com/v1/contacts/?query=[Name]" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJsb2NhdGlvbl9pZCI6IkR2UHNTeGpzcktseXRWZFVldkRLIiwidmVyc2lvbiI6MSwiaWF0IjoxNzUyNjc4MDcyODg3LCJzdWIiOiJmdG56UlU0Q043S29rRUEyeWRIUCJ9.NrqYvXin1loWr1zoCSGVIaynzQC0JFSaKwnEHxxX0Ik"
```
If found: pull pipeline stage, notes, last activity, any open opportunities.

### 4. Check Email History (optional)
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=marcus@rspur.com \
  gog gmail ls "from:[email] OR to:[email]" --limit 5 --no-input
```

### 5. Generate Talking Points
Based on research, create:
- 2-3 conversation openers relevant to their situation
- Key questions to ask
- What Jake likely wants to achieve in this call
- Any red flags or things to avoid

## Output Format

```
📋 MEETING PREP — [Meeting Title]
🕐 [Time] | 👤 [Attendee Name] | 🏢 [Company if applicable]

👤 WHO THEY ARE
[2-3 sentences: background, role, relevant context]

📊 CRM HISTORY
Stage: [Pipeline Stage] | Last Contact: [Date]
Notes: [Any relevant CRM notes]

🎯 TALKING POINTS
1. [Opener/icebreaker based on research]
2. [Key business angle]
3. [Value prop most relevant to them]

❓ QUESTIONS TO ASK
• [Question 1]
• [Question 2]
• [Question 3]

🎯 GOAL FOR THIS CALL
[1 sentence: what Jake wants to walk away with]

⚠️ WATCH OUT FOR
[Any red flags, objections to anticipate, or sensitivities]
```

## Rules
- Research first, don't make up details
- If no CRM record found, note it — might need to create one after the call
- Keep it to 1 page — Jake needs to scan this in 2 minutes before getting on the call
- Flag if meeting is in <30 minutes ("⚡ HEADS UP: call starts in X minutes")

## Trigger Phrases
"prep me for", "meeting prep", "who am I meeting with", "tell me about [Name] before my call", "what do I know about X"
