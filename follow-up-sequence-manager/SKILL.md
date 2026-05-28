---
name: follow-up-sequence-manager
description: Manage multi-touch follow-up sequences for real estate leads. Generates timed messages (email, SMS, voicemail scripts) at Day 1, 3, 7, 14, 30, 60, 90 intervals. Supports seller, buyer, and agent sequence types. Tracks stage, supports pause/resume. Use when you need to build or continue a follow-up campaign for any lead type.
---

# Follow-Up Sequence Manager — Skill #RE-COMM-01

Never let a lead go cold. This skill builds and manages multi-touch follow-up sequences with the right message, on the right channel, at the right time.

## Overview

Most deals close on follow-up 5-12. The investors who win are the ones who stay in front of sellers without being pushy. This skill generates complete message sequences across email, SMS, and voicemail for every lead type — and tracks exactly where each lead is in their sequence.

---

## Inputs Required

```
Contact Info:
- First name / Last name
- Phone number
- Email (if available)
- Property address

Lead Source:
- absentee_owner | tax_delinquent | probate | pre_foreclosure | driving_for_dollars | referral | inbound | agent | fsbo | expired

Initial Contact Date: YYYY-MM-DD

Sequence Type:
- seller (off-market motivated seller)
- buyer (cash buyer / investor)
- agent (referral agent relationship)

Current Stage (for resume):
- new | day1 | day3 | day7 | day14 | day30 | day60 | day90 | paused | closed | dead

Special Notes (optional):
- Any seller-specific context (inherited, divorce, moving, behind on taxes, etc.)
```

---

## Process

1. **Identify sequence type** — seller, buyer, or agent
2. **Determine current stage** — new lead starts at Day 1; resuming lead picks up from last completed stage
3. **Generate next action** — channel (email/SMS/VM) + message draft
4. **Output full sequence** when requested, or just the next touch
5. **Track stage progression** — log completed touches, advance to next interval

---

## Sequence Schedules

### Seller Sequence (Off-Market)
| Stage | Day | Channel | Tone |
|-------|-----|---------|------|
| Initial | Day 0 | SMS or Cold Call | Curiosity + credibility |
| Touch 2 | Day 1 | Voicemail drop | Brief, no pressure |
| Touch 3 | Day 3 | SMS | Value + social proof |
| Touch 4 | Day 7 | Email | Detailed offer context |
| Touch 5 | Day 14 | Voicemail | Urgency + flexibility |
| Touch 6 | Day 30 | SMS | Check-in, situation change |
| Touch 7 | Day 60 | Email | New angle (creative finance) |
| Touch 8 | Day 90 | SMS + Email | Final reach, long-term |

### Buyer Sequence (Cash Buyer)
| Stage | Day | Channel | Tone |
|-------|-----|---------|------|
| Initial | Day 0 | SMS or Email | Deal-first, fast |
| Touch 2 | Day 1 | Email | Full deal details |
| Touch 3 | Day 3 | SMS | Any questions? |
| Touch 4 | Day 7 | Phone call prompt | Relationship build |
| Touch 5 | Day 14 | Email | New deal available |
| Touch 6 | Day 30 | Email | Market update + deals |

### Agent Sequence (Referral Partner)
| Stage | Day | Channel | Tone |
|-------|-----|---------|------|
| Initial | Day 0 | Email | Professional intro |
| Touch 2 | Day 3 | Email | Value add (resource) |
| Touch 3 | Day 7 | Phone call prompt | Quick intro call |
| Touch 4 | Day 14 | Email | Recent deal example |
| Touch 5 | Day 30 | Email | Check-in |
| Touch 6 | Day 60 | Email | Market insight |
| Touch 7 | Day 90 | Email/call | Stay top of mind |

---

## Message Templates — Seller Sequence

