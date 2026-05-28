# Day-Count Tracker & Expired Listing Alert Parser

## Expired Listing Record Format

Track each expired listing in this format (ClickUp task, Notion row, or CSV):

```
Address: 123 Main St, Lubbock TX 79401
Original List Price: $185,000
List Date: 2026-01-15
Expiration Date: 2026-03-15
Days on Market (before expiry): 59
Days Since Expiry: [auto-calculate from today]
Price Reductions: 2 (from $195k → $189k → $185k)
Agent: Jane Doe Realty (do NOT contact agent)
Seller Name: John Smith [from skip trace]
Seller Phone: 806-555-1234
Seller Email: jsmith@email.com
Outreach Status: Day 0 — Not contacted
Motivation Score: 3/5
Notes: Price reduced twice, short DOM suggests overpriced, possible equity play
```

## Urgency Scoring

Score each expired listing 1–5:

| Signal | Points |
|---|---|
| DOM before expiry > 90 days | +2 |
| DOM before expiry 60–90 days | +1 |
| Price was reduced 2+ times | +2 |
| Price was reduced once | +1 |
| Days since expiry < 7 (fresh) | +2 |
| Days since expiry 7–30 | +1 |
| High estimated equity (>40%) | +1 |
| Re-expired (was listed before) | +2 |

**Score 5+:** Contact immediately. Top priority.
**Score 3–4:** Contact within 48 hours.
**Score 1–2:** Add to weekly batch.

## Outreach Sequence

**Day 0 (expiration day or next day):**
Send handwritten-style letter or postcard.

> "Hi [Name], I noticed your home at [Address] recently came off the market. I work with sellers in [City] who need a fast, as-is solution. If you're still open to selling, I'd love to make you a fair cash offer this week. No agents, no repairs, no hassle. Call/text me at [your number]."

**Day 3:**
Phone call. If voicemail:
> "Hi [Name], this is [Your Name], I'm a local real estate investor. I sent you a note about [Address] a few days ago. I have cash buyers ready and could close in as little as 2 weeks. Call me back at [number] — I'd love to chat."

**Day 7:**
Follow-up text (if phone available):
> "Hey [Name] — [Your Name] again about [Address]. Still available to make a cash offer if you're open to it. No pressure, just want to help if the timing is right. Reply anytime."

**Day 14:**
Final letter — "Last chance" framing with credibility:
> "I've helped [X] sellers in [City] get out of situations just like yours. If you're still looking for a solution, this is my last outreach. My offer stands — call me at [number]."

## Alert Parser Instructions

When pulling expired listings from your MLS source (PropStream, BatchLeads, REDX, etc.):

1. Export CSV with: Address, List Price, List Date, Expiration Date, DOM, Agent Name
2. Filter: Expiration Date within last 90 days
3. Remove: Commercial, land, condos (unless you buy those)
4. Sort by: Days Since Expiry ASC (freshest first)
5. Skip trace all names before outreach (use skip-trace-bot skill)
6. Score urgency using rubric above
7. Upload batch to GHL or ClickUp with "Expired Lead" tag
