# Skill: SMS Campaign Manager (#45)

## Description
Design and execute bulk SMS campaigns for real estate investors with full TCPA compliance, opt-out management, and drip sequences. Use when you need to reach motivated sellers, cash buyers, or leads at scale via text message.

**Triggers on:** SMS campaign, text blast, drip text, TCPA compliance, bulk SMS, text sequence, opt-out list

## Inputs
- **Campaign type:** Cold outreach, warm follow-up, buyer blast, or drip sequence
- **Contact list:** CSV or paste of names/numbers (first name + phone minimum)
- **Message goal:** Appointment, callback, interest gauge, offer notification
- **Property/area details:** If targeting specific property types, zip codes, or list segments
- **Existing opt-outs:** List of numbers to exclude

## Outputs
- Complete SMS message sequence (with all variants)
- TCPA compliance checklist for the campaign
- Opt-out management language and process
- Drip schedule (Day 0, Day 3, Day 7, Day 14...)
- A/B test variants for opening messages
- Recommended send windows (time + day of week)

## Steps

### Step 1 — Audience & Goal Clarity
Ask (or extract from context):
- Who are we texting? (sellers, buyers, realtors, tenants)
- What's the one action we want them to take?
- Is this a new list or warm/prior contact?
- Have they opted in before?

### Step 2 — TCPA Compliance Check
Before drafting anything, confirm:
- [ ] Contacts are NOT on the National Do Not Call Registry (or are prior business contacts)
- [ ] Message identifies the sender ("Reply STOP to opt out")
- [ ] No automated texts before 8 AM or after 9 PM local time
- [ ] Opt-out requests are honored within 24 hours
- [ ] If using an auto-dialer/bulk platform: written consent required for cold lists
- **Safest path for cold lists:** Use a P2P (peer-to-peer) platform like Launch Control, Batch SMS, or REISift

### Step 3 — Message Drafting

**Opening message formula (under 160 chars):**
```
Hi [First Name], this is [Your Name] — I buy houses in [City]. 
Interested in a fast, fair offer on [Address/your property]? 
Reply YES or call [Number]. Reply STOP to opt out.
```

**Warm follow-up (Day 3):**
```
[First Name], still interested in selling? No agents, no fees, 
we close on your timeline. Reply STOP to opt out.
```

**Value-add (Day 7):**
```
[First Name] — if you're open to it, I can make a cash offer 
in 24 hrs. No obligation. Call/text [Number]. Reply STOP to opt out.
```

**Last touch (Day 14):**
```
Last one from me, [First Name]. If timing ever works, I'm here. 
[Your Name] [Number]. Reply STOP to opt out.
```

### Step 4 — Drip Sequence Structure
| Day | Message | Action If Reply |
|-----|---------|-----------------|
| 0   | Initial outreach | → Book call or respond |
| 3   | Follow-up #1 | → Route to pipeline |
| 7   | Follow-up #2 | → Note in CRM |
| 14  | Final touch | → Move to 30-day nurture |

### Step 5 — A/B Testing
Run two variants of your Day 0 message:
- **Version A:** Direct offer mention
- **Version B:** Curiosity-based ("Quick question about your property...")

Track reply rate over 48 hours. Promote winner to full list.

### Step 6 — Platform Setup
Recommended platforms for real estate SMS:
- **Launch Control** — Built for RE investors, P2P, TCPA-friendly
- **Batch SMS** — RE-focused, list management, skip trace integration  
- **REISift** — CRM + SMS combined
- **SimpleTexting** — More general, good for buyer lists
- **Twilio** — Custom API integration (requires dev setup)

### Step 7 — Opt-Out Management
- All opt-outs must be removed from all lists immediately
- Maintain a master opt-out list in your CRM
- Export opt-outs monthly and deduplicate against new lists before import

## Example Prompts

**Draft a cold outreach SMS campaign for absentee owner list in Lubbock, TX:**
> "Draft a 4-touch SMS drip for absentee owners in 79401-79416 zip codes. Goal is to get a callback or YES reply. Keep it under 160 chars each. Include TCPA opt-out language."

**Create a buyer blast for a wholesale deal:**
> "I have a 3/2 deal in [City] at $85k, ARV $140k. Write 3 SMS variants to send to my cash buyer list. Short, punchy, with deal highlights."

**Build a follow-up sequence for dead leads:**
> "I have 200 leads who didn't respond in 90 days. Build a re-engagement SMS sequence to try to get them talking again."

## Scripts

### opt-out-tracker.md
Keep a running list in this format:
```
PHONE NUMBER | DATE OPTED OUT | LIST SOURCE
5551234567   | 2026-03-01     | Lubbock Absentees Q1
```

### send-time-guide.md
- **Best days:** Tuesday, Wednesday, Thursday
- **Best times:** 10 AM–12 PM and 5 PM–7 PM (contact's local time)
- **Avoid:** Mondays (high resistance), Friday afternoons, weekends (unless warm)

## Notes
- Never send more than 4 touches per lead per 30 days
- Always personalize with first name — generic blasts get flagged
- Track KPIs: Reply rate (target 5-15%), Appointment rate (target 2-5%)
- Laws vary by state — check local regulations for wholesaling/RE marketing