### Day 1 — SMS (Post Initial Contact)
```
Hi [FirstName], this is [YourName]. I reached out about your property at [Address]. 
Just wanted to make sure you got my message. Happy to answer any questions — no pressure at all. 
Would a quick call this week work? — [YourName] [YourPhone]
```

### Day 1 — Voicemail Script
```
"Hey [FirstName], this is [YourName] — I left you a note about [Address]. 
I buy properties in [City] as-is, cash, quick close. No agents, no fees to you. 
Just wanted to introduce myself in case the timing ever makes sense. 
Give me a call back at [YourPhone] whenever you have a few minutes. No pressure at all. 
Talk soon — [YourName]."
```

### Day 3 — SMS
```
Hi [FirstName] — [YourName] again about [Address]. 
Just closed on a property nearby last month — paid cash, closed in 12 days. 
If you've ever thought about selling without the hassle of repairs or showings, I'd love to chat. 
[YourPhone]
```

### Day 7 — Email
```
Subject: Cash offer for [Address] — your timeline, your terms

Hi [FirstName],

I've been trying to reach you about [Address]. I want to be straightforward with you — 
I'm a real estate investor in [City] and I buy properties as-is for cash. No repairs needed, 
no agent fees, and I work on your timeline.

Here's what I can offer:
• Cash offer — no financing to fall through
• Close in as few as 7 days (or whenever works for you)
• You pay zero in repairs, cleaning, or commissions
• I handle all the paperwork

I'm not here to lowball you or pressure you into anything. I just want to see if there's a 
number that works for both of us.

If you're even slightly curious, a 10-minute call costs you nothing. 

Reply to this email or call/text me at [YourPhone].

[YourName]
[YourCompany]
[YourPhone]

P.S. — Even if the timing isn't right now, I'd love to stay in touch. Circumstances change. 
I'm always buying.
```

### Day 14 — Voicemail Script
```
"Hey [FirstName], [YourName] here again about [Address]. 
I know I've reached out a few times — I promise I'm not going to keep bugging you. 
I just want to make sure you know the door is open if you ever want to talk about your options. 
Cash, fast close, zero repairs. I work around your schedule. 
Call or text me at [YourPhone] whenever it makes sense. Take care."
```

### Day 30 — SMS
```
Hi [FirstName] — [YourName] here. It's been about a month since I reached out about [Address]. 
Sometimes situations change. If anything's shifted and you'd consider selling, I'm still 
actively buying in [City]. Cash, as-is, fast. — [YourPhone]
```

### Day 60 — Email
```
Subject: Different option for [Address] — not just a cash offer

Hi [FirstName],

I've reached out a few times about [Address] and I respect that the timing may not be right 
for a straight cash sale.

I wanted to mention — I'm not just a cash buyer. I work with sellers on creative arrangements too:

• Seller financing (you get monthly payments, often at a better price)
• Subject-to (I take over your existing mortgage)
• Lease-option (rent with option to buy later)
• Delayed closing (we lock in a price today, close when you're ready)

Sometimes these structures work better than a straight cash sale — especially if you're not 
in a hurry but you're open to eventually selling.

Worth a 10-minute conversation? No obligation.

[YourName]
[YourPhone]
```

### Day 90 — SMS + Email
```
SMS:
Hey [FirstName] — [YourName], one last check-in on [Address]. 
Still buying in [City] if you ever want to explore options. 
I'll keep your number in case anything changes on my end too. [YourPhone]

Email Subject: Still here if you ever want to talk — [Address]

Hi [FirstName],

This is my last reach-out for a while — I don't want to be a nuisance.

If you ever decide you want to sell [Address] — cash, creative, or any other way — 
I'm your first call. I buy in [City] regularly and I keep my word.

My number: [YourPhone]
Email: [YourEmail]

I'll keep you in my database and if I have buyers looking for exactly what you have, 
I'll reach out. Hope things are going well.

[YourName]
```

---

## Message Templates — Buyer Sequence

