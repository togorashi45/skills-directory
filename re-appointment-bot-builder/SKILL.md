# Skill: Appointment Setter Bot (#48)

## Description
Build and operate an AI-powered appointment setter for real estate investors — handles inbound and outbound conversations to qualify motivated sellers and book discovery calls. Use when you need to scale lead follow-up without a full-time ISA (inside sales agent).

**Triggers on:** appointment setter, book calls, qualify leads, ISA bot, follow-up automation, set appointments, AI caller

## Inputs
- **Lead source:** Inbound (website, SMS reply, form fill) or outbound (cold list, drip reply)
- **Appointment type:** Discovery call, walkthrough, offer presentation
- **Scheduling tool:** Calendly, Google Calendar, or manual
- **Qualification criteria:** What makes a lead "appointment-worthy"?
- **Tone/persona:** Professional, friendly, casual

## Outputs
- Complete conversation flow (text or voice)
- Qualification script (LPMAMA framework)
- Objection handling responses
- Calendly/scheduling integration steps
- Handoff protocol to human agent
- CRM update triggers

## Steps

### Step 1 — Define the Bot's Job
The setter bot has ONE job: get a qualified "yes" to a call or meeting.

It should NOT:
- Make offers
- Discuss price
- Negotiate terms
- Try to close deals

It SHOULD:
- Qualify interest and motivation
- Gather basic property info
- Book the appointment
- Set expectations for the call

### Step 2 — Qualification Framework: LPMAMA
Every motivated seller conversation should extract:

| Letter | Stands For | Example Question |
|--------|-----------|-----------------|
| L | Location | "What's the address of the property?" |
| P | Price | "What price range are you thinking?" |
| M | Motivation | "What's prompting you to consider selling?" |
| A | As-Is Condition | "If we bought it today, any repairs needed?" |
| M | Mortgage | "Is there a mortgage on the property?" |
| A | Appointment | "Can we schedule a quick 15-min call?" |

Minimum threshold to book: Location + Motivation + Appointment agreement.

### Step 3 — Conversation Flow (SMS/Chat)

**Inbound trigger (someone texts your number):**
```
Bot: "Hey! Thanks for reaching out. I'm [Name] with [Company]. 
Quick question — are you looking to sell a property?"

If YES:
Bot: "Great! To see if we'd be a good fit, can I grab the 
property address?"

After address:
Bot: "Got it. What's your timeline — are you in a hurry 
or is this more of a 'when the right offer comes' situation?"

After timeline:
Bot: "Makes sense. I'd love to have our acquisitions manager 
give you a quick call — it's just 15 min, totally no pressure. 
What time works for you today or tomorrow?"

After time confirmed:
Bot: "Perfect, I've got [TIME] down for [NAME]. You'll get a 
calendar invite. Any questions before then?"
```

**Outbound (following up on a lead who replied to direct mail/SMS):**
```
Bot: "Hi [First Name], this is [Name] following up on our 
letter about your property at [Address]. Still open to 
a quick conversation about a cash offer?"

If YES → Same flow as above
If MAYBE → "Totally understand. No pressure at all. What would 
make it worth a 10-minute call?"
If NO → "Completely fine! Mind if I check back in 60 days 
in case anything changes?"
```

### Step 4 — Objection Handling

| Objection | Response |
|-----------|----------|
| "How much will you pay?" | "I'd need to learn more about the property first — that's exactly what our quick call is for. The price depends on condition and timing." |
| "I'm not sure I want to sell" | "No pressure at all. It's really just an info call — you'll know your options and there's zero obligation." |
| "I don't have time" | "It's only 10 minutes — I can work around your schedule. Even a call at 7 PM works for us." |
| "Send me something in writing first" | "Absolutely — I can send over a quick overview after our call when I know the details. That way it's accurate for your situation." |
| "I already have an agent" | "Understood! If the agent deal doesn't work out or you want a backup offer, we're here." |

### Step 5 — Scheduling Integration

**With Calendly:**
- Share your Calendly link in the bot conversation
- Use: `https://calendly.com/jakemck/hiring-interview` (Jake's current link)
- Or create a dedicated "Cash Offer Discovery" event type

**Without Calendly (manual):**
```
Bot: "What works better for you — mornings or afternoons? 
And tomorrow or the day after?"
→ Confirm time in text
→ Human follows up with calendar invite
```

**Auto-calendar flow (advanced):**
- Twilio + Make/Zapier → Google Calendar API
- When "appointment_confirmed" event fires → create GCal event + send invite

### Step 6 — Handoff Protocol
When appointment is booked:
1. Send summary to acquisitions manager: Name, Phone, Address, Motivation, Appointment time
2. Update CRM status to "Appointment Booked"
3. Tag lead with source
4. Send reminder 1 hour before to lead via SMS
5. Log in ClickUp or GHL

**CRM Update (GHL):**
- Pipeline stage: "Discovery Booked"
- Tag: "appointment-set-[date]"

### Step 7 — Platform Options
- **Twilio + custom logic** — Full control, requires dev
- **GHL Conversations** — Jake already has GHL, use built-in AI bot
- **ManyChat** — Facebook/Instagram DM bots
- **Structurely** — RE-specific AI ISA
- **BOSS Intelligence** — RE lead qualification AI
- **REsimpli** — Has built-in AI follow-up

## Example Prompts

**Build a qualification script for inbound leads:**
> "Write a complete SMS conversation flow for an inbound lead who texted my cash buyer line. Use the LPMAMA framework to qualify and book a 15-min call. Keep it conversational, not robotic."

**Handle objection training:**
> "Give me 10 objections a motivated seller might throw at my appointment setter, and the best responses for each."

**Set up GHL automation:**
> "I want GHL to automatically text new leads in my 'New Lead' stage and try to book an appointment. Write the conversation flow and tell me how to set it up in GHL."

## Notes
- A human should always be notified when an appointment is booked — bot doesn't replace relationship
- Speed-to-lead matters: respond within 5 minutes of a new lead for best conversion
- Track show rate — if it drops below 60%, the setter script needs work
- Never promise a price in the bot — always defer to "after our call"
- Jake's Calendly: https://calendly.com/jakemck/hiring-interview
