# Skill: Auction Site Monitor (#15)

## Description
Monitor real estate auction platforms for distressed properties in target markets. Surfaces upcoming auctions, courthouse steps deals, and bank-owned REO auctions — with deal analysis run before the bidding starts.

**Use when:** Looking for below-market acquisitions, sourcing inventory for your buyer list, or finding deals that traditional wholesalers miss.

## Inputs
- Target market(s): county, city, or zip codes
- Property type: SFR / multifamily / land / commercial
- Max bid budget
- Auction type preference: online / courthouse / REO / tax deed
- Search frequency: daily / weekly

## Outputs
- Upcoming auction listings in target market
- Per-property card: address, auction date, opening bid, est. ARV, deal analysis
- Risk flags (liens, title issues, occupied status)
- Recommended max bid
- Action calendar (which auctions to attend or bid on)

## Auction Source Directory

### Online Auction Platforms
| Platform | Specialty | URL |
|----------|-----------|-----|
| Auction.com | Bank-owned REO, foreclosures | auction.com |
| Hubzu | Bank REO, short sales | hubzu.com |
| Xome | Bank REO, agent-listed auctions | xome.com |
| RealtyBid | REO / government auctions | realtybid.com |
| Williams & Williams | Various distressed | williamsauction.com |
| Ten-X | Commercial + residential | ten-x.com |

### Courthouse Steps / Trustee Sales
- **Texas:** County courthouse steps (1st Tuesday each month) — check county clerk website
- **Florida:** Online via county tax collector / clerk of courts
- **California:** Trustee.com, PropertyRadar
- **Georgia:** Monthly courthouse auctions — check county sheriff

### Tax Deed / Tax Lien Auctions
- **Bid4Assets:** Tax deeds, surplus funds
- **SRI Tax Sale Services:** Tax lien states
- **GovEase:** Online tax sales for participating counties
- **County tax assessor websites** — most counties post lists online

### Foreclosure Pre-Auction Lists
- **RealtyTrac / ATTOM**
- **PropertyRadar** (West Coast)
- **Foreclosure.com**
- **Public Notice publications** (legal newspapers — free online)

## Steps

### Step 1 — Define Search Parameters
```
Target Counties/Zips: ___________
Property Type: SFR / Multi / All
Max Opening Bid / Max Bid Budget: $[X]
Auction Types to Monitor:
  ✅ Auction.com REO
  ✅ County foreclosure sales
  ✅ Tax deed sales
  ✅ Hubzu / Xome bank-owned
```

### Step 2 — Run Platform Searches

**For Auction.com:**
```
Search prompt:
"Find upcoming auctions on auction.com in [county/city], [state] 
for residential properties (SFR or small multi). 
Opening bid under $[MAX]. Show: address, opening bid, auction date, 
property details, opening bid, link."
```

**For County Foreclosure List:**
```
Search: "[County name] [state] foreclosure auction [current month year]"
Or: site:[county-clerk-site] "notice of trustee's sale" OR "foreclosure auction"
```

**For Tax Sales:**
```
Search: "[County] [state] tax deed auction [year] list"
Or check: bid4assets.com → filter by state
```

### Step 3 — Pre-Auction Deal Analysis

For each auction property, run quick underwriting:

```
PROPERTY: [Address]
AUCTION DATE: [Date/Time]
OPENING BID: $[X]
TYPE: [REO / Foreclosure / Tax Deed]

QUICK ANALYSIS:
  Est. ARV (from comps): $[X]
  Est. Repairs Needed:   $[X]  (based on photos/condition)
  Max Bid at 70% Rule:   $[X]  → (ARV × 0.70) - Repairs
  Opening Bid:           $[X]
  Est. Spread if won at opening: $[X]
  
RISK FLAGS:
  □ Occupied (may need eviction)
  □ HOA liens possible
  □ IRS / federal lien (check)
  □ 2nd mortgage not wiped
  □ No interior access / inspection
  □ Redemption period: [X days if applicable]
  
VERDICT: [BID / MONITOR / SKIP]
  Reason: ___________
```

### Step 4 — Deliver Auction Monitor Report

```
🔨 AUCTION MONITOR — [Market] — [Date]

[N] upcoming auctions found in your target area.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 TOP PICK — [Address]
Type: Auction.com REO
Auction Date: [Date] at [Time]
Opening Bid: $[X]
3 bed / 2 bath | 1,300 sqft | Built [Year]

Est. ARV:    $[X]
Est. Repairs: $[X]
Max Bid:     $[X]  (at 70% rule)
Spread:      $[X]  (if bought at opening)

Risk Flags: Occupied (verify), no prior inspection access
Status: STRONG BID TARGET

🔗 [Auction.com link]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 ACTION CALENDAR:
  [Date]: [Property 1] auction — attend/bid by [Time]
  [Date]: [Property 2] pre-auction ends — submit online bid
  [Date]: [County] courthouse sale — arrive by 9:45 AM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Automation Setup (OpenClaw Cron)

Weekly scan on Monday morning:
```json
{
  "schedule": { "kind": "cron", "expr": "0 7 * * 1", "tz": "America/Denver" },
  "payload": {
    "kind": "agentTurn",
    "message": "Run the weekly auction site monitor for [target market]. Check auction.com, Hubzu, and [county] courthouse auction list. Find any properties worth bidding on this week and send the report."
  },
  "sessionTarget": "isolated",
  "delivery": { "mode": "announce" }
}
```

## Example Prompts

**One-time scan:**
> "Check auction.com for any upcoming auctions in Lubbock County TX under $120k"

**Full monitor:**
> "Set up my weekly auction monitor. I'm looking in Lubbock and Midland TX, SFR only, max $150k opening bid."

**Tax deed research:**
> "Are there any upcoming tax deed auctions in [county]? I want to find properties with equity."

**Pre-auction analysis:**
> "I found this property on auction.com — [paste listing]. Run the numbers before I bid."

## Auction Bidding Rules of Thumb

### Before You Bid
- [ ] Pull 3-5 comps — know your ARV cold
- [ ] Drive by the property — assess exterior condition
- [ ] Check county records for IRS/HOA/HOA liens
- [ ] Know your repair budget range (light/medium/heavy)
- [ ] Set your max bid BEFORE the auction starts — never go over

### Bid Strategy
```
Max Bid = (ARV × 0.65) - Estimated Repairs
          (use 65% not 70% — auction risk premium)

If occupied: deduct $5,000–$15,000 for eviction risk
If no interior access: deduct 10-15% from ARV (unknown condition)
```

### Redemption Periods (varies by state)
| State | Redemption Period |
|-------|------------------|
| Texas | None (non-judicial) |
| Florida | None (judicial — final at sale) |
| Michigan | 6 months (SFR) |
| Illinois | ~7 months (judicial) |
| California | None after trustee sale |

## Integration Notes
- Feeds into: **ARV Calculator** (#12), **Comp Pull** (#11)
- Found a winner? Use: **Purchase Agreement Generator** (#34), **Rehab Budget Tracker** (#50)
- Reselling: **Cash Buyer List Builder** (#29), **Offer Blast Email** (#30)
