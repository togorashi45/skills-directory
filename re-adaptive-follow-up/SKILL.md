# Adaptive Follow-Up Sequencer — Skill #23

## Description
An intelligent follow-up system that adjusts cadence, message tone, and channel based on a lead's behavior signals — open rates, click rates, reply sentiment, and silence patterns. Replaces static drip sequences with AI-driven personalization. Designed for real estate investors who want their follow-up to feel responsive rather than robotic.

## When to Use
- Your static drip sequence isn't converting and you want to diagnose why
- You want to build a follow-up system that responds to lead behavior, not just a calendar
- You're advising a coaching client on upgrading their automation game
- You have enough lead volume (20+/month) to see meaningful engagement patterns

## Inputs
- Lead data: name, address, source, situation summary
- Engagement history: emails sent, opens, clicks, replies, SMS responses
- Time since last contact
- Lead score or priority tier (hot/warm/cold)
- Your available channels: email, SMS, voicemail, direct mail

## Outputs
- Recommended next action (channel + message + timing)
- Adjusted sequence schedule based on engagement signals
- Specific message draft for the next touch
- Analysis of what signals triggered the adjustment
- CRM tag recommendations

## Behavioral Signal Framework

### Signal: Lead Opened Email But Didn't Reply
**What it means:** Aware of you, not yet ready
**Response:** Increase value-add, decrease frequency slightly. Wait 5 days. Send email with something useful (market insight, tool, story). Don't follow up with SMS same week.

### Signal: Lead Opened 3+ Emails, No Reply
**What it means:** Interested but hesitant — likely weighing options or waiting for a moment of need
**Response:** Shift to curiosity-based subject lines. Try "Are you still the owner of [Address]?" angle. Add one SMS touch with a direct question.

### Signal: Lead Clicked a Link in Email
**What it means:** High interest signal — engaged enough to take action
**Response:** Accelerate. Send a follow-up within 24-48 hours. Reference what they clicked ("I noticed you checked out our process page…"). Add voicemail drop. This lead is warm — treat it that way.

### Signal: Lead Replied with Short/Neutral Response ("Not yet" / "Maybe later")
**What it means:** Door is open, timing isn't right
**Response:** Slow down cadence (monthly check-in). Warm, non-salesy tone. "Just keeping you in the loop" style. Remove from active sequence, add to long-term nurture.

### Signal: Lead Replied with Negative Sentiment ("Not interested" / "Stop texting me")
**What it means:** Done — at least for now
**Response:** Tag DNC or cold. Remove from all active sequences. Log in CRM. Optional: send one final respectful close ("No worries — I'll leave the door open if things change").

### Signal: No Opens, No Replies (Ghost)
**What it means:** Wrong email, inbox filtering, or completely uninterested
**Response:** After Touch 4 with no opens: switch to SMS-first approach. Try a new subject line format. After 28 days of no engagement: move to quarterly check-in or direct mail follow-up.

### Signal: Lead Replied with Positive Interest ("Interested" / "Tell me more")
**What it means:** Hot — prioritize immediately
**Response:** Exit automation. Human picks up within 30 minutes. Trigger Meeting Prep Briefing (#24). Log in CRM as "Hot Lead" and call.

## Adaptive Schedule Logic

### Default Sequence (Static Baseline)
Days: 1, 3, 6, 10, 15, 21, 28

### Fast Track (Engaged Lead — clicked or replied positively)
Days: 1, 2, 4, 7
Then: weekly until booked or disqualified

### Slow Track (Neutral engagement — opens only)
Days: 1, 5, 12, 21, 35, 60
Then: monthly long-term nurture

### Ghost Track (No engagement after 3 touches)
Switch channels: SMS on Day 9, voicemail on Day 14, direct mail on Day 30

## AI Prompt for Next Touch Recommendation

Use this prompt with Claude or ChatGPT to generate the next recommended action:

```
Lead profile:
- Name: [name]
- Address: [address]
- Source: [source]
- Situation: [what you know]
- Emails sent: [count]
- Open rate: [%] or [opens/sends]
- Clicks: [yes/no and what they clicked]
- Replies: [none / quote exact reply if any]
- SMS sent: [count, any responses?]
- Days since first contact: [X]

Based on this engagement data, recommend:
1. The next best channel and timing
2. A specific message (email subject + body, or SMS, or voicemail script)
3. What signal this lead is showing and what it likely means
4. Any CRM tags or pipeline stage change to make
Keep recommendations concise and action-oriented.
```

## GHL Implementation

### Required GHL Features
- Email open/click tracking (native in GHL)
- Smart Lists based on engagement tags
- Workflow conditions: "If email opened → branch A / not opened → branch B"
- Two-way SMS with reply detection

### Workflow Architecture
1. **Trigger:** Lead added to sequence
2. **Branch 1:** Send Email Touch 1
3. **Wait 3 days → Check:** Opened? Clicked? Replied?
4. **Branch decision:**
   - Replied positively → Remove from sequence, notify agent, trigger Meeting Prep
   - Clicked → Send Touch 2 early (next day), tag "warm"
   - Opened only → Continue standard cadence
   - No open → Switch to SMS Touch next, check deliverability
5. **Continue adapting** at each step based on behavior

## Integration with Other Skills
- **Email Drip Sequence (#21):** This skill adapts that sequence's timing and content
- **SMS Follow-Up Bot (#22):** Channel-switch logic pulls from this skill's ghost track
- **Lead Auto-Qualifier (#4):** Score determines which track to start on (fast/standard/slow)
- **Meeting Prep Briefing (#24):** Triggered when lead moves to hot status
- **GHL CRM:** All signals, tags, and stage changes happen here

## Notes
- True adaptive sequences require email tracking — GHL, ActiveCampaign, Instantly.ai, or Smartlead all provide this
- Without tracking, use a simplified version: 3-touch email, if no response after 10 days, switch to SMS
- Response rates on adaptive sequences vs. static: typically 25-40% better reply rate on "hot" touches
- Don't over-engineer Day 1 — static sequences are fine until you have 20+ leads/month to analyze patterns
- The goal of this skill is intelligence, not complexity — always default to the simplest action that respects the signal
