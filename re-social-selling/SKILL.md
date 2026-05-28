# Kim's Lead Management Agent
**Social Selling & DM Qualification Skill for OpenClaw**

> Works alongside Comet browser. Comet drafts DM responses. Marcus (OpenClaw) handles data logging, lead scoring, and CRM sync.

---

## Overview

This skill is the data and intelligence layer behind Kim's social selling workflow. Kim uses Comet browser to handle Facebook/Instagram/LinkedIn conversations. Marcus (OpenClaw) runs silently alongside via the Browser Relay extension — capturing lead data, scoring leads, pushing updates to GHL and Notion, and flagging hot leads to Jake.

Kim's job: have conversations, review Comet's drafts, send messages. Marcus's job: make sure every lead gets tracked, scored, and nothing falls through the cracks.

---

## Architecture

### Hardware Setup
- **Windows PC** (in Jake's office, on Jake's IP/network) — Kim remotes into this via Remote Desktop from his location
  - Runs **Comet browser** (Perplexity's AI browser) — logged into Jake's Facebook, Instagram, LinkedIn
  - Comet handles conversation drafting — Kim reviews and sends
  - **OpenClaw Browser Relay extension** installed in Comet — connects to Marcus on Mac Mini
- **Mac Mini #1** (in Jake's office, same network) — Runs OpenClaw (Marcus). Jake's personal EA.
- **VPS (Hostinger 187.77.22.12)** — Runs OpenClaw (Primus ⚡). Team agent. Always on.
  - Primus receives browser data from Relay extension on the Windows PC
  - Pushes lead data to GHL, Notion, flags hot leads to Jake via Telegram
  - Kim messages Primus directly on Telegram for drafts, scoring, logging
  - Telegram bot: @Nemoclaw_vpsrusticus_bot (to be renamed "Primus ⚡")

### Why This Architecture
- Kim is on a Windows PC in Jake's office so Facebook sees Jake's IP (no suspicious login flags)
- Comet is the best tool for AI-assisted DM drafting (already working, don't replace it)
- OpenClaw is the best tool for CRM sync, lead scoring, Notion tracking (API access, memory, skills)
- Browser Relay extension bridges the two — Marcus sees what Kim sees without being on the same machine

---

## Prerequisites

### Accounts Required
- **Notion** — workspace with integration connected
- **GoHighLevel** — CRM account with API key
- **Calendly** — for qualified lead booking
- **Beehiiv** — newsletter signup
- **Facebook / Instagram / LinkedIn** — logged in on Windows PC via Comet
- **Perplexity Max** — for Comet browser ($200/mo)

### Tools Required
- **Comet browser** on Windows PC with OpenClaw Browser Relay extension installed
- **OpenClaw** running on Mac Mini #1 (Marcus)
- Both machines on same local network (192.168.1.x)
- `browser` tool with `profile="chrome-relay"` to connect to Kim's Comet session
- `notion` skill (Notion API integration)
- `exec` for GHL API calls

### Slack Channel
- **#lead-management** — Channel ID: `C0AMUKGJ4KV`
- Kim sends `online` here to signal start of shift
- Marcus posts daily summaries, hot lead alerts, and follow-up reminders here
- Kim can also use `Log lead: [name], [platform], [details]` here for manual entries

### API Keys (from TOOLS.md)
```
Notion:   [YOUR_NOTION_API_KEY]
Beehiiv:  WWKDucu1Q3cuKMoGVLvi0L8fWtCKTUxnwGyLTVc8TX7neB5i1w57TLWMDwR9rsXo
          pub_22b7fa23-eaa1-4281-9b7b-637dffcd5e08
Calendly: (see TOOLS.md)
GHL:      eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9... (see TOOLS.md)
```

---

## How It Works

### Kim's Startup Routine (once per shift)
1. Kim remotes into Windows PC from his location
2. Opens Comet browser — Facebook/IG/LinkedIn are already logged in
3. **Clicks the OpenClaw Browser Relay toolbar button** in Comet (badge turns ON)
4. **(Optional) Sends `online` in the #lead-management Slack channel** — this is a backup notification to Marcus
5. Kim starts working conversations in Comet as normal

### How Primus Detects Kim Is Online (two methods, both active)

**Method 1: Heartbeat Polling (automatic, no action needed)**
Primus checks every 15 minutes via heartbeat:
```
browser status profile="chrome-relay"
```
- If relay responds → Kim is online → Primus starts monitoring
- If no response → Kim is offline → Primus skips

**Method 2: Telegram or Slack Trigger (explicit, instant)**
Kim messages Primus on Telegram (@Nemoclaw_vpsrusticus_bot): `online`
Or Kim sends `online` in **#lead-management** (Slack channel ID: `C0AMUKGJ4KV`)
Primus responds with confirmation:
```
✅ Online. Browser relay connected. Monitoring Facebook/IG/LinkedIn. 
I'll log all leads to GHL + Notion. Hot leads flagged to Jake.
```

Both methods run simultaneously. Heartbeat catches it automatically even if Kim forgets to message.

### Kim's Workflow (what Kim does)
1. Opens Facebook Messenger / IG DMs / LinkedIn messages in Comet
2. Comet drafts responses — Kim reviews, edits, sends
3. **Messages Primus directly on Telegram** for anything he needs:
   - "Draft a response to this: [paste DM]"
   - "Score this lead: [details]"
   - "What should I say to someone who's interested but says they're not ready?"
   - "Log this lead: [name, platform, details]"
4. Primus drafts, scores, logs, and advises. Kim executes.

### Primus's Workflow (runs on VPS, always available)

**Active monitoring (when Browser Relay is connected):**
1. Detects relay is active (via heartbeat or Telegram trigger)
2. Takes periodic snapshots of the active page (every 2-3 minutes while relay is connected)
3. When a conversation is detected (Facebook Messenger, IG DM, LinkedIn message):
   - Captures: **lead name, profile URL, conversation text, platform, timestamp**
   - Scores the lead against the qualification rubric
   - Pushes to GHL: create/update contact, set pipeline stage, add conversation notes
   - Updates Notion lead tracker
4. If lead scores HOT (40+ points): messages Jake on Telegram immediately
5. Tracks follow-up timing — if a lead goes cold (no reply 3+ days), flags it
6. When relay disconnects (Kim done for the day): sends Jake a daily summary on Telegram

**On-demand (anytime, no relay needed):**
Kim messages Primus on Telegram anytime — doesn't need the relay connected. Primus can:
- Draft DM responses based on funnel stage
- Score leads from pasted conversation text
- Suggest next steps for a lead
- Log leads to GHL + Notion manually
- Answer questions about the funnel process
- Generate content ideas, social posts, email drafts

### Daily Summary (sent to Jake via Telegram when Kim disconnects)
```
📊 Kim's Session Summary — March 21

Conversations: 12
New leads logged to GHL: 3
  • John Martinez (Facebook) — Score 35, WARM, flipper in Dallas
  • Sarah Torres (Facebook) — Score 47, HOT, wholesaler in Phoenix  
  • Mike Chen (LinkedIn) — Score 22, COLD, just following content

Hot lead alert: Sarah Torres — Calendly link sent ✅
Follow-ups needed tomorrow: 2 (leads from March 18 with no reply)
Notion lead tracker updated. GHL pipeline current.
```

### Manual Commands (Kim → Primus via Telegram)
```
Log lead: John Martinez, Facebook, RE investor in Dallas, interested in AI for deal analysis
```
```
Draft response: [paste the DM from prospect]. They're a wholesaler in Phoenix, been following for 2 weeks.
```
```
Score lead: John, owns 50 doors, property management, uses Podio, wants AI for tenant screening
```
```
Follow-up check: who needs follow-ups today?
```
Primus handles everything and confirms when done.

---

## The 6-Layer Funnel

### Layer 1 — Content Attracts Followers
**Kim's job:** Oversee content kanban in Notion
**Skills involved:** `content-ideation`, `brand-voice`, `direct-response-copy`, `postiz`, `content-atomizer`
**Agent's job:** Track which content drives new followers; note in Content Kanban

---

### Layer 2 — Engage New Followers in DMs
**Trigger:** New follower OR someone engages with a post
**Agent action:** Draft initial outreach message

**Template T1 — Initial Outreach (Offer Quiz):**
```
Hey [First Name] 👋 saw you're in the RE space — nice to connect.

We put together a free AI readiness quiz for investors. Takes 3 min and tells you exactly where AI could save you the most time. Want the link?
```
*Variation for LinkedIn:*
```
Hey [First Name], good to connect. I work with RE investors on AI implementation — we built a free AI readiness quiz that shows you your biggest leverage points. Happy to send it over if you're curious.
```

**Kim's job:** Review → Send
**Notion log:** Create new lead record

---

### Layer 3 — Diagnose After Quiz
**Trigger:** Lead completes the quiz (Kim sees results in Notion or pastes score)
**Agent action:** Draft personalized follow-up based on quiz results

**Template T2 — Quiz Follow-Up (High Score 70+):**
```
[Name], your quiz results came back — you're actually further along than most investors we talk to. Your biggest opportunity looks like [specific area from score]. Here's a quick tip for that: [relevant insight]. 🎯
```

**Template T3 — Quiz Follow-Up (Mid Score 40–69):**
```
[Name], got your results! Looks like your biggest bottleneck is [area]. That's super common with investors at your stage. Here's what's working for others in the same spot: [tip]. No pitch, just wanted to share what's actually helped.
```

**Template T4 — Quiz Follow-Up (Low Score <40):**
```
[Name], thanks for taking the quiz! You're earlier in the AI journey, which is honestly a great position to be in — you can build it right from the start. I'm going to send over our self-implementation toolkit. It's free and walks you through the first 3 moves. 🛠️
```

**Template T15 — Lead Magnet Delivery:**
```
Here's the toolkit: [link]. Section 2 is the most useful for most investors — it's the workflow map. Let me know what you think after you look through it!
```

**Kim's job:** Review → Send
**Notion log:** Update lead record with quiz score + follow-up sent

---

### Layer 4 — Qualify
**Trigger:** Lead is engaging after quiz / value delivery
**Agent action:** Ask qualifying questions conversationally, 1-2 per exchange

**Three Gates to Pass:**
1. ✅ Revenue fit — $500K+ annual revenue
2. ✅ Problem fit — real bottleneck AI can solve
3. ✅ Ready now — not "someday"

**Template T5 — Qualifying Q1 (RE Focus):**
```
What's your primary strategy right now — rentals, flips, development, something else? I want to make sure any suggestions I give you actually fit your model.
```

**Template T6 — Qualifying Q2 (Team / Revenue):**
```
Are you running this solo or do you have a team? Helps me understand the scale of what you're working with.
```
*(Revenue is inferred from response — don't ask directly. "Solo doing 5 flips/year" ≠ $500K. "Team of 8, 30+ doors" = likely qualifies.)*

**Template T7 — Qualifying Q3 (Current Tech):**
```
What does your tech stack look like right now? Like what tools are you using day-to-day — CRMs, anything automated, that kind of thing?
```

**Template T8 — Qualifying Q4 (Urgency / Timeline):**
```
What's driving the timing on this? Are you actively trying to solve this now or more exploring what's possible?
```

**Lead Scoring — run after Layer 4:**

| Signal | Score |
|--------|-------|
| Revenue $500K–$1M | 10 pts |
| Revenue $1M+ | 20 pts |
| Has team | 5 pts |
| Already using AI tools | 10 pts |
| Interested in AI, not using | 5 pts |
| "Need this now" urgency | 15 pts |
| "Next quarter" timeline | 5 pts |
| Took quiz | 5 pts |
| Downloaded toolkit | 5 pts |
| Multiple DM exchanges (4+) | 10 pts |

**Score interpretation:**
- **40+ → HOT** — Move to Layer 5 (call invite)
- **25–39 → WARM** — Keep nurturing, more value
- **<25 → COLD** — Push to newsletter only

**Kim's job:** Review each qualifying question → Send
**Agent's job:** After each response, update score in Notion + GHL

---

### Layer 5 — Invite to Call
**Trigger:** Lead scores 40+ AND all 3 gates pass
**Agent action:** Draft call invitation

**Template T9 — Call Invitation (Qualified Lead):**
```
[Name], based on everything you've shared — [specific detail they mentioned] — I think there's a real fit here.

We're taking on [X] clients this quarter and I'd love to show you what we could build for your operation specifically. Want to jump on a quick 30-min call? [Calendly link]
```

**Template T10 — Pre-Call Intake:**
*(Send after they book)*
```
[Name], great — looking forward to it! To make the call as useful as possible, can you answer 3 quick questions?

1. What's your current annual revenue from RE?
2. What's the #1 thing eating your time or causing bottlenecks right now?
3. What would "this worked" look like for you 90 days from now?

Just reply here or in an email — whatever's easier.
```

**Kim's job:** Review → Send call invite
**Agent's job:** After booking confirmed — update Notion + GHL with "Call Booked" status, prep Jake with lead summary before call

**Calendly link:** `https://calendly.com/jakemck/` *(update to sales call link — not hiring-interview)*

---

### Layer 6 — Pre-Call Intake Processing
**Trigger:** Lead submits intake form responses
**Agent action:** 
1. Parse responses
2. Update Notion lead record with intake data
3. Update GHL contact with call-ready notes + tags
4. Generate 1-page lead brief for Jake (optional — Kim can request)

---

## Objection Handling Templates

**Template T11 — "Too expensive / I can't afford it":**
```
That's fair — I'd never want you to stretch for something that doesn't make sense. Can I ask — is it more about timing, or is it that you're not sure the ROI is there yet? I want to give you an honest answer, not a sales answer.
```

**Template T12 — "Not ready yet":**
```
Totally get it. What would need to change for you to feel ready? Sometimes it's a 3-month thing, sometimes it's just one bottleneck that needs to move first. I'd rather know so I can actually be helpful.
```

**Template T13 — "We'll do it ourselves / DIY":**
```
Love that. Honestly, the investors who DIY first get more out of working with us later anyway — they understand the landscape. The toolkit I sent covers the first few moves. If you hit a wall or want a second set of eyes down the road, I'm here.
```

---

## Follow-Up Templates

**Template T14 — No Response (3 Days):**
```
Hey [Name], just circling back on this — no pressure at all. Did the toolkit land okay?
```

**Template T16 — No Response (7 Days):**
```
[Name], last one from me — I know things get busy. If the timing's off, totally fine. I'll keep sharing stuff that might be useful. Feel free to reach back out anytime.
```

**Template T17 — Referral Ask (Good Convo, Not Qualified):**
```
[Name], really enjoyed chatting — you've got a clear head for this stuff. If you know any other investors who are actively trying to level up their operations, I'd love an intro. No pressure, just thought I'd ask. 🙌
```

**Template T18 — Newsletter Signup Push:**
```
[Name], we publish a weekly breakdown of exactly how investors are using AI in their operations — real examples, not theory. I think you'd get a lot out of it. Want me to add you? (It's free, unsubscribe anytime.)
```

---

## Notion Database Schemas

### 1. Lead Tracking Database
Create this database and share with the Notion integration.

**Properties:**
| Field | Type | Notes |
|-------|------|-------|
| Name | Title | Lead's full name |
| Platform | Select | Facebook / Instagram / LinkedIn |
| Handle | Text | @username or profile URL |
| Status | Select | New / Contacted / Quiz Sent / Nurturing / Qualifying / HOT / Call Booked / Client / Cold / Unqualified |
| Lead Score | Number | 0–65 |
| Score Tier | Formula | IF(score>=40,"HOT",IF(score>=25,"WARM","COLD")) |
| Revenue Fit | Checkbox | $500K+ confirmed |
| Problem Fit | Checkbox | Real bottleneck confirmed |
| Ready Now | Checkbox | Urgency confirmed |
| RE Strategy | Select | Rentals / Flips / Development / Mixed |
| Team Size | Select | Solo / 2–5 / 5–15 / 15+ |
| Tech Awareness | Select | None / Interested / Using AI |
| Urgency | Select | Now / Next Quarter / Someday |
| Quiz Score | Number | Raw score from quiz |
| Quiz Taken | Checkbox | |
| Toolkit Downloaded | Checkbox | |
| DM Exchanges | Number | Count of back-and-forth messages |
| Call Date | Date | When call is booked |
| Notes | Text | Agent notes + Jake's notes |
| Created | Created time | |
| Last Contact | Last edited time | |
| GHL Contact ID | Text | For CRM sync |

---

### 2. Conversation Log Database
Every DM exchange gets an entry here.

**Properties:**
| Field | Type | Notes |
|-------|------|-------|
| Title | Title | [Platform] [Name] — [Date] |
| Lead | Relation | → Lead Tracking |
| Platform | Select | Facebook / Instagram / LinkedIn |
| Direction | Select | Inbound / Outbound |
| Message | Text | Full message text |
| Funnel Layer | Select | L2 / L3 / L4 / L5 / L6 |
| Template Used | Select | T1–T18 or Custom |
| Drafted By | Select | Agent / Kim |
| Approved By | Checkbox | Kim approved before sending |
| Sent | Checkbox | Message was sent |
| Timestamp | Date | |

---

### 3. Content Kanban Database
For Kim's content oversight.

**Properties:**
| Field | Type | Notes |
|-------|------|-------|
| Title | Title | Content piece name |
| Status | Select | Idea / Drafting / Review / Scheduled / Published |
| Platform | Multi-select | FB / IG / LinkedIn / All |
| Content Type | Select | Post / Reel / Carousel / Story / Article |
| Angle | Text | Core hook/angle |
| Copy Draft | Text | Full copy |
| Visual Notes | Text | Image/video direction |
| Scheduled Date | Date | |
| Published Date | Date | |
| Engagement Notes | Text | How it performed |
| Related Skill | Select | content-ideation / direct-response-copy / etc. |

---

## GHL Integration

**Base URL:** `https://rest.gohighlevel.com/v1/`
**Auth:** `Authorization: Bearer {GHL_API_KEY}`

*(Jake to provide API key — store in TOOLS.md when available)*

### Create/Update Contact
```bash
# Create contact
curl -X POST https://rest.gohighlevel.com/v1/contacts/ \
  -H "Authorization: Bearer {GHL_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "{first_name}",
    "lastName": "{last_name}",
    "source": "Social Selling - {platform}",
    "tags": ["social-lead", "{platform}", "{score_tier}"],
    "customField": {
      "lead_score": "{score}",
      "re_strategy": "{strategy}",
      "funnel_layer": "{layer}"
    }
  }'

# Update contact stage
curl -X PUT https://rest.gohighlevel.com/v1/contacts/{contact_id} \
  -H "Authorization: Bearer {GHL_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "tags": ["{score_tier}", "{status}"],
    "customField": {
      "lead_score": "{score}",
      "funnel_layer": "{layer}",
      "last_contact_date": "{date}"
    }
  }'
```

### GHL Pipeline Stages (map to funnel layers)
- `New Lead` → Layer 2
- `Quiz Sent` → Layer 3
- `Qualifying` → Layer 4
- `Call Invited` → Layer 5
- `Call Booked` → Layer 6
- `Client` → Won
- `Nurturing` → WARM hold
- `Newsletter Only` → COLD hold

---

## Beehiiv Newsletter Integration

Push COLD leads and opted-in leads to newsletter:

```bash
curl -X POST https://api.beehiiv.com/v2/publications/pub_22b7fa23-eaa1-4281-9b7b-637dffcd5e08/subscriptions \
  -H "Authorization: Bearer WWKDucu1Q3cuKMoGVLvi0L8fWtCKTUxnwGyLTVc8TX7neB5i1w57TLWMDwR9rsXo" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "{lead_email}",
    "reactivate_existing": false,
    "send_welcome_email": true,
    "utm_source": "social-selling",
    "utm_medium": "{platform}",
    "referring_site": "kim-dm-funnel"
  }'
```

---

## Step-by-Step Usage (Kim's Daily Workflow)

### Morning Check (15–30 min)
1. Open OpenClaw on Mac Mini via Remote Desktop
2. Say: `Kim's agent — morning check`
3. Agent asks: "Any new DMs to process?" 
4. Kim pastes new messages one by one with context
5. Agent drafts responses for each
6. Kim reviews, edits if needed, copies and sends from platform
7. Agent logs everything to Notion

### Ongoing During Day
- When a new DM comes in → paste it into OpenClaw with context
- Agent drafts → Kim sends

### Weekly Review (Friday)
- Say: `show me my lead pipeline`
- Agent pulls from Notion: HOT / WARM / COLD counts, who needs follow-up
- Agent drafts any follow-up messages that are due (3-day, 7-day)
- Kim reviews and sends

---

## Command Reference

Kim can say any of these to the agent:

| Command | What it does |
|---------|-------------|
| `[Platform DM from Name] "message"` | Draft response for this DM |
| `score this lead: [paste conversation]` | Calculate lead score from conversation |
| `draft follow-up for [Name] — no response 3 days` | Generate T14 follow-up |
| `qualify [Name] — they said [X]` | Update qualification status |
| `[Name] passed all 3 gates — invite to call` | Draft T9 call invitation |
| `log this to notion: [lead details]` | Create/update Notion lead record |
| `update GHL for [Name]: [status change]` | Update CRM |
| `show my hot leads` | Pull HOT leads from Notion |
| `show leads needing follow-up` | Pull stale leads |
| `morning check` | Start daily workflow |
| `lead brief for Jake — [Name]` | Generate pre-call summary |

---

## Context Kim Should Always Provide

When pasting a DM, include:
1. **Platform** (Facebook / Instagram / LinkedIn)
2. **Their name** (first name at minimum)
3. **Any context** you have (follower count, what post they came from, prior messages)
4. **Current funnel stage** if you know it

**Example:**
```
[LinkedIn DM from Sarah Chen]
"Hi Kim, I'm a residential RE investor in Phoenix — mostly buy-and-hold. Your post about AI automation caught my eye. What kind of results are your clients seeing?"

Context: New connection, liked 2 of our posts before connecting, seems like a serious operator
```

---

## Lead Brief Template (Pre-Call for Jake)

When a lead books a call, agent generates this and saves to Notion:

```
LEAD BRIEF — [Name]
Prepared by Kim's Agent | [Date]

QUICK STATS
Platform: [X]
Lead Score: [X]/65 — [HOT/WARM]
Status: Call Booked — [Date/Time]

WHO THEY ARE
[2-3 sentences from conversation context]

RE PROFILE
Strategy: [Rentals / Flips / Development / Mixed]
Team: [Size]
Revenue: [Estimated tier]
Markets: [Location if known]

THEIR SITUATION
Current bottleneck: [What they said]
Tech stack: [What they're using]
Urgency: [Why now]

THEIR GOAL
[What "winning" looks like in their words]

INTAKE FORM RESPONSES
Q1 Revenue: [Answer]
Q2 #1 Bottleneck: [Answer]
Q3 Success in 90 days: [Answer]

RECOMMENDED ANGLE FOR JAKE
[Agent recommendation on what to focus on in the call]

CONVERSATION LINK
[Notion URL to full conversation log]
```

---

## Error Handling

### Lead data is incomplete
- Don't guess. Ask Kim: "I don't have their revenue tier yet — want me to draft a qualifying question, or do you have that info?"

### GHL API unavailable
- Log note in Notion instead: "GHL update pending — [details]"
- Retry next session

### GHL API key not yet configured
- Log to Notion only until Jake provides the key
- Note each record: "⚠️ GHL sync pending — no API key"

### Lead gives conflicting signals
- Score conservatively. Flag for Kim: "Scoring this as WARM — they said urgency is 'next quarter' but revenue looks strong. Want to push to qualify harder or keep nurturing?"

### Kim is unsure what layer a lead is in
- Agent asks 2 questions: "What's the last message you sent them?" and "Have they taken the quiz yet?"
- Agent determines layer from context

### Browser automation fails (Option A)
- Fall back to Option C: "Browser couldn't read the inbox. Paste the messages here and I'll draft responses."

---

## Setup Checklist

- [ ] Notion integration connected to workspace
- [ ] Create Lead Tracking database (schema above)
- [ ] Create Conversation Log database (schema above)
- [ ] Create Content Kanban database (schema above)
- [ ] Share all 3 databases with Notion integration
- [ ] Get Jake's GHL API key → add to TOOLS.md
- [ ] Update Calendly link from hiring-interview → sales call URL
- [ ] Confirm quiz URL / toolkit URL to use in templates
- [ ] Test Option C workflow with 1 real DM
- [ ] Graduate to Option A when ready

---

## Notes

- **Brand voice:** Smart friend who knows RE + AI. Never salesy. Short messages (2–4 sentences). Emojis sparingly (max 1–2 per message).
- **Never pitch on first message.** Always lead with value.
- **Kim is always in the loop.** Agent drafts. Kim decides. No auto-sending without approval.
- **Privacy:** Lead conversations stay in Notion + GHL. Nothing leaves those systems.
- **Calendly link** needs updating before Layer 5 goes live — current link is for hiring, not sales calls.
- **Quiz + toolkit URLs** need to be confirmed by Jake and added to T2/T3/T4/T15 templates before launch.
