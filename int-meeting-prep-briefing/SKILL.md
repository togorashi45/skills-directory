# Meeting Prep Briefing — Skill #24

## Description
Two hours before any appointment with a motivated seller, pull together everything you need in one summary: who they are, why they're selling, last conversation, the property's numbers, and the key points to hit in the meeting. Shows up prepared. Closes more deals.

## When to Use
- You have a seller appointment in the next 2-4 hours
- You're jumping on a call with a lead who came in from your drip sequence
- You need to brief a VA or acquisitions rep before they take a call
- You're coaching a client who needs a pre-appointment checklist they'll actually use
- A lead just booked via Calendly and you want an instant briefing

## Inputs
- Lead name
- Property address
- Appointment date/time
- Source (direct mail, DFD, cold call, referral, Calendly booking, etc.)
- What you know about their situation (inherited? divorce? behind on payments? tired landlord?)
- Previous conversation notes (any emails, SMS threads, GHL contact history)
- Optional: property details (beds/baths, year built, last sale, estimated ARV)

## Outputs
- 1-page briefing document (plain text or formatted)
- 5-point situation summary
- Key questions to ask
- Numbers to know going in (ARV, estimated repairs, MAO)
- Objections to anticipate + responses
- One-line goal for the meeting

## Briefing Template

---

### 🏠 MEETING PREP — [Lead Name] — [Date/Time]

**Property:** [Address]
**Appointment:** [Date] at [Time]
**Type:** [In-person / Phone / Video]

---

### Situation Summary
- **Why they're selling:** [Inherited / Divorce / Behind on payments / Moving / Tired landlord / Other]
- **Timeline:** [Urgent (30 days) / Flexible / Unknown]
- **Condition:** [Good / Fair / Poor / Unknown — needs walk]
- **Motivation level:** [High / Medium / Low] based on [reason for assessment]
- **Source:** [How they came in — direct mail response, DFD, cold call, referral]

---

### Conversation History
[Summarize what was said in prior emails, texts, or calls. Note any key details they shared — family situation, what they mentioned about price, whether they've talked to other buyers, etc.]

Last contact: [Date] via [channel]
What was said: [brief summary]

---

### The Numbers
- **Estimated ARV:** $[X] (based on [comps / Zillow / Redfin / your estimate])
- **Estimated Repairs:** $[X] ([light / medium / heavy] rehab)
- **MAO (70% Rule):** $[ARV × 0.70 − Repairs]
- **Your offer range:** $[low] – $[high]
- **Comparable sales:** [1-2 quick comps if available]

---

### Key Questions to Ask
1. "What's your ideal timeline for moving this forward?"
2. "Has anyone else looked at the property or made an offer?"
3. "What's most important to you — price, speed, or certainty?"
4. "If we could close in [X days] and handle everything, what would that be worth to you?"
5. "Is there anything about the house I should know before we walk through it?"

---

### Likely Objections + Responses

**"I can get more listing it."**
You probably can get a higher gross number. But subtract 6% commission, closing costs, carrying costs (mortgage, taxes, utilities) for 90 days average market time, and any repairs the buyer asks for. In reality, the net is often comparable — and you'd be looking at a 3-4 month process vs. 7-10 days with me.

**"My neighbor sold for more."**
Every house is different. Condition, updates, layout — they all affect value. I'm making an offer based on what I can actually do with the property. That number is what I can honestly pay.

**"I need to think about it."**
Totally fair. What specifically do you need to think through? I'd rather answer your questions now than have you sit on it — I want to make sure you have everything you need to make a good decision.

**"I already have someone interested."**
Great — that's a good position to be in. I can give you a firm written offer today so you have something concrete to compare. No pressure.

---

### Meeting Goal
[One sentence: What does a win look like? E.g., "Get a signed purchase agreement at $[X]" or "Walk the property, build rapport, follow up with written offer by EOD."]

---

## How to Use This Skill

### Option 1: Manual Briefing via Claude/ChatGPT
Paste this prompt before your appointment:

```
I have a seller appointment in [X hours].

Lead: [Name]
Property: [Address]
Source: [How they came in]
Situation: [What I know about why they're selling]
Conversation history: [Paste any notes, texts, emails]
Property details (if known): [beds/baths, year, condition]
My estimated ARV: $[X] | Estimated repairs: $[X]

Generate a Meeting Prep Briefing using the Meeting Prep format.
Include: situation summary, conversation history recap, numbers, 5 key questions, top 3 objections with responses, and my goal for this meeting.
```

### Option 2: GHL + Calendly Automation
When a lead books via Calendly:
1. Calendly webhook → GHL Contact updated (appointment booked)
2. GHL Workflow: Tag "appointment-booked" → 2-hour prior reminder
3. Reminder action: Send internal email/SMS with briefing link or trigger AI note generation
4. Optional: Push contact history to a Claude API call via n8n, return briefing to your inbox

### Option 3: Manual Checklist (Minimum Viable Prep)
If you don't have time to build the full briefing:
1. Look them up in GHL — read every note and message
2. Pull the Zillow/Redfin estimate and last sale date
3. Know your MAO number before you walk in
4. Write down one sentence about their situation
5. Remember the goal: understand their problem, solve it with your offer

---

## Integration with Other Skills
- **Email Drip Sequence (#21):** When lead books appointment, pull full email thread into briefing
- **SMS Follow-Up Bot (#22):** Pull SMS thread into conversation history section
- **Adaptive Follow-Up Sequencer (#23):** Lead's engagement score informs motivation level
- **Lead Auto-Qualifier (#4):** Qualification data pre-populates situation summary and numbers
- **Deal Analyzer / Quick Underwrite (#19):** Run numbers before appointment, paste into briefing
- **ARV Calculator (#12):** Generate ARV estimate, drop into numbers section
- **GHL CRM:** Source for all conversation history, contact data, and appointment details

## Notes
- Best prep window: 30-60 minutes before the meeting, not the morning of
- Print or screenshot the briefing — don't fumble with your phone during the walk
- The most important section is Conversation History — they should feel like you remembered everything
- If you genuinely don't know their situation, call them 30 minutes before to "confirm the appointment" — you'll learn everything you need in 2 minutes
- For acquisitions reps: make this a mandatory pre-call SOP, not optional
