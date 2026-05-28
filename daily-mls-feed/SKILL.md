---
name: daily-mls-feed
description: Pull new MLS listings matching deal criteria from Redfin and Realtor.com. Run daily to surface fresh deals before competitors. Outputs a digest with address, price, DOM, sqft, beds/baths, and link. Can be scheduled as a cron job.
---

# Daily MLS Feed (Skill: daily-mls-feed)

Scrape Redfin and Realtor.com daily for new listings matching your buy box. Delivers a clean digest of fresh opportunities with deal-relevant details. Designed to run on autopilot so you never miss a new listing.

## Use Cases
- Monitor a target market for deals matching your criteria
- Get ahead of competition on fresh listings (DOM 0–3)
- Filter for motivated seller indicators (price reductions, keywords)
- Build a daily pipeline feed without manual MLS searching

## Inputs Required

| Input | Required | Example |
|---|---|---|
| Target market / city | Yes | Phoenix AZ, or ZIP 85001 |
| Price range | Yes | $100K–$300K |
| Property type | Yes | SFR, multi-family, or both |
| Beds min | No | 3+ beds |
| Sqft range | No | 1,000–2,000 sqft |
| Keywords to watch | No | "as-is", "needs work", "estate", "motivated", "cash only" |
| Max DOM filter | No | New only (DOM 0–3) or any |
| Price reduction alert | No | Yes — flag any listing with recent reduction |

## Process

### Step 1 — Search Redfin for New Listings

Search Redfin using URL-based filters for the target market.

**Basic URL pattern:**
```
web_fetch: https://www.redfin.com/city/14513/AZ/Phoenix/filter/property-type=house,min-price=100000,max-price=300000,min-beds=3,status=active,sort=listed-newest
```

**With ZIP code:**
```
web_fetch: https://www.redfin.com/zipcode/85001/filter/property-type=house,min-price=100000,max-price=300000,status=active,sort=listed-newest
```

Also try search query:
```
web_search: site:redfin.com "Phoenix AZ" 3 bed new listing 2024 "as-is" OR "estate sale" price:100000-300000
```

From results extract for each listing:
- Full address
- List price
- Beds/baths
- Sqft
- Days on market (DOM)
- List date
- Property URL
- Any keywords in listing description

### Step 2 — Search Realtor.com for New Listings

Cross-reference with Realtor.com, which often has listings 24–48 hours ahead of Redfin for some MLSs.

```
web_fetch: https://www.realtor.com/realestateandhomes-search/Phoenix_AZ/price-na-300000/beds-3/type-single-family/new_listings-1
web_search: site:realtor.com phoenix AZ new listing 3 bed under 300000 as-is estate
```

From results extract: address, price, beds/baths, sqft, DOM, listing URL.

### Step 3 — Filter for Motivated Seller Keywords

After collecting raw listings, scan each listing description for qualifying keywords.

**High-priority keywords (likely motivated sellers):**
- "as-is", "as is"
- "estate sale", "probate"
- "cash only", "cash preferred"
- "needs TLC", "needs work", "fixer"
- "motivated seller", "seller motivated"
- "price reduced", "must sell"
- "investor special"
- "no repairs"
- "bring all offers"

**Flag these listings separately** in the output as HIGH PRIORITY.

If description text isn't available from fetch, search for the listing directly:
```
web_search: "1234 Maple St Phoenix AZ" realtor.com listing description
```

### Step 4 — Identify DOM 0–3 Listings (Freshest Deals)

Sort results by listing date. Prioritize anything listed within the past 72 hours.

Calculate DOM:
- If Redfin shows "Listed 1 day ago" → DOM = 1
- If listed date shows today's or yesterday's date → DOM 0–1
- Listings with DOM > 7 are secondary priority unless price-reduced

### Step 5 — Check for Price Reductions

Look for price reduction signals:
- "Price reduced" tags on Redfin/Realtor
- Price history showing a reduction from original list
- "New price" badges in search results

Flag these listings with a "Price Reduced" indicator. A reduction on a fresh listing is a strong motivation signal.

### Step 6 — Deduplicate Across Sources

Some listings appear on both Redfin and Realtor.com. Deduplicate by address.
Keep all source URLs for each address (some agents list exclusively on one platform).

### Step 7 — Assemble Daily Digest

Build the final output table sorted by priority:
1. Keyword-flagged HIGH PRIORITY listings first
2. DOM 0–3 listings next
3. Price-reduced listings
4. All remaining new listings

