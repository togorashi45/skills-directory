---
name: offer-letter-drip
description: Generate and manage offer letter campaigns for off-market sellers. Creates personalized offer letters (initial + 3 follow-ups) with cash, creative finance, and hybrid angles. Supports mail merge for bulk sends. Use when targeting off-market properties with direct mail or personalized letter campaigns.
---

# Offer Letter Drip — Skill #RE-COMM-02

The right letter at the right time beats cold calls every time. This skill builds complete offer letter campaigns — from initial offer through final follow-up — with different angles designed to reach sellers wherever they are emotionally and financially.

## Overview

Off-market sellers rarely respond to the first letter. A 4-touch drip across 60-90 days — with each letter approaching from a different angle — dramatically increases response rates. This skill generates all 4 letters, personalizes them per property, and schedules the send dates.

---

## Inputs Required

```
Property Info:
- Property address (street, city, state, zip)
- Owner name (first + last, or "Property Owner" if unknown)
- Estimated ARV (after repair value)
- Lead source: absentee | tax_delinquent | probate | pre_foreclosure | driving_for_dollars | code_violation | other

Offer Details:
- Cash offer price (or range)
- Creative offer price (higher, with terms)
- Preferred close timeline (e.g., "7-30 days" or "your timeline")

Your Info:
- Investor name
- Company name
- Phone number
- Website (optional)
- Mailing return address

Campaign Start Date: YYYY-MM-DD

Optional Context:
- Vacant property (yes/no)
- Known tenant situation (yes/no)
- Estimated repair condition (light/moderate/heavy)
```

---

## Process

1. **Receive property + offer inputs**
2. **Generate Letter 1** — Cash offer, direct angle (send Week 1)
3. **Generate Letter 2** — Credibility + social proof angle (send Week 3)
4. **Generate Letter 3** — Creative finance angle, higher price (send Week 6)
5. **Generate Letter 4** — Final touch, urgency + long-term relationship (send Week 10)
6. **Output all 4 letters** with send dates and mail merge fields flagged
7. **For bulk sends**: output CSV-ready mail merge format

---

## Letter Templates

---

### LETTER 1 — Cash Offer (Week 1)

```
[Date]

[OwnerFirstName] [OwnerLastName]
[OwnerMailingAddress]

Re: Your Property at [PropertyAddress]

Dear [OwnerFirstName],

My name is [InvestorName] with [CompanyName]. I'm a real estate investor 
based in [City] and I've been looking at properties in your area.

I'd like to make you a cash offer on your property at [PropertyAddress].

Here's what I'm offering:

   CASH OFFER: $[CashOfferPrice]

   • All cash — no bank financing to fall through
   • Close in as few as 7 days — or on your schedule
   • You pay zero in repairs, cleaning, or commissions
   • I handle all closing costs and paperwork

I'm not an agent. There's no listing, no showings, no strangers walking through 
your home. Just a straightforward transaction between two people.

If you're even a little curious, I'd love a quick 10-minute conversation. 
There's no obligation and no pressure.

Call or text me directly: [InvestorPhone]

Or mail back the enclosed response card. I'll call you within 24 hours.

Sincerely,

[InvestorName]
[CompanyName]
[InvestorPhone]
[InvestorEmail]
[Website]

P.S. — Even if you're not ready to sell right now, feel free to reach out. 
I work with sellers on their timeline, not mine.
```

---

### LETTER 2 — Credibility + Social Proof (Week 3)

```
[Date]

[OwnerFirstName] [OwnerLastName]
[OwnerMailingAddress]

Re: Following Up — [PropertyAddress]

Dear [OwnerFirstName],

A few weeks ago I sent you a letter about your property at [PropertyAddress]. 
I wanted to follow up in case my letter got lost — or in case the timing is 
better now.

I've been buying properties in [City/County] for [X] years. Last year alone, 
I purchased [X] homes directly from owners like you — no agents, no MLS, 
no open houses.

Here's what a few sellers have said about working with me:

   "The process was fast and easy. We closed in 10 days and I didn't 
   have to fix a thing." — [First Name], [City]

   "[InvestorName] was fair and honest. I got my price and didn't pay 
   a dime in commissions." — [First Name], [City]

My offer on [PropertyAddress] is still $[CashOfferPrice] cash.

I buy properties as-is. That means:
   ✓ No repairs required
   ✓ No cleaning out the property
   ✓ No open houses or strangers walking through
   ✓ No real estate agent commissions (saves you 5-6%)
   ✓ Close on your schedule

If you have questions or want to know more about how this works, 
I'm happy to talk — no pressure, no sales pitch.

[InvestorPhone] — call or text anytime

Sincerely,

[InvestorName]
[CompanyName]
[InvestorPhone]

P.S. — If you've already found a buyer or made other plans, 
no worries at all. I wish you the best.
```

---

### LETTER 3 — Creative Finance Angle (Week 6)