### Day 1 — SMS
```
Hey [FirstName] — [YourName] here. I have a deal in [City] that might fit your criteria. 
[ARV] ARV, [AskingPrice] asking, needs work. Want details? — [YourPhone]
```

### Day 1 — Email
```
Subject: Deal alert — [Address] | [ARV] ARV | [AskingPrice]

[FirstName],

New deal just hit my list:

Address: [Address]
ARV: [ARV]
Asking: [AskingPrice]
Repairs Est.: [RepairEstimate]
Potential Profit: [PotentialProfit]
Close By: [CloseDate]

Photos: [PhotoLink]
Full underwriting: [UnderwritingLink]

Let me know if you want to see it or have questions. First come, first served.

[YourName]
[YourPhone]
```

### Day 3 — SMS
```
[FirstName] — following up on [Address]. Had interest but still available. 
Any questions before it's gone? — [YourName]
```

---

## Message Templates — Agent Sequence

### Day 3 — Email (Value Add)
```
Subject: Something useful for you — [City] investor buyer criteria

Hi [AgentName],

Following up on my earlier email. Thought I'd share something useful instead of just 
asking for your time.

Here's exactly what I buy:
• ARV $100K–$500K in [City/County]
• Properties needing light to heavy rehab
• Sellers who want speed over top dollar
• Estate sales, divorces, relocations, tired landlords

I close cash in 7-14 days and I never kill deals over small inspection items.

If you come across anything like this — even a listing you're about to take that needs 
a backup plan — I'd love to be your first call.

[YourName]
[YourPhone]
```

---

## Output Format

When generating the **next action**, output:

```
=== FOLLOW-UP SEQUENCE: [LeadName] ===
Property: [Address]
Lead Source: [Source]
Sequence Type: [Seller/Buyer/Agent]
Current Stage: [Stage]
Next Touch: Day [X] — [Channel]
Send Date: [Date based on initial contact + interval]

--- MESSAGE DRAFT ---
[Full message ready to send — personalized with lead details]

--- SEQUENCE STATUS ---
Completed: [list of completed touches]
Remaining: [list of future touches]
Stage Command: Update to [next_stage] after sending

=== END ===
```

---

## Stage Tracking Commands

Use these in your prompt to control the sequence:

```
# Start new sequence
"Start seller sequence for [Name] at [Address], source: absentee, initial contact: 2026-04-01"

# Get next touch
"What's the next follow-up for [Name] at [Address]? Last touch: Day 7"

# Generate specific touch
"Generate Day 30 SMS for [Name] — seller, absentee owner, inherited property"

# Pause sequence
"Pause sequence for [Name] — seller said call back in 6 weeks"

# Resume sequence
"Resume sequence for [Name] — picking back up from Day 30"

# Mark as closed/dead
"Mark [Name] dead — not interested, taken off list"

# Bulk sequence
"Generate Day 7 emails for: [Name1 / Address1], [Name2 / Address2], [Name3 / Address3]"
```

---

## Personalization Variables

Always replace these in templates:
- `[FirstName]` — lead's first name
- `[Address]` — property address
- `[City]` — your market city
- `[YourName]` — your name
- `[YourPhone]` — your direct number
- `[YourEmail]` — your email
- `[YourCompany]` — your company name
- `[LeadSource]` — how you found them (optional context)

Optional context boosters:
- Inherited property → "I know dealing with an inherited property can be complicated..."
- Tax delinquent → "I work with owners who need to resolve tax situations quickly..."
- Pre-foreclosure → "I help homeowners avoid foreclosure and protect their credit..."
- Divorce → "I work discreetly with sellers going through transitions..."

---

## Notes

- **Never use the word "lowball"** in any message
- **Never mention their specific financial distress** (tax amounts, foreclosure dates) in first touches
- **Always include opt-out language** in email sequences (legal requirement)
- SMS messages should stay under 160 characters when possible
- Voicemail scripts should run 25-35 seconds at normal pace
- If seller engages at any point, stop the automated sequence and go manual
