---
name: follow-up-sequence-manager
description: Build and manage automated multi-touch follow-up sequences for real estate leads. Generates SMS, email, and direct mail sequences with timing, personalization, and CRM sync. Use when creating follow-up campaigns for motivated sellers, buyers, or leads.
---

# Follow-Up Sequence Manager — Skill #40

Build and manage multi-touch follow-up sequences for real estate leads across SMS, email, and direct mail.

## What This Skill Does

Given a lead type and source, this skill:
1. Diagnoses the lead's stage and intent
2. Recommends a sequence type (warm, cold, motivated seller, buyer, etc.)
3. Generates the full sequence with exact messages and timing
4. Provides CRM notes for logging each touchpoint
5. Optionally syncs with GoHighLevel pipelines

## Lead Types & Recommended Sequences

| Lead Type | Sequence | Touches | Duration |
|-----------|----------|---------|----------|
| Motivated Seller (inbound) | Hot Lead 7-Touch | 7 | 14 days |
| Cold Seller (outbound) | Cold Outreach 12-Touch | 12 | 45 days |
| Buyer Lead | Buyer Nurture 8-Touch | 8 | 30 days |
| Past Client | Re-engagement 5-Touch | 5 | 60 days |
| Referral | Referral Warm 4-Touch | 4 | 7 days |

## Sequence Templates

### Hot Lead — Motivated Seller (7 Touches / 14 Days)

```
Day 0 — Immediate
  SMS: "Hi [Name], this is [Agent] with RE Reset. I got your info — sounds like you may need to sell quickly. When's a good time to talk today? Reply STOP to opt out."
  
Day 0 — +2 hours (if no reply)
  Call: Leave voicemail → use Voicemail Drop Script Generator (#44)
  
Day 1 — Morning
  Email Subject: "Quick question about [Address]"
  Body: "Hi [Name], I reached out yesterday — I specialize in helping homeowners sell fast without the hassle of listings. If timing is an issue, I can make this simple. Reply here or call me at [Phone]. – [Agent]"

Day 2 — SMS
  "[Name], I know life gets busy. Still interested in discussing your property on [Street]? Even if you're not sure yet, I'm happy to give you a no-obligation offer. – [Agent]"

Day 4 — Email
  Subject: "What's your situation?"
  Body: "Hi [Name], I don't want to be a bother, but I also don't want you to miss an option that might really help. Whatever's going on — foreclosure, divorce, job change, inherited home — I've helped people in every situation. What's yours? Happy to listen. [Agent]"

Day 7 — SMS
  "Last check-in, [Name]. If you'd like a cash offer on [Address], I can have numbers to you within 24 hours. Just reply YES and I'll get started."

Day 14 — Email
  Subject: "Leaving the door open"
  Body: "Hi [Name], I'll step back now — but if your situation changes, I'm here. I buy properties in any condition, any timeline, any situation. Save my number. – [Agent], [Phone]"
```

### Cold Outreach — 12-Touch / 45 Days

```
Day 1: SMS intro + call attempt
Day 2: Email (value-first — market snapshot)
Day 5: SMS follow-up
Day 7: Handwritten card (direct mail trigger)
Day 10: Call + voicemail
Day 14: Email (social proof — recent deal story)
Day 18: SMS ("just checking in")
Day 21: Email (FAQ — "How does this work?")
Day 28: Call attempt
Day 32: SMS (final offer — "last chance")
Day 38: Email (breakup — "closing your file")
Day 45: Postcard mailer (final touch)
```

## Usage

When user provides a lead, ask:
1. Lead type (seller / buyer / referral / past client)
2. Lead source (inbound call / web form / driving for dollars / referral / cold list)
3. How urgent is their situation? (motivated / curious / cold)
4. Do you have phone + email? Or just one?

Then generate the full sequence with:
- Exact message copy for each touch
- Day/time to send
- Channel (SMS / Email / Call / Mail)
- CRM note for GoHighLevel

## GoHighLevel Sync

To add a contact to a GHL pipeline:
```bash
GHL_KEY="<from TOOLS.md>"
curl -X POST "https://rest.gohighlevel.com/v1/contacts/" \
  -H "Authorization: Bearer $GHL_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "John",
    "lastName": "Smith",
    "phone": "+18065551234",
    "email": "john@email.com",
    "tags": ["motivated-seller", "cold-outreach"],
    "source": "driving-for-dollars"
  }'
```

To trigger a workflow/sequence in GHL:
- Use Automations → Workflows in GHL UI
- Or assign to pipeline: POST /v1/pipelines/{pipelineId}/opportunities

