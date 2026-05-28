# Lead Auto-Qualifier — Skill #4

## Description
Qualify incoming real estate seller leads using a structured scoring rubric. Evaluates motivation, timeline, equity, and property condition to prioritize follow-up and route leads appropriately. Works from intake call notes, text messages, web form submissions, or CRM data.

## When to Use
- New inbound lead arrives (call, text, web form, referral)
- Pulling a list of unqualified leads from CRM for batch scoring
- Deciding which leads to prioritize for callbacks today
- Screening leads before booking appointments

## Inputs
- Lead source (who referred or where they came from)
- Seller name and property address
- Raw notes from initial contact (call transcript, text thread, form data)
- Any known property details (beds/baths, condition, estimated value, mortgage balance)

## Outputs
- Lead score (0–100) with grade (A/B/C/D)
- Qualification breakdown by LPMAMA criteria
- Recommended next action (book appointment, drip follow-up, disqualify, wholesale vs. creative finance flag)
- CRM-ready summary (one paragraph, field-mapped)

## LPMAMA Scoring Framework

Use this framework to score each dimension (0–4 per category, max 28 points raw → normalized to 100):

| Category | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **Location** | Out of market | Fringe market | Secondary market | Primary market | Core target zip |
| **Property** | Commercial/land | Needs major demo | Heavy rehab | Light rehab | Turnkey/rental ready |
| **Motivation** | Just exploring | Someday seller | Wants to sell | Needs to sell | Must sell now |
| **Asking Price** | Way over ARV | 20%+ over MAO | 10% over MAO | At MAO | Under MAO |
| **Mortgage/Equity** | Underwater | 0–10% equity | 10–25% equity | 25–50% equity | 50%+ or free/clear |
| **Appointment** | Refuses | Vague/maybe | Future date | Within 2 weeks | Wants to meet ASAP |
| **Agent** | Listed/under contract | Considering listing | Expired/FSBO | Past list attempt | No agent, direct |

**Score Grades:**
- 85–100: A-Lead (hot — book appointment immediately)
- 70–84: B-Lead (warm — follow up within 24h)
- 50–69: C-Lead (cool — enter drip sequence)
- Below 50: D-Lead (disqualify or long-term nurture)

## Steps

1. **Parse input** — Extract all available LPMAMA data points from raw notes
2. **Score each dimension** — Use rubric above; if unknown, score conservatively (1–2)
3. **Calculate total** — Sum raw scores → multiply by (100/28) → round to nearest whole number
4. **Assign grade** — A/B/C/D per thresholds above
5. **Flag deal type** — Does equity + motivation suggest wholesale, subject-to, or seller finance?
6. **Write CRM summary** — One paragraph, plain language, field-ready
7. **Recommend next action** — Be specific (e.g., "Book appointment this week, seller must sell by April 1")

## Example Prompts

**Qualify a single lead:**
> "Qualify this lead. Seller called about their house at 123 Main St, Lubbock TX. Said they inherited it, haven't been there in 6 months, house needs work (roof, kitchen), they owe about $40k and think it's worth $120k. Wants to 'get rid of it' but hasn't named a price. Open to meeting next week."

**Batch qualify from CRM export:**
> "Here are 8 leads from my CRM with notes. Score each using LPMAMA, give me a ranked list with grades and recommended next actions."

**Flag creative finance opportunities:**
> "Score this lead and flag if it's a candidate for subject-to or seller finance. Seller is current on payments, free-and-clear in 5 years, just wants monthly income."

## CRM Output Format

```
LEAD SCORE: [XX/100] — Grade: [A/B/C/D]
NAME: [Seller Name]
ADDRESS: [Property Address]
DEAL TYPE FLAG: [Wholesale / Subject-To / Seller Finance / Retail / Disqualify]
MOTIVATION: [1-sentence summary]
NEXT ACTION: [Specific action + timing]
NOTES: [1 paragraph CRM summary]
```

## Scripts

- `scripts/lpmama-scorer.md` — Scoring rubric quick reference (printable)
- `scripts/crm-output-formatter.md` — Field mapping for ClickUp / GHL / Podio

## Integration Notes
- Works natively with GHL (GoHighLevel) — output maps to contact fields
- ClickUp: create task in "Lead Pipeline" list with score in title
- For voice transcripts: pipe through audio-insights skill first, then qualify
