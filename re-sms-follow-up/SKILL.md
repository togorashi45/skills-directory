# SMS Follow-Up Bot — Skill #22

## Description
A 3-touch SMS sequence for leads who don't respond to email. Runs in parallel with or after your email drip. Spaced 3 days apart. Messages feel human — not spam-blasted. Designed for real estate investors following up on motivated seller leads via GoHighLevel, Twilio, or similar SMS tools.

## When to Use
- A lead isn't opening or responding to email after 3+ days
- You want to add a SMS layer to your follow-up without it feeling automated
- You're setting up a multi-channel outreach system (email + SMS + voicemail)
- A client wants to see their follow-up system include SMS as a touchpoint

## Inputs
- Lead name, address, source
- What you know about their situation
- Your name and callback number
- Whether they previously engaged (opened email, clicked link, etc.)

## Outputs
- 3 SMS message drafts (under 160 characters each — no splitting)
- Recommended timing relative to email sequence
- GHL automation setup instructions
- Stop/pause logic

## Sequence Structure

### SMS 1 — Day 6 (same day as Email Touch 3)
Trigger: lead hasn't replied to first 2 emails
- Short intro: who you are, what you do, why you're texting
- One direct question
- Under 160 characters

**Template:**
`Hi [Name], this is [Your Name] — I buy houses in [City] cash, as-is. Still thinking about [Address]? Reply anytime.`

### SMS 2 — Day 9 (3 days after SMS 1)
Trigger: no reply to SMS 1
- Soft value reminder, different angle
- Mention the main benefit they care about (speed, no repairs, certainty)

**Template:**
`[Name] — [Your Name] again. Close in 7 days, no repairs, no fees. If you're ready to explore, text me back or call [Phone].`

### SMS 3 — Day 12 (3 days after SMS 2)
Trigger: no reply to SMS 2
- Break-up text — leaves door open, no pressure
- Short. Respectful.

**Template:**
`Hey [Name], last text from me on [Address]. If timing ever works, I'm here. [Your Name] [Phone] — no pressure.`

## Character Count Rules
- Keep each SMS under 160 characters to avoid splitting into MMS
- Count your variables: `[Name]` = ~8 chars, `[Address]` = ~15-25 chars, `[City]` = ~8 chars
- Test in GHL preview before activating

## Platform Setup — GoHighLevel (Primary)

### Step-by-Step Workflow Build
1. Navigate to Automation → Workflows → New Workflow
2. Trigger: "Tag Added: sms-sequence" OR time-based after email drip day 5
3. Action 1: Send SMS → Template: SMS 1 → Wait 0 min
4. Add Wait step: 3 days
5. Action 2: Condition → "Has Lead Replied?" → If yes: End / If no: Continue
6. Action 3: Send SMS → Template: SMS 2
7. Add Wait step: 3 days
8. Action 4: Condition → replied check again
9. Action 5: Send SMS → Template: SMS 3
10. End workflow

### Compliance Notes
- Always include an opt-out path: "Reply STOP to opt out" on Touch 1 (GHL adds this automatically)
- Do not send SMS between 9 PM – 8 AM local time (use GHL's "Smart Send" setting)
- Honor STOP/UNSUBSCRIBE immediately — GHL handles this natively
- For cold/opted-out numbers, use voicemail drop (Slybroadcast/GHL) instead of SMS

## Integration with Email Drip
| Day | Email Touch | SMS Touch |
|-----|------------|-----------|
| 1   | Touch 1    | —         |
| 3   | Touch 2    | —         |
| 6   | Touch 3    | SMS 1     |
| 9   | —          | SMS 2     |
| 10  | Touch 4    | —         |
| 12  | —          | SMS 3     |
| 15  | Touch 5    | —         |
| 21  | Touch 6    | —         |
| 28  | Touch 7    | —         |

## Stop Conditions
- Lead replies to ANY SMS → pause sequence, flag for manual follow-up in GHL
- Lead replies "STOP" / "UNSUBSCRIBE" → GHL auto-removes from SMS, tag contact DNC-SMS
- Lead books appointment → exit all automation
- Deal closed or dead → tag "sequence-complete" or "DNC"

## Voicemail Drop Option (Upgrade)
Add a Ringless Voicemail Drop via GHL or Slybroadcast after SMS 2 for a 3-channel approach:
- Message: 20-30 second audio, casual tone
- Script: "Hey [Name], [Your Name] here. Just sent a few texts about [Address]. No pressure — just want to make sure you have all the info if you're thinking about selling. Call me at [Phone] anytime."

## Integration with Other Skills
- **Email Drip Sequence (#21):** Run SMS in parallel — different channel, same lead
- **Adaptive Follow-Up Sequencer (#23):** Replace static SMS cadence with AI-adjusted timing
- **Lead Auto-Qualifier (#4):** High-score leads get SMS + email; low-score leads get email only
- **Meeting Prep Briefing (#24):** When lead responds and books, briefing includes full touch history

## Notes
- Response rate for cold SMS in RE: typically 3-8%. That's good — these are cold leads.
- "Hi" > "Hello" — sounds more human
- Never open with your company name — lead doesn't know or care yet
- GHL tracks replies natively — use "conversation" view to see full thread
- Test your workflows in GHL's sandbox before going live
