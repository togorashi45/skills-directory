# Expired Listings Hunter — Skill #6

## Description
Find and pursue expired, withdrawn, and cancelled MLS listings — sellers who tried to sell through an agent and failed. These are high-motivation leads who are often frustrated, time-pressured, and open to alternative solutions. This skill manages the full workflow: finding expired listings, tracking days since expiration, and running a structured outreach sequence.

## When to Use
- Building your weekly prospecting list
- Looking for motivated sellers who've already proven intent (listed = wanted to sell)
- Targeting frustrated sellers before they relist with a new agent
- Finding properties that didn't qualify for retail financing (condition, title issues)

## Inputs
- Target market (city/county/zip codes)
- Property type filters (SFR, duplex, condo)
- Price range
- Expiration date range (typically last 30–90 days for hottest leads)
- Your pitch angle (cash offer, creative finance, as-is purchase)

## Outputs
- Ranked list of expired listings with: address, original list price, DOM before expiry, expiration date, days since expired
- Motivation scoring (days since expired + DOM + price history = urgency signal)
- Outreach sequence: Day 1 letter/postcard, Day 3 call, Day 7 follow-up
- Skip trace ready: seller name + property address for lookup

## Why Expired Listings Work

Sellers who listed and didn't sell:
1. **Already motivated** — they took the step of listing; they want out
2. **Frustrated** — the agent experience may have been slow/disappointing
3. **Receptive to alternatives** — "as-is, cash, fast close" hits different after 90+ failed days
4. **No competition** — most investors skip expireds because they require more legwork
5. **Priced reality check** — seller already saw the market; easier price negotiation

## Motivation Scoring

Score each expired listing 1–5 based on urgency signals:

| Signal | Points |
|---|---|
| DOM before expiry > 90 days | +2 |
| DOM before expiry 60–90 days | +1 |
| Days since expired > 30 | +2 |
| Days since expired 14–30 | +1 |
| Price reduced during listing | +1 |
| Relisted and expired again | +2 (hot!) |
| Original list price 10%+ above Zestimate | -1 (stubborn price) |
| Property type = SFR in core market | +1 |

**Score 7–8:** Immediate outreach — call same day
**Score 5–6:** High priority — Day 1 sequence
**Score 3–4:** Standard — weekly batch outreach
**Score 1–2:** Low priority — nurture list

## Finding Expired Listings (No MLS Access)

**Method 1: PropStream / ATTOM (paid)**
- Filter: listing status = Expired, date range = last 60 days
- Export CSV with address, seller name, list price, DOM

**Method 2: Redfin/Zillow (public)**
- Search target zip, filter to "No longer available" or "Off market"
- Note: limited data, no expiration dates — use DOM as proxy

**Method 3: County Recorder Cross-Reference**
- Pull recent listings from Realtor.com
- Cross-reference with county recorder for owner name + contact
- Skip trace to get phone/address

**Method 4: Agent Relationship**
- Partner with a local agent for expired list pulls (offer referral fees on deals)
- Agent runs MLS query: Status = Expired, date range, zip codes

**Method 5: FSBO Sites (recently removed)**
- FSBO.com, ForSaleByOwner.com — check recently removed listings

## Outreach Sequence

### Day 1 — Handwritten-Style Letter/Postcard
```
[Seller Name]
[Property Address]

Hi [First Name],

I noticed your home at [Address] recently came off the market. I'm a local real estate investor 
who buys homes in [City] directly — no agents, no fees, no repairs needed.

If you're still looking to sell, I'd love to make you a fair cash offer. I can close in as 
little as 10 days or on a timeline that works for you.

No pressure. Just a conversation.

Call or text me: [Your Number]

— [Your Name]
```

### Day 3 — Phone Call Script
```
"Hi, is this [Seller Name]? My name is [Your Name] — I sent you a letter a few days ago 
about your property on [Street]. I buy homes in [City] and I was wondering if you're still 
open to selling? [pause]

I work differently than agents — I pay cash, buy as-is, and we can close on your schedule. 
I know selling can be frustrating when it doesn't work out the first time — I'd love to 
see if there's something I can do for you."
```

### Day 7 — SMS Follow-Up
```
"Hi [First Name], this is [Name] — I reached out about your property at [Address]. 
Still interested in a cash offer? No repairs, no fees. Takes 15 min to see if it makes 
sense. [Your Number]"
```

### Day 14 — Second Letter / Value-Add Angle
Focus: "Here's why buyers didn't make offers on your home + how I'm different"

### Day 30+ — Monthly Touch
Light drip: market update postcard or brief SMS check-in

## Day-Count Tracker

| Days Since Expired | Priority | Action |
|---|---|---|
| 1–7 | 🔴 HOT | Same-day letter + call |
| 8–21 | 🟠 Warm | Letter + call within 48h |
| 22–45 | 🟡 Active | Weekly batch outreach |
| 46–90 | 🟢 Nurture | Monthly touch |
| 90+ | ⚪ Cold | Quarterly drip |

## Example Prompts

**Build today's outreach list:**
> "I have a CSV of 15 expired listings from PropStream [paste data]. Score each by motivation, sort by priority, and generate Day 1 letters for the top 5."

**Script a cold call:**
> "Write a cold call script for an expired listing. Seller is [Name], property is [Address], it was listed for 120 days at $175k. We're now 3 weeks past expiration."

**Analyze an expired listing:**
> "This listing expired after 95 days at $189k in Lubbock TX 78412. Original list was $199k, reduced twice. Owner is an absentee landlord (non-owner-occupied). Score this lead and write an outreach letter."

## CRM Log Format

```
SOURCE: Expired Listing
ADDRESS: [Property Address]
ORIGINAL LIST PRICE: $[Amount]
DOM BEFORE EXPIRY: [Days]
EXPIRATION DATE: [Date]
DAYS SINCE EXPIRED: [Days]
MOTIVATION SCORE: [1–8]
OUTREACH STAGE: [Day 1 / Day 3 / Day 7 / Day 14 / Nurture]
LAST CONTACT ATTEMPT: [Date]
SELLER RESPONSE: [None / Interested / Not Now / Do Not Call]
NOTES: [Context]
```

## Integration Notes
- Tag all leads in GHL as "Lead Source = Expired Listing"
- Use Calendly link for appointment booking in outreach
- Partner with PropStream or ATTOM for automated daily expired list pull
- Skip trace: use BatchSkipTracing or REISkip for owner phone/email
