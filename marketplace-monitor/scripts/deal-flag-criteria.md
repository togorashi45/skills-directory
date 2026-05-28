# Deal Flag Criteria & Alert Trigger Logic — Marketplace Monitor

## Alert Trigger Rules

A listing triggers an alert when it meets 2+ of the following signals:

### Keyword Signals (1 point each)
- "must sell" / "need to sell fast" / "motivated"
- "as-is" / "sold as-is" / "no repairs"
- "estate sale" / "inherited" / "probate"
- "divorce" / "separation" / "relocating"
- "price reduced" / "below market" / "priced to sell"
- "cash only" / "investor special" / "fixer upper"
- "vacant" / "empty" (when combined with another signal)
- "bring all offers" / "all offers considered"

### Behavioral Signals (2 points each)
- Listed 14+ days with no price change
- Price reduced 5%+ from original ask
- Same seller has posted 3+ times (repost = desperation)
- Price is 20%+ below average list price for zip code
- Listing posted in multiple categories (Craigslist)

### Property Signals (1 point each)
- Photos show visible distress (broken windows, overgrown yard, water damage)
- No interior photos (often means vacant/distressed)
- "Cash offers only" in description
- Below Zestimate or estimated ARV by 10%+

## Alert Thresholds

| Total Points | Action |
|---|---|
| 4+ | 🔴 Immediate alert — reach out today |
| 2–3 | 🟡 Daily digest — review and decide |
| 1 | 🟢 Watch list — monitor for 7 days |
| 0 | Skip — not a deal signal |

## Platform Check Frequency

- **Facebook Marketplace:** Check 2x daily (9am, 4pm)
- **Craigslist:** Check daily (morning)
- **Zillow FSBO:** Check daily + set price drop alerts

## Day-Count Tracker

For each flagged listing, track:
- `date_found`: when you first saw it
- `original_price`: listing price on day 1
- `days_on_market`: running count
- `price_history`: log each change with date
- `contact_attempts`: number of outreach attempts

**Escalate if:** 30+ days on market with no sale = seller getting desperate.

## Output Format for Daily Digest

```
🏠 DEAL ALERT — [Date]

📍 [Address]
💰 List Price: $[price] | Est. ARV: $[arv] | Potential Spread: $[spread]
⚡ Signal Score: [X]/10
🚩 Flags: [list flags]
📝 Description Summary: [1-2 sentences]
🔗 Listing URL: [url]
📞 Outreach: [recommended first message]
```
