# Skill: Daily MLS Deal Feed (#14)

## Description
Set up and run a daily scan of MLS-adjacent public data (Zillow, Redfin, Realtor.com) to surface distressed, underpriced, or investor-ready listings in target markets. Filters out retail noise. Delivers a daily digest of deals worth analyzing.

**Use when:** Prospecting for on-market deals, finding properties to wholesale to your buyer list, or monitoring a market for acquisition opportunities.

## Inputs
- Target market(s): city, zip code(s), or county
- Property type: SFR / small multifamily (2-4 units) / both
- Price range: max purchase price
- Filters (choose relevant):
  - Days on market (30+ = motivated seller signal)
  - Price reductions (any reduction in last 30 days)
  - Keywords: foreclosure, bank owned, REO, as-is, estate sale, investor special
  - Distressed condition signals: needs TLC, needs work, handyman
  - Vacant / tenant-occupied
- Deal score minimum (configured in setup)

## Outputs
- Daily digest: 3–10 deals matching criteria
- Per-deal card: address, price, beds/baths, sqft, DOM, price history, distress signals
- Quick ARV estimate (from comps)
- Potential spread estimate
- Direct link to listing

## Setup Steps

### Step 1 — Define Your Buy Box
Work with user to define criteria:
```
Market: [City, State / Zip codes]
Property Type: SFR / Multifamily
Max Purchase Price: $[X]
Min Beds: [X]
Min Sqft: [X]
Deal Signals to Track:
  ✅ Price reductions
  ✅ 30+ days on market
  ✅ Keywords: as-is, estate, REO, bank owned, investor
  ✅ Vacant properties
  ✅ Properties listed below median $/sqft
```

### Step 2 — Configure Search Sources

**Zillow (primary):**
```
URL format: zillow.com/homes/[city]-[state]_rb/[filters]
Key filters: 
  - "days on market" filter (30+)
  - Price range
  - "For sale" → include: foreclosures, pre-foreclosures
```

**Redfin:**
```
URL format: redfin.com/city/[id]/filter/...
Sort by: Newest / Price reduced
```

**Realtor.com:**
```
realtor.com/realestateandhomes-search/[city]_[state]
Filter: Reduced price, foreclosures
```

**Search prompt for manual pull:**
```
Find homes for sale in [MARKET] that meet ALL of:
1. Listed price under $[MAX]
2. Listed 30+ days OR has had a price reduction
3. Any of these keywords in listing: as-is, estate sale, needs work, 
   TLC, investor, bank owned, REO, foreclosure, vacant

Return: address, list price, beds/baths, sqft, DOM, price history, listing link
```

### Step 3 — Score Each Lead

Quick Deal Score (0–10):
```
+2: Listed 60+ DOM
+2: Price reduction > 5%
+2: Distress keywords present
+1: Listed below median $/sqft for area
+1: Vacant property
+1: Estate sale / probate
+1: Out-of-state owner (cross-reference with tax records)

Score 6+: High priority — analyze immediately
Score 4-5: Monitor / follow up
Score <4: Skip
```

### Step 4 — Run Quick ARV Check
For each scored lead, run a fast Comp Pull (#11):
- Pull 2-3 comps from same area/size
- Estimate ARV
- Calculate potential spread: ARV – List Price – Estimated Repairs

### Step 5 — Deliver Daily Deal Digest

```
📋 DAILY DEAL FEED — [Market] — [Date]

[N] deals found matching your buy box.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔥 DEAL #1 — Score: 8/10
Address: 123 Main St, Lubbock TX 79401
List Price: $95,000 | Listed 47 DOM
3 bed / 1 bath | 1,150 sqft | Built 1962
Est. ARV: $155,000 | Est. Repairs: $35,000
Potential Spread: $25,000
Signals: Price reduced 8% on 12/1, "as-is estate sale", vacant
🔗 [Zillow link]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🟡 DEAL #2 — Score: 5/10
Address: 456 Oak Ave, Lubbock TX 79404
...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ACTION ITEMS:
→ Deal #1: Call listing agent today — 47 DOM suggests flexibility
→ Deal #2: Monitor — revisit if price drops again
```

## Automation Setup (OpenClaw Cron)

Schedule daily at 8:00 AM:
```json
{
  "schedule": { "kind": "cron", "expr": "0 8 * * *", "tz": "America/Denver" },
  "payload": {
    "kind": "agentTurn",
    "message": "Run the Daily MLS Deal Feed for [market]. Pull new listings and price reductions from the last 24 hours. Score each deal and send me the digest."
  },
  "sessionTarget": "isolated",
  "delivery": { "mode": "announce" }
}
```

## Example Prompts

**One-time pull:**
> "Pull today's deal feed for Lubbock TX — max $150k, SFR, 3+ beds"

**Setup:**
> "Set up my daily MLS deal feed. I'm buying in zip codes 79401-79416, max $175k, SFR only."

**Competitor monitoring:**
> "Any new listings in my market that look like wholesale deals? I want to see what's hitting before other investors do."

## Integration Notes
- Feeds into: **AI ARV Calculator** (#12), **Comp Pull** (#11)
- When deal found: Use **Purchase Agreement Generator** (#34) or **LOI Writer** (#35)
- Log hot leads: **Disposition CRM Updater** (#33)
- Combine with: **Driving for Dollars** (#7) for off-market + on-market coverage

## Pro Tips
- 45+ DOM is where seller motivation peaks — prioritize these
- Price reductions + long DOM = double signal
- "As-is" + estate sale = often no repairs done, quick close possible
- Zillow Zestimate is unreliable — always pull your own comps
- Best time to call listing agents: Tuesday–Thursday, 9–11 AM or 4–6 PM