## Extended Sequence Templates (from follow-up-sequences)

### Sequence B — Warm Lead (Showed interest, no appointment)
**Goal:** Convert to appointment within 7-14 days

| Touch | Day | Channel | Message |
|-------|-----|---------|---------|
| 1 | 0 | Call/SMS | "Thanks for chatting, [Name]. Sending over my contact card now. When's a good time for a quick walkthrough this week?" |
| 2 | 1 | SMS | "Hey [Name] — I have [Tuesday] at 2pm or [Thursday] at 10am. Which works better for you?" |
| 3 | 3 | Email | About [Address] — your options (outline cash offer, fast close, no repairs, your timeline) |
| 4 | 5 | Voicemail | Short, friendly: "Hey [Name], just thinking about you — my offer window closes [Friday]." |
| 5 | 10 | SMS | "Hey — last ask. Are you still open to hearing a number on [Address]?" |

### Sequence C — Warm-Hot Lead (Ready, needs nudge)
**Goal:** Signed contract within 72 hours

| Touch | Day | Channel | Message |
|-------|-----|---------|---------|
| 1 | 0 | Call | Full discovery call, verbal offer, appointment set |
| 2 | 0 | Email | Formal offer letter sent within 1 hour of call |
| 3 | 1 | SMS | "Just sent over the offer to [email]. Let me know when you've had a chance to look it over." |
| 4 | 2 | Call | Check-in: "Did you get a chance to look at the offer?" Handle objections. Push for signature. |
| 5 | 3 | SMS | "Hey [Name] — I can have a contract over to you today if you're ready." |

### Sequence D — Ghosted Lead (Pattern Interrupt)
**Goal:** Reactivate with a pattern interrupt

| Touch | Day | Channel | Message |
|-------|-----|---------|---------|
| 1 | 0 | SMS | "Hey [Name] — I know I've reached out before. New question: are you still the owner of [Address]?" |
| 2 | 7 | Email | Subject: "Did I get the wrong person?" — disarm the stop-calling reaction |
| 3 | 30 | Direct Mail | New-angle postcard: "We buy houses as-is. No realtor. No repairs. [Address] — call me." |
| 4 | 90 | SMS | New angle: "Hey — random question. Do you still own [Address]?" |

## RVM (Ringless Voicemail) Scripts (from follow-up-system)

**First voicemail (Day 3):**
> "Hey [Name], this is [Your Name] with [Company]. I've been trying to reach you about your property at [Address]. I'm a local investor and I'd love to make you a no-obligation cash offer — no repairs needed, and we can close on your schedule. Give me a call back at [Phone]. No pressure at all. Talk soon."

**Second voicemail (Day 14):**
> "[Name], [Your Name] again. I know you're probably getting a lot of calls but I want you to know I'm serious about your property. I've got the funds ready, and I can close fast. If you're even slightly curious, give me a call at [Phone]. I'll make it worth your time."

## Re-Engagement for Dead Leads (60-180 days)

Every 30-60 days, run a re-engagement batch on dead leads:

**SMS:**
> "Hey [Name] — it's [Your Name]. It's been a while since we talked about [Address]. Market's shifting in your area. If you're still considering selling, now might be a good time to chat. No pressure. [Phone]"

**Email subject:** "Still interested in [Address]?"
**Email body:** Short. 3 sentences. Remind them who you are. Ask if situation has changed.

## GHL Setup Notes
- Create a Workflow for each lead source with the Day 1-30 cadence
- Set triggers: Contact Created → Start Sequence
- Use "If/Else" branches: If replied → move to "Hot Lead" pipeline stage
- Pause sequence if lead books appointment
- Use "DND Check" before sending SMS (GHL built-in)

## Sequence Selection Logic

```
IF lead = inbound + motivated → Hot Lead 7-Touch
IF lead = cold outbound + no engagement → Cold Outreach 12-Touch
IF lead talked to you + showed interest → Sequence B (Warm)
IF lead = motivated + timing is now → Sequence C (Hot)
IF 3+ touches with zero response → Sequence D (Ghosted)
IF lead said "not now" + timeline > 3 months → Cold Outreach (restart)
```

## Notes

- All SMS messages must include opt-out language ("Reply STOP to opt out")
- TCPA compliance: only contact between 8am–9pm local time
- Cap sequences at 12 touches before archiving lead
- Log every touchpoint in GHL under contact notes
- Review sequence performance monthly (open rates, reply rates, conversions)