## Output Format

### Daily MLS Digest — [DATE]
**Market:** Phoenix AZ | **Buy Box:** $100K–$300K | 3+ Beds | SFR
**New Listings Today:** 7 | **High Priority:** 2 | **Price Reduced:** 1

---

### 🔴 HIGH PRIORITY (Motivated Seller Keywords)

| # | Address | Price | Beds/Baths | Sqft | DOM | Keywords | Link |
|---|---|---|---|---|---|---|---|
| 1 | 1234 Maple St, Phoenix AZ 85001 | $189,000 | 3/2 | 1,400 | 0 | "as-is", "estate sale" | [Redfin](https://redfin.com/...) |
| 2 | 892 Oak Ave, Phoenix AZ 85003 | $224,000 | 3/1 | 1,250 | 1 | "needs work", "cash preferred" | [Realtor](https://realtor.com/...) |

---

### 🟡 NEW LISTINGS (DOM 0–3, No Keywords)

| # | Address | Price | Beds/Baths | Sqft | DOM | List Date | Link |
|---|---|---|---|---|---|---|---|
| 3 | 456 Pine St, Phoenix AZ 85004 | $275,000 | 3/2 | 1,550 | 1 | 04/02/2024 | [Redfin](https://redfin.com/...) |
| 4 | 789 Cedar Blvd, Phoenix AZ 85006 | $249,500 | 4/2 | 1,700 | 2 | 04/01/2024 | [Realtor](https://realtor.com/...) |

---

### 🔵 PRICE REDUCED

| # | Address | Current Price | Orig Price | Reduction | DOM | Beds/Baths | Link |
|---|---|---|---|---|---|---|---|
| 5 | 321 Willow Way, Phoenix AZ 85001 | $229,000 | $249,000 | -$20,000 | 18 | 3/2 | [Redfin](https://redfin.com/...) |

---

**Summary:**
- Total new/active listings reviewed: 47
- Matching buy box: 7
- Actionable leads: 3 (2 high priority + 1 price reduced)
- Suggested next step: Run `comp-pull` on 1234 Maple St and 892 Oak Ave

## Running as a Cron Job

To run this skill automatically each morning, create a cron job via OpenClaw:

**Recommended schedule:** 7:00 AM daily (before most investors check their email)

**Cron config:**
```
Schedule: daily at 07:00 MST
Task: Run daily-mls-feed skill with saved buy box criteria
Output: Send digest to [Telegram / email / Notion]
```

**Save buy box to a config file** at `~/.openclaw/workspace/data/mls-buy-box.json`:
```json
{
  "market": "Phoenix AZ",
  "zip_codes": ["85001", "85003", "85004", "85006"],
  "price_min": 100000,
  "price_max": 300000,
  "beds_min": 3,
  "property_types": ["SFR"],
  "keywords": ["as-is", "estate", "motivated", "cash only", "needs work", "fixer"],
  "dom_max": 3,
  "alert_price_reduced": true
}
```

To trigger manually:
> "Run the daily MLS feed for Phoenix AZ, $100K–$300K, 3+ beds, SFR. Flag any as-is or estate listings."

## Error Handling

**Redfin or Realtor.com returning no results:**
- Try alternate URL formats or slightly different filter parameters
- Fall back to `web_search` with `site:redfin.com` targeting
- If both are blocked, note: "MLS scrape blocked — retry in 30 min or check manually"

**Too many results (>50 matching):**
- Tighten filters: smaller ZIP list, add DOM ≤ 7, raise min price
- Or split into separate runs per ZIP code

**No keyword matches but market known to have distressed inventory:**
- Expand keyword list: add "REO", "bank owned", "short sale", "corporate owned"
- Try `web_search` for foreclosure listings specifically:
  ```
  web_search: Phoenix AZ 85001 foreclosure listing 3 bedroom 2024
  ```

**Duplicate addresses across sources:**
- Keep the most detailed listing record
- Append both source URLs
- Do not double-count in summary stats

## Integration Notes
- After running this skill, pass HIGH PRIORITY listings to `comp-pull` for quick ARV check
- Use `lead-scorer` skill to rank leads if you have additional property data
- Save digest output to `content/mls-digest-YYYY-MM-DD.md` for audit trail
- For multi-market monitoring, run one instance per market with separate buy box configs
