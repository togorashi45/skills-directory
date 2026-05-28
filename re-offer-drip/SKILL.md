---
name: offer-letter-drip
description: Generate automated offer letter campaigns for distressed property owners. Creates personalized mail merge letters with motivating copy, sent on a drip schedule. Use when targeting off-market sellers, pre-foreclosures, absentee owners, or probate lists.
---

# Offer Letter Drip — Skill #41

Generate personalized, high-converting offer letters for distressed property owners on a drip schedule.

## What This Skill Does

Given a list of property owners and their situation, this skill:
1. Generates personalized offer letter copy for each owner type
2. Creates a 3-touch drip schedule (letter 1 → letter 2 → final notice)
3. Formats letters for print or direct mail service
4. Produces a mail merge template for batch sends

## Target Audiences & Letter Types

| Owner Type | Emotional Driver | Key Message |
|------------|-----------------|-------------|
| Pre-foreclosure | Fear / relief | "Avoid foreclosure — get cash, protect your credit" |
| Absentee owner | Burden removal | "Turn that headache property into cash" |
| Probate/Inherited | Overwhelm | "We handle everything — you just sign" |
| Code violation | Embarrassment + fear | "Sell as-is, we handle the repairs" |
| Divorce/Estate | Time pressure | "Fast, private, no showings" |
| Long-time owner (equity) | Curiosity / windfall | "Your property may be worth more than you think" |

## Drip Schedule

```
Letter 1 — Week 1: Introduction + soft offer
Letter 2 — Week 3: Follow-up + social proof
Letter 3 — Week 6: Final notice / urgency
```

## Letter Templates

### Letter 1 — Pre-Foreclosure (Introduction)

```
[Date]

[Owner Name]
[Property Address]
[City, State ZIP]

RE: Your Property at [Address]

Dear [First Name],

My name is [Agent Name], and I work with homeowners in [County] who are facing difficult situations with their properties.

I understand you may be dealing with some challenges related to [Address]. I'm not here to judge — I've helped dozens of families in similar situations find a path forward.

Here's what I can offer:

✓ Cash offer within 24 hours
✓ Close in as little as 7 days — or on your timeline
✓ Buy as-is — no repairs, no cleaning
✓ Zero commissions or fees
✓ We handle all closing costs

You're under no obligation. I just want you to know there's an option available.

Call or text me at [Phone], or visit [Website] to get started.

Respectfully,

[Agent Name]
[Company]
[Phone] | [Email]
[License #]

P.S. — If you've already resolved this situation, please disregard this letter. But if you know someone in a similar situation, please pass this along.
```

### Letter 2 — Follow-Up + Social Proof

```
[Date]

[Owner Name]
[Property Address]

Dear [First Name],

I reached out a few weeks ago about your property at [Address]. I haven't heard back, so I wanted to try once more.

Since my last letter, I've helped [X] homeowners in [City/County] sell quickly and move on with their lives. Here's what one of them said:

"[Agent] made the whole process simple. We had cash in hand in 8 days. I wish I'd called sooner." — [First Name], [City]

If you're ready to explore your options, I'm still here. No pressure. No obligation.

Call or text: [Phone]
Email: [Email]

Warm regards,
[Agent Name]
[Company]
```

### Letter 3 — Final Notice / Urgency

```
[Date]

[Owner Name]
[Property Address]

FINAL NOTICE

Dear [First Name],

This is my last letter regarding [Address].

I've reached out twice. I don't want to keep bothering you. But I also don't want you to miss an option that could genuinely help.

If you're ready to sell — even if the home needs repairs, even if there are liens, even if it's complicated — I can still help.

After this, I'll close your file. But if you ever want to revisit this, keep my number:

[Agent Name]: [Phone]

I wish you all the best.

[Agent Name]
```

## Usage

When user has a list of property owners, ask:
1. Owner type (pre-foreclosure / absentee / probate / etc.)
2. Property address(es)
3. Do you have names? (personalization level)
4. Sending yourself (print + mail) or using a service like Click2Mail / PostcardMania?

Then produce:
- Mail merge template (CSV-ready for mail service)
- All 3 letters with variables filled
- Recommended send dates

## Mail Merge CSV Format

```csv
FirstName,LastName,Address,City,State,Zip,OwnerType,AgentName,AgentPhone,AgentEmail,Date
John,Smith,123 Main St,Lubbock,TX,79401,pre-foreclosure,Jake McKinney,806-340-1345,jake@rspur.com,March 2026
```

## Mail Services

- **Click2Mail** (click2mail.com) — print + mail, integrates CSV
- **PostcardMania** — postcards + letters, good targeting
- **Yellow Letters Complete** — handwritten-look letters
- **Printingforless.com** — bulk print, self-mail

## Notes

- Use first name only in salutation — feels more personal
- Handwritten envelope font increases open rates by ~30%
- Yellow envelope or cardstock envelope outperforms standard white
- Do not include offer price in letter — it anchors low; call to get the number
- Track response rate per campaign in GHL or spreadsheet
- USPS Every Door Direct Mail (EDDM) — good for neighborhood-wide campaigns (~$0.22/piece)
