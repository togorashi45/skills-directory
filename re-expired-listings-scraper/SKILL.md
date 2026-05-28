# Skill: Expired MLS Listing Outreach (#6)

## Purpose
Pull expired and withdrawn MLS listings daily, find owner contact information, and send (or draft) a personalized first-touch email. Expired listings = sellers who wanted to sell but didn't. High motivation, low competition. Prime territory for creative finance and cash offers.

## When to Use
- User says "pull expired listings", "find expired MLS deals", "expired listing outreach"
- Running daily prospecting for motivated sellers
- Batch outreach campaign for a specific zip code or area

## What Are Expired Listings?
- **Expired:** Listing agreement ended without a sale. Seller may still want to sell.
- **Withdrawn:** Seller pulled listing. Often means problem (condition, price, life event) — not necessarily lost motivation.
- **Target window:** Listings that expired in the last 1–30 days (freshest = highest motivation)

## Data Sources

### Primary (Paid MLS Access)
If Jake has MLS/IDX access (check with Jake):
- **Matrix / Flexmls / Paragon:** Can filter by status = EXP or WD, date expired, zip code
- **ShowingTime / CSS:** Some brokers pull expired data automatically

### Free / Accessible Alternatives
1. **Redfin "Off Market" section** — shows recently off-market properties
   - URL: `https://www.redfin.com/[state]/[city]/filter/property-type=house,status=inactive`
   
2. **Zillow "Off Market"** — `https://www.zillow.com/[city]/sold/?days=30`
   - Filter for homes that didn't sell (look for "listing removed" signals)

3. **PropStream / ATTOM / BatchLeads** — paid data tools. If Jake has access, note credentials in TOOLS.md.

4. **County Assessor + MLS cross-reference** — manual approach: check assessor for recent ownership changes. No change = didn't sell = may be expired.

## Workflow

### Step 1 — Pull Expired Listings
Target: Last 7–14 days, in Jake's target zip codes

For each listing collect:
- Property address
- List price (last asking price)
- Days on market before expiration
- Property type, bed/bath, sqft
- Original list date and expiration date

### Step 2 — Find Owner Contact Info

**Free sources:**
- County Assessor website → owner of record name and mailing address
- `web_search`: "[owner name] [city] contact" — sometimes surfaces LinkedIn, business sites
- Whitepages.com (web_fetch) for phone numbers
- BeenVerified / Spokeo (if Jake has subscription)

**Paid sources (if available):**
- BatchLeads / PropStream — direct skip trace
- LexisNexis / TLO — professional skip trace

**What to collect:**
- Owner name (from assessor)
- Mailing address (may differ from property address — owners who moved out)
- Phone number (if findable)
- Email address (if findable)

### Step 3 — Qualify the Lead
Before outreach, run quick assessment:
- Is the property in Jake's buy box? (location, type, price range)
- Is there likely equity? (assessed value vs. last list price)
- Any distress signals? (long DOM, multiple price drops before expiration, known motivated situation)

Skip leads that clearly don't fit the buy box.

### Step 4 — Draft Outreach

**Email Template (Personalized):**
```
Subject: Your property on [Street Name] — still interested in selling?

Hi [First Name],

I noticed your home at [Address] recently came off the market. I'm a local investor 
in [City] and I buy houses directly from homeowners — no agents, no showings, 
no repairs needed.

If you're still open to selling, I'd love to make you a straightforward offer.
I can close on your timeline and pay cash.

No pressure — just wanted to reach out in case timing works for you.

Best,
Jake
RE Reset | [phone] | [website]
```

**Personalization variables to swap in:**
- First name (from assessor/skip trace)
- Street name (feels personal vs. full address)
- City
- Any known detail about the property if appropriate

**Handwritten card (high-touch alternative):**
For high-equity or high-value targets, recommend sending a physical card to mailing address. Note this in the output.

### Step 5 — Output Batch Report

```
EXPIRED LISTINGS REPORT — [Date] — [Target Zip Codes]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total found: [X] | In buy box: [Y] | Outreach drafted: [Z]

LEAD #1: [Address]
  Owner: [Name] | Contact: [email/phone if found]
  List price: $[X] | Est. ARV: $[Y] | Equity est.: [Z%]
  DOM before expiry: [N] days
  Outreach: [Email drafted ✅ / No contact found ❌ / Skip — out of box]

LEAD #2: ...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ACTION: Review and approve outreach before sending.
```

## Automation (Daily Run)
Set up as a cron job:
- **Schedule:** Daily at 7:00 AM MST
- **Action:** Pull last 24hrs of expired listings in target zips → qualify → draft outreach → send report to Jake
- **Delivery:** Telegram summary + Notion log

## Rules
- **Never send outreach without Jake reviewing first** (unless he explicitly authorizes auto-send)
- Log every contact attempt in the Notion Lead Tracker
- Respect do-not-contact requests — never re-contact if someone asks to be removed
- Focus on freshly expired (1–14 days) for highest motivation

## Status
- **AI Skills Directory:** #6 Expired MLS Listing Outreach
- **Build Status:** Built ✅
- **Category:** Lead Generation & Acquisition
- **Complexity:** Complex
- **Build Type:** Automation
