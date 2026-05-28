# Skill: Multi-Channel Lead Orchestrator (#108)

## Description
Coordinates outreach to a lead across multiple channels — SMS, email, ringless voicemail (RVM), and direct mail — in a sequenced, timed drip. Prevents duplicate contact, manages response routing, and escalates hot responses to Jake. Turns a list of leads into a systematic follow-up machine.

## When to Use
- Starting a new lead list campaign (cold outreach batch)
- A lead hasn't responded after initial contact — time to sequence them
- Running a sustained follow-up campaign on a warm lead database
- Automating the "7-touch" follow-up without manually tracking each channel

## Inputs
- Lead list (name, phone, address, email if available)
- Campaign type: cold / warm nurture / post-offer follow-up
- Channels to use: SMS / Email / RVM / Direct Mail (select any combo)
- Duration: how many days to run the sequence
- Goal: book appointment / get callback / generate offer request

## Outputs
- Sequenced touchpoint schedule per lead (day, channel, message)
- Message templates for each touchpoint and channel
- GHL workflow instructions or setup steps
- Response routing logic (who gets what response type)
- Escalation triggers (when to notify Jake of a hot lead)

## Channel Sequence Logic (Default 7-Touch)

| Day | Channel | Message Type |
|-----|---------|--------------|
| 1 | SMS | Opening — soft intro |
| 2 | RVM | Personal voicemail — curiosity hook |
| 4 | Email | Value add — free offer or insight |
| 7 | SMS | Follow-up — easy yes/no |
| 10 | Direct Mail | Yellow letter or typed letter |
| 14 | RVM | Second voicemail — urgency |
| 21 | SMS | Final check-in — break-up text |

Adjust timing and channels based on campaign type and available channels.

## Message Templates by Channel

### SMS Templates
**Day 1 — Opening:**
"Hey [FirstName], this is Jake. I buy houses in [City] — came across your property at [Address]. Would you be open to a quick conversation? No pressure."

**Day 7 — Follow-up:**
"[FirstName] — Jake again. Just wanted to circle back on [Address]. Still interested in a cash offer? Takes 5 min to chat."

**Day 21 — Break-up:**
"[FirstName], last time reaching out about [Address]. If timing ever works, I'm here. Good luck."

### RVM Templates
**Day 2:**
"Hey [FirstName], this is Jake McKinney calling about your property on [Street]. I buy houses in the area and wanted to see if you'd be open to a quick, no-obligation offer. Give me a call back at [Number]. Thanks."

### Email Templates
**Day 4 — Value Add:**
Subject: Quick question about [Address]
"[FirstName] — sent you a text a few days ago about your property. Just wanted to add — I'm not an agent, so there's no commission, no listings, no showings. If you'd ever consider a straight cash sale, I'd love to make it easy. Takes 10 minutes. [CalendlyLink]"

## Response Routing Logic

| Response Type | Action |
|---------------|--------|
| "Yes, interested" / "Call me" | → Immediately notify Jake, book discovery call |
| "Not interested" | → Remove from sequence, tag "DNC" in GHL |
| "Not right now" | → Move to 90-day nurture, reduce frequency |
| No response after all 7 touches | → Tag "Exhausted", add to 6-month re-engage list |
| "How much?" | → Hot lead — trigger Jake notification + offer response |

## Escalation Triggers (Notify Jake Immediately)
- Any response containing: "yes", "call me", "how much", "make an offer", "interested"
- Seller replies with a timeline under 30 days
- Seller mentions foreclosure, auction, or must-sell situation

## GHL Implementation Notes
- Build as a GHL Workflow: trigger = tag applied / contact added to list
- Use GHL's SMS and email automation natively
- RVM: integrate with Slybroadcast or Drop Cowboy via webhook
- Direct mail: trigger webhook to PostGrid or ClickSend
- Sequence pauses automatically when a response is detected (GHL reply intent trigger)

## Example Prompts
- "Set up a 7-touch sequence for [Lead Name] at [Address]."
- "Create a multi-channel campaign for my 50 new leads from [Source]."
- "What channels should I use for a probate lead with a phone but no email?"
- "Write the SMS and RVM scripts for a tax-delinquent list campaign."
- "Build me a 30-day follow-up sequence for a lead who said 'not right now.'"

## Notes
- Always check GHL DNC list before starting any sequence
- SMS compliance: must include opt-out language on first message in many states. Adjust templates as needed.
- Pairs with `deal-predictor` for pre-sequence scoring and `lead-auto-qualifier` for intake
- Direct mail turnaround is 3-5 days — factor into timing
