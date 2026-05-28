# Appointment Setter — Skill #44

## Description
Qualify inbound seller inquiries and book appointments. Takes raw lead data (form fills, call notes, texts) and outputs a qualification decision plus a formatted booking message with Calendly link.

## When to Use
- New seller lead comes in from any channel (web form, cold call, referral, SMS)
- Need to quickly triage whether a lead is worth an appointment
- Drafting confirmation texts or emails post-booking

## Inputs
- Seller name and contact info
- Property address
- Lead source (web, cold call, referral, PPC, direct mail)
- Any notes from initial contact (condition, motivation, timeline)
- Your Calendly/booking link (default: https://calendly.com/jakemck/hiring-interview — update with seller appointment link)

## Outputs
- Qualification score: Hot / Warm / Cold with reasoning
- Recommended next action (book now, follow up in X days, disqualify)
- Booking message (SMS and email versions)
- Confirmation text to send after booking

## Steps

### Step 1 — Qualify the Lead
Paste lead info and use this prompt:

```
You are a real estate acquisition assistant. Review this seller lead and score it:

Seller: [name]
Property: [address]
Source: [lead source]
Notes: [any notes from call/form]

Score as Hot / Warm / Cold based on:
- Motivation (job loss, divorce, inherited, behind on payments = high)
- Timeline (ASAP or within 30 days = high)
- Condition (major repairs needed = seller more flexible)
- Equity (enough room for a discount = deal possible)

Output:
1. Score (Hot/Warm/Cold) with 2-sentence reasoning
2. Recommended action
3. One clarifying question to ask if warm/unclear
```

### Step 2 — Generate Booking Message
Use this prompt:

```
Write a short, friendly SMS (under 160 chars) and email to book an appointment with this seller:

Name: [seller name]
Property: [address]
Tone: Warm, professional, not pushy
Booking link: [your calendly link]

SMS: Keep it under 160 characters. Include first name and link.
Email subject line: Quick next step on [address]
Email body: 3-4 sentences max. Value-focused. End with CTA to book.
```

### Step 3 — Confirmation Text
After seller books, send this:

```
Generate a confirmation text (under 160 chars) for:
- Seller name: [name]
- Appointment date/time: [date/time]
- Your name: Jake

Include: appointment time, what to expect ("quick 15-min call to learn about your situation"), and a friendly sign-off.
```

## Qualification Criteria Reference

| Signal | Hot | Warm | Cold |
|--------|-----|------|------|
| Timeline | <30 days | 1-3 months | 6+ months |
| Motivation | High (foreclosure, divorce) | Moderate (relocation, upgrade) | Low (just curious) |
| Equity | 20%+ below ARV | 10-20% | <10% |
| Condition | Distressed | Average | Good/updated |
| Responsiveness | Immediate | Same day | Delayed |

## Scripts

### Calendar Link Formatter
When sending booking link, always include:
- First name personalization
- Specific property address reference
- Time zone (MST) if cross-market

### Disqualify Script
If Cold: "Hi [name], thanks for reaching out on [address]. Based on what you've shared, I don't think we'd be the right fit right now — but I'll keep your info in case things change. Best of luck!"

## Notes
- Default appointment duration: 15-20 min discovery call
- Hot leads → call first, text booking link as backup
- Always confirm within 1 hour of booking
- Track lead source in GHL CRM for ROI attribution
