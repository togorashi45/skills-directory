# Marketplace Monitor — Skill #5

## Description
Monitor Facebook Marketplace, Craigslist, and Zillow FSBO listings for off-market real estate deals. Identifies motivated sellers based on listing signals, price drops, keywords, and days-on-market. Generates a daily deal digest with flagged opportunities and suggested outreach.

## When to Use
- Daily deal sourcing routine
- Building a consistent pipeline of off-market leads
- Supplementing your direct mail and SMS campaigns
- Finding FSBO sellers before they list with an agent

## Inputs
- Target markets (city, county, zip codes)
- Price range (min/max)
- Property types (SFR, duplex, MF, land)
- Keywords to flag (motivated, must sell, price reduced, as-is, fixer, inherited, estate, divorce)
- Your MAO formula or target discount (e.g., 65% of ARV minus repairs)

## Outputs
- Daily deal digest: flagged listings with address, price, photos, description summary
- Motivation score per listing (1–5 stars based on keyword/signal density)
- Estimated ARV range (rough, based on price per sqft or comp proximity)
- Recommended outreach message (platform-specific)
- Flag for: price drop velocity, days on market > 14, repeat posters

## Deal Signal Criteria

**High-Signal Keywords (flag immediately):**
- Must sell / need to sell fast / motivated seller
- As-is / sold as-is / no repairs
- Estate sale / inherited / probate
- Divorce / separation / relocating
- Price reduced / below market / priced to sell
- Vacant / empty / move-in ready (combined with other signals)

**Platform-Specific Signals:**
- **Facebook Marketplace:** Listings older than 7 days with no price change; seller has few reviews; multiple property posts from same account
- **Craigslist:** Posted in multiple categories; "cash only" language; reposted 3+ times
- **Zillow FSBO:** 30+ days on market; price reductions > 5%; below Zestimate

**Motivation Score (1–5):**
- 5: Multiple high-signal keywords + >14 DOM + price drop
- 4: 2+ high-signal keywords OR significant price drop
- 3: 1 high-signal keyword OR long DOM
- 2: Weak signals only (e.g., "great deal" with no specifics)
- 1: No signals — standard listing

## Steps

1. **Define search parameters** — Markets, price range, property types, keywords
2. **Run platform searches** — Use web_search or browser for each platform
3. **Parse listings** — Extract: address, price, description, photos count, post date, seller name/contact
4. **Score each listing** — Apply motivation score rubric
5. **Flag top opportunities** — Score 4–5 → immediate outreach; 3 → save for follow-up
6. **Estimate rough ARV** — Use median price/sqft for the zip × property sqft (if available)
7. **Generate outreach** — Platform-appropriate message (see templates below)
8. **Log to CRM** — Add to lead pipeline with source tag "Marketplace Monitor"

## Outreach Templates

**Facebook Marketplace (message seller directly):**
> "Hi [Name], I saw your property at [Address] — I buy houses in [City] and I'm interested. I pay cash and can close on your timeline. Can we talk? No obligation at all."

**Craigslist (email):**
> "Hi, I came across your listing for [Address]. I'm a local investor and buy properties in [area] as-is for cash. If you're open to a quick, hassle-free sale, I'd love to connect. What's the best way to reach you?"

**Zillow FSBO (contact form):**
> "Hi [Name], I'm a cash buyer in [City] and noticed your home at [Address]. I work fast and buy homes in any condition. If you're open to a cash offer with a flexible close, I'd be glad to chat — no pressure."

## Example Prompts

**Daily search:**
> "Search Facebook Marketplace and Craigslist for FSBO properties in Lubbock TX, priced $50k–$200k. Flag any with motivated seller language or 14+ days on market. Give me a digest with motivation scores and suggested outreach."

**Deep dive on one listing:**
> "Analyze this Craigslist listing: [paste text]. Score the motivation signals, estimate rough ARV based on price and description, and write me an outreach message."

**Weekly FSBO sweep:**
> "Pull all Zillow FSBO listings in [zip codes] listed in the last 30 days. Flag any with price reductions or 21+ DOM. Rank by motivation score."

## Monitoring Cadence

| Platform | Frequency | Best Time |
|---|---|---|
| Facebook Marketplace | Daily | 7–9 AM |
| Craigslist | Daily | 8–10 AM |
| Zillow FSBO | 3x/week | Mon/Wed/Fri |
| MLS (via public feeds) | Weekly | Monday AM |

## CRM Log Format

```
SOURCE: [Platform]
ADDRESS: [Property Address]
LIST PRICE: $[Amount]
DOM: [Days on Market]
MOTIVATION SCORE: [1–5]
SIGNALS: [Keywords found]
ROUGH ARV: $[Estimate] (±[%] confidence)
OUTREACH STATUS: [Sent / Pending / Do Not Contact]
NOTES: [Brief context]
```

## Integration Notes
- Log all flagged listings to GHL pipeline: "Lead Source = Marketplace Monitor"
- For Facebook: browser skill can pull listing details
- For Craigslist: web_fetch works on most listing pages
- For Zillow: web_fetch + web_search for FSBO filter
