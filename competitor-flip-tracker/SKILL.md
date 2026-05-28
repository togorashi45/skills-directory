---
name: competitor-flip-tracker
description: Track competitor flip activity in a target market by identifying properties sold 2+ times within 12 months. Use when an investor asks who's flipping in their market, wants to track competition, or wants to reverse-engineer competitor strategies. Triggers on: competitor flips, who's flipping, flip activity, competition tracker, flip pairs, who are the active flippers.
---

# Competitor Flip Tracker

Identifies active flippers in a target market by finding properties with 2+ sales within 12 months. Calculates profit margins, hold times, and preferred neighborhoods for each competitor.

## Inputs

| Field | Required | Description |
|-------|----------|-------------|
| market | Yes | City name or list of ZIP codes (e.g., "Denver CO" or "80203, 80204, 80205") |
| timeframe | No | Lookback window in months (default: 12) |
| min_profit | No | Minimum estimated profit to flag (default: $10,000) |

## Process

### Step 1 — Identify Double-Sales via Public Records

Search county assessor/recorder for recent transactions. Use these sources in order:

1. **County Assessor Direct** (preferred)
   - Search format: `site:[county].gov assessor property search` 
   - Most counties have free public deed search
   - Look for: grantor/grantee records, deed dates, sale prices

2. **PropStream / ATTOM fallback** (if user has access)
   - Filter: same property, 2 sales within 12 months
   - Export CSV with buyer/seller names, dates, prices

3. **Zillow sale history** via web_fetch
   - URL pattern: `https://www.zillow.com/homes/[zip]_rb/`
   - Look for properties showing "Sold X times" in history

4. **Redfin sold data**
   - URL: `https://www.redfin.com/zipcode/[zip]/filter/include=sold-3yr`
   - Search for rapid resales

### Step 2 — Identify Flip Pairs

For each property with 2+ sales:
- **Buy date** = first sale (lower price)
- **Sell date** = second sale (higher price)
- **Hold time** = sell date minus buy date (in days)
- **Gross profit** = sell price minus buy price
- **Profit %** = (sell - buy) / buy × 100

Flag as flip if:
- Hold time < 365 days
- Sell price > buy price
- Buyer on first sale is an LLC, trust, or investor name (not individual homebuyer pattern)

### Step 3 — Build Competitor Profiles

Group by buyer name/entity on the buy side:
- Count total flips in timeframe
- Calculate average gross profit per flip
- Calculate average hold time
- Map which ZIP codes they operate in most
- Note preferred price range (buy price)

### Step 4 — Cross-Reference Entity Names

Use web_search to research top competitors:
- `"[LLC Name]" real estate [city] site:linkedin.com OR site:facebook.com`
- `"[LLC Name]" property investor [city]`
- Check Secretary of State business registry: `[state] secretary of state business search [LLC name]`

### Data Sources

| Source | URL | Use |
|--------|-----|-----|
| ATTOM Data | https://api.attomdata.com | Sale history (paid API) |
| County Recorder | Varies by county | Free deed records |
| Redfin Sold | https://www.redfin.com/zipcode/[zip]/filter/include=sold-3yr | Recent sales |
| Zillow Research | https://www.zillow.com/research/data/ | Market sales data |
| PropStream | https://propstream.com | Stacked data (subscription) |
| OpenCorporates | https://opencorporates.com | LLC owner research |
| SOS Lookup | https://www.sos.state.[state].us | Business registry |

## Output Format

```
🕵️ COMPETITOR FLIP TRACKER
Market: [City/ZIPs] | Period: Last [X] Months
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 MARKET OVERVIEW
• Total flips identified: [X]
• Total competitor entities: [X]
• Avg gross profit: $[X]
• Avg hold time: [X] days
• Hottest zip for flips: [ZIP]

🏆 TOP COMPETITORS

1. [Entity Name] — [X] flips
   Owner: [Name if found]
   Avg buy price: $[X] | Avg sell price: $[X]
   Avg profit: $[X] ([X]%)
   Avg hold time: [X] days
   Active zones: [ZIP, ZIP, ZIP]
   Price range: $[X]–$[X]
   Notes: [Any intel from web research]

2. [Entity Name] — [X] flips
   [same format]

📍 FLIP ACTIVITY BY ZIP

[ZIP] — [X] flips | Avg profit $[X] | Top flipper: [Name]
[ZIP] — [X] flips | Avg profit $[X] | Top flipper: [Name]

📋 RECENT FLIP PAIRS (Last 30 Days)

[Address] | Bought $[X] on [date] → Sold $[X] on [date]
  Flipper: [Entity] | Hold: [X] days | Profit: $[X] ([X]%)

⚡ INTELLIGENCE SUMMARY
[2-3 sentences on what competitor activity signals about the market — 
are flippers active/retreating, which pockets are getting crowded, 
where opportunity gaps exist]
```

## Example

**Input:**
- Market: 80203, 80204, 80205 (Denver CO)
- Timeframe: 6 months
- Min profit: $15,000

**Trigger queries:**
```
web_search: "Denver county deed records property sales 80203 80204 2024"
web_fetch: https://www.redfin.com/zipcode/80203/filter/include=sold-3yr
web_search: "Mile High Holdings LLC" real estate Denver investor
```

## Notes

- LLCs buying and selling are the strongest flip signal — individuals rarely double-close
- Hold times under 90 days = wholesale or assignment (not true flip)
- Hold times 90-270 days = typical rehab flip
- Hold times 270-365 days = slower rehab or market timing play
- If county records aren't online, direct user to request a bulk data export from the county assessor (most offer this for $25-100)
- Always note data limitations — public records lag 30-90 days behind actual closes