```
[Date]

[OwnerFirstName] [OwnerLastName]
[OwnerMailingAddress]

Re: A Different Option for [PropertyAddress]

Dear [OwnerFirstName],

I've reached out twice about [PropertyAddress]. I want to share something 
different this time — because a straight cash offer isn't always the best 
fit for every seller.

I also buy properties on terms. That means I can often pay you MORE 
than a cash offer — just structured differently.

Here are a few options beyond straight cash:

OPTION 1 — SELLER FINANCING
   Price: $[CreativeOfferPrice]
   I make monthly payments directly to you (like a mortgage).
   You become the bank. Often results in more money over time + 
   possible tax advantages.

OPTION 2 — SUBJECT-TO
   I take over your existing mortgage payments.
   You get relief from the payment immediately.
   Great if you're behind or just want out.

OPTION 3 — LEASE OPTION
   I lease the property now with an option to buy later.
   You get monthly income while we lock in your sale price today.

OPTION 4 — CASH (still available)
   $[CashOfferPrice] — close in 7-14 days, no conditions.

There's no wrong answer. The best option depends on your goals — 
whether that's maximum price, fastest close, monthly income, 
or tax strategy.

I'm happy to walk you through any of these in a 15-minute call.

[InvestorPhone]

Sincerely,

[InvestorName]
[CompanyName]
[InvestorPhone]

P.S. — These creative options aren't available everywhere. 
I only offer them to sellers I've already been in conversation with.
```

---

### LETTER 4 — Final Touch / Long-Term (Week 10)

```
[Date]

[OwnerFirstName] [OwnerLastName]
[OwnerMailingAddress]

Re: My Last Letter About [PropertyAddress]

Dear [OwnerFirstName],

This is the last letter I'll send you about [PropertyAddress] — 
for now.

I don't want to be a nuisance. I just want to make sure you know 
the door is open.

Here's where things stand:

   My cash offer: $[CashOfferPrice]
   Creative offer: up to $[CreativeOfferPrice] with terms
   Timeline: whenever works for you

If you ever decide to sell — now, 6 months from now, or 2 years from now — 
I'd like to be your first call. No agents, no commissions, no hassle.

I've helped [X] sellers in [City] over the past [X] years. 
I'm not going anywhere.

Keep this letter. My number is below.

And if you know anyone else — a neighbor, a family member, a friend — 
who might want a fast, easy sale, I'll pay you a $500 referral fee 
if it turns into a closed deal.

Thank you for your time, [OwnerFirstName]. 
I genuinely hope things are going well for you.

[InvestorName]
[CompanyName]
[InvestorPhone]
[InvestorEmail]

--- CUT HERE ---

YES, I'm interested in selling. Call me: ___________________

MAYBE LATER — Keep my info on file. (Check here) □

I KNOW SOMEONE who might sell. Their name/number: ___________________
```

---

## Send Schedule

| Letter | Angle | Send Date | Notes |
|--------|-------|-----------|-------|
| Letter 1 | Cash offer, direct | Campaign Start | First impression — clean and simple |
| Letter 2 | Credibility, social proof | Start + 14 days | Reinforce trust, handle doubts |
| Letter 3 | Creative finance, higher price | Start + 42 days | New angle, new reason to respond |
| Letter 4 | Final, long-term, referral | Start + 70 days | Nurture + referral ask |

---

## Mail Merge Format (Bulk Sends)

For bulk campaigns, output a CSV with these columns:
```
OwnerFirstName, OwnerLastName, OwnerMailingAddress, PropertyAddress, CashOfferPrice, CreativeOfferPrice, City, InvestorName, CompanyName, InvestorPhone, InvestorEmail, SendDate_L1, SendDate_L2, SendDate_L3, SendDate_L4
```

---

## Output Format

```
=== OFFER LETTER CAMPAIGN: [PropertyAddress] ===
Owner: [OwnerName]
Lead Source: [Source]
Cash Offer: $[Amount]
Creative Offer: $[Amount]
Campaign Start: [Date]

--- SEND SCHEDULE ---
Letter 1 (Cash): [Date]
Letter 2 (Credibility): [Date]
Letter 3 (Creative): [Date]
Letter 4 (Final): [Date]

--- LETTER 1 ---
[Full letter text — ready to print and mail]

--- LETTER 2 ---
[Full letter text]

--- LETTER 3 ---
[Full letter text]

--- LETTER 4 ---
[Full letter text]

--- MAIL MERGE ROW ---
[CSV row for bulk mail system]

=== END ===
```

---

## Usage Commands

```
# Single property campaign
"Generate offer letter campaign for 123 Main St, owner John Smith, 
cash offer $85,000, creative offer $105,000, campaign start 2026-04-07"

# Bulk campaign (provide CSV or list)
"Generate offer letters for this list: [paste property data]"

# Single letter only
"Write Letter 3 (creative finance) for Jane Doe at 456 Oak Ave, 
cash $72,000, creative $90,000"

# Specific lead source angle
"Generate Letter 1 for a probate property — owner is the heir, 
not the original owner. Adjust tone accordingly."
```

---

## Lead Source Tone Adjustments

| Source | Tone Adjustment |
|--------|----------------|
| Absentee owner | Matter-of-fact, focus on burden relief |
| Tax delinquent | Empathetic, focus on resolution + fresh start |
| Probate / heir | Compassionate, acknowledge complexity |
| Pre-foreclosure | Urgent but not alarmist, focus on options |
| Driving for dollars | Assume vacancy/distress, offer solutions |
| Code violation | Acknowledge hassle, offer easy out |
| FSBO | Acknowledge their effort, explain advantages of direct sale |

---

## Notes

- Letters should be printed on letterhead when possible
- Handwritten fonts or actual handwriting on envelopes increases open rates
- Yellow letters (handwritten on yellow paper) test well for first touch
- Include a response card or postage-paid envelope in Letter 1 and Letter 4
- Never mention specific dollar amounts owed to the county or lender in the letter
- Always include opt-out language: "If you'd prefer not to receive letters, reply to this address and I'll remove you from my list."
