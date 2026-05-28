---
name: market-intel-brief
description: Generate a weekly Market Intelligence Brief for real estate investors. Pulls distressed property additions, cash buyer activity, days-on-market trends, and competition intelligence for a target market. Use when an investor asks for their weekly market update, market brief, or intelligence report. Triggers on: market brief, weekly market update, market intel, what's happening in my market, distressed properties, cash buyer activity, DOM trends.
---

# Market Intelligence Weekly Brief

Generates a structured Monday morning market intelligence brief covering the 4 core signals every serious investor tracks.

## Output Structure

Produce a brief in this exact format:

```
📊 MARKET INTELLIGENCE BRIEF
Week of [Date] | [Market Name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏚️ DISTRESSED PROPERTIES ADDED
• [Count] new listings tagged distressed/motivated/as-is/price-reduced
• Notable adds: [Address | Price | DOM | Notes]
• [Address | Price | DOM | Notes]
• Trend: [Up/Down/Flat] vs last week — [brief interpretation]

💵 CASH BUYER ACTIVITY
• [Count] cash transactions recorded this week
• Top buyers: [Name/Entity | # deals | Avg price]
• Avg cash purchase price: $[X]
• [Notable pattern or observation]

📈 DAYS ON MARKET
• Active listings avg DOM: [X] days
• Sold listings avg DOM: [X] days
• Price-reduced listings: [X]% of active inventory
• [Trend interpretation — is inventory sitting or moving?]

🕵️ COMPETITION INTELLIGENCE
• [Investor/flipper] acquired [address] at $[X] — listed/sold at $[X] ([X] days)
• [Investor/flipper] has [X] active flips in market
• [Notable competitor move or absence]

⚡ THIS WEEK'S SIGNAL
[2-3 sentence synthesis — what does all this mean for deal flow right now?]
```

## Data Collection

### If connected to MLS / data tools:
Use available APIs, scraper tools, or MLS access to pull live data for the target ZIP codes. See `references/data-sources.md` for integration patterns.

### If running manually (no live data):
Ask the user to provide:
1. Their target market (city/ZIP codes)
2. Any MLS screenshots, exports, or data they have
3. Which data sources they have access to (Propstream, BatchLeads, ATTOM, county records, etc.)

Then synthesize what they provide into the brief format.

### If generating a demo/sample:
Use realistic placeholder data. Label clearly as "SAMPLE — [City Name]". Pull realistic DOM, price ranges, and activity levels for the stated market. Make it feel real — this is what investors use to make decisions.

## Customization

Ask or infer:
- **Target ZIP codes** (default: ask)
- **Investor type** (flipper, BRRRR, Sub-To, creative finance — adjusts which signals to emphasize)
- **Cadence** (weekly default; can do bi-weekly or on-demand)
- **Competitive focus** (specific investors to track, or general market)

## Tone

Tight. Data-forward. Investor-grade. No fluff. Every line earns its place.
The "This Week's Signal" section is the one place for interpretation — keep it sharp.
