# Daily MLS Feed Analyzer — Skill #14

**Description:** Scans new MLS listings each morning against investor deal criteria. Scores and ranks matches. Alerts on hot deals before they're gone.

**Trigger phrases:** daily mls, mls feed, new listings alert, deal feed, morning listings, scan mls, check mls

---

## Inputs Required

| Input | Description | Example |
|-------|-------------|---------|
| `criteria` | Your buy-box parameters | ARV $150-300k, max purchase 70% ARV, 3+ bed, single family |
| `markets` | Target zip codes or cities | 79601, 79603, Abilene TX |
| `deal_type` | Flip, rental, wholesale, or all | flip |
| `mls_source` | Where to pull listings from | Zillow FSBO, Redfin, Realtor.com, or local MLS export CSV |

---

## What It Does

1. Pulls new listings from available source (Zillow/Redfin public data or CSV upload)
2. Filters by target market and property type
3. Scores each listing against deal criteria (price, beds, baths, DOM, price reductions)
4. Flags potential deals with estimated ARV and rough MAO
5. Outputs prioritized list with deal score, key stats, and direct links

---

## Step-by-Step Instructions

### Setup (one-time)

1. Define your buy-box in the prompt below
2. Choose your MLS data source (see Sources section)
3. Run manually or schedule via cron (daily at 7am recommended)

### Running the Skill

Paste this prompt into Marcus (OpenClaw) or Claude:

```
Run Daily MLS Feed Analysis.

Buy-box criteria:
- Markets: [zip codes or cities]
- Property types: [single family / duplex / etc]
- Price range: $[min] - $[max]
- Min beds: [X], Min baths: [X]
- Deal types: [flip / rental / wholesale]
- Max purchase price: [X]% of ARV
- Target profit: $[X] minimum

Data source: [paste Zillow/Redfin search URL or attach CSV export]

For each qualifying property:
1. Score it 1-10 as a deal (10 = hot)
2. Estimate rough ARV from listing description and price
3. Calculate rough MAO at 70% ARV minus repairs
4. Flag any price reductions or DOM > 30 days
5. Output as prioritized table with deal score, address, list price, est. ARV, MAO, link, and why it scored high
```

---

## Data Sources

### Option A: Zillow FSBO / Price Reduced Filter
- Go to zillow.com → Filters → For Sale By Owner or Price Reduced
- Set your target market and price range
- Export or copy the first 20-30 listings
- Paste into the prompt above

### Option B: Redfin CSV Export
- Set up a Redfin saved search for your criteria
- Click "Download All" → CSV
- Upload CSV in Marcus and run analysis

### Option C: Manual Paste
- Paste listing URLs or property details directly
- Works for 1-10 properties

### Option D: Automated Scraping (Advanced)
- Use `distressed-property-scraper` skill to pull listings automatically
- Pipe output into this skill for scoring

---

## Example Output

```
DAILY MLS DEAL FEED — March 20, 2026
Market: Abilene TX | Criteria: Flip <$200k, 70% ARV

DEAL SCORE | ADDRESS            | LIST PRICE | EST ARV  | MAO      | DOM | FLAGS
10/10      | 123 Oak St, 79601  | $89,000    | $175,000 | $112,500 | 47  | Price reduced 2x, extended DOM
8/10       | 456 Elm Ave, 79603 | $115,000   | $195,000 | $121,500 | 12  | Below avg price/sqft
6/10       | 789 Pine Dr, 79601 | $145,000   | $210,000 | $132,000 | 5   | Just listed, check condition

NOTES:
- 123 Oak St: 47 DOM + 2 price cuts = motivated seller signal. Needs inspection. 
- 456 Elm: $68/sqft vs $115 market avg. Could be condition issue — worth a look.
- 789 Pine: Just listed at fair market — watch for 30+ DOM before approaching.
```

---

## Automation via Cron

To run this automatically every morning at 7 AM MST:

```
Schedule: cron "0 14 * * *" (7am MST = 14:00 UTC)
Payload: "Run Daily MLS Feed Analysis for [your markets] using [your saved search URL]. 
Score deals against buy-box: [your criteria]. 
Send summary to Telegram."
```

---

## Scripts

### `scripts/score-listing.py`
Calculates deal score from listing data:

```python
def score_listing(list_price, est_arv, beds, baths, dom, price_reductions):
    """
    Score a listing 1-10 as a potential deal.
    10 = exceptional deal signal, 1 = full retail
    """
    score = 0
    
    # Price to ARV ratio (most important)
    ratio = list_price / est_arv if est_arv else 1
    if ratio < 0.60: score += 4
    elif ratio < 0.70: score += 3
    elif ratio < 0.75: score += 2
    elif ratio < 0.80: score += 1
    
    # Days on market
    if dom > 60: score += 2
    elif dom > 30: score += 1
    
    # Price reductions
    score += min(price_reductions, 2)
    
    # Minimum specs
    if beds >= 3 and baths >= 1: score += 1
    
    return min(score, 10)

def calculate_mao(arv, repair_estimate=0, profit_target=25000, wholesale_fee=0):
    """Maximum Allowable Offer at 70% ARV minus repairs."""
    mao = (arv * 0.70) - repair_estimate - wholesale_fee
    return round(mao, -3)  # Round to nearest $1,000
```

### `scripts/mls-criteria-filter.txt`
Template for defining your buy-box:

```
BUY-BOX CRITERIA TEMPLATE

Markets: [zip1, zip2, city state]
Property Types: [SFR, duplex, triplex, condo]
Price Range: $[min] – $[max]
Beds: [min]+
Baths: [min]+
Sqft: [min] – [max]
Year Built: [min]+
Deal Type: [flip / buy-hold / wholesale / all]

Flip Criteria:
- Max purchase: 70% ARV minus repairs
- Min gross profit: $[X]
- Target rehab: $[X] or less

Rental Criteria:
- Max purchase: [X]x monthly rent
- Target cap rate: [X]%+
- Target cash-on-cash: [X]%+
```

---

## Related Skills

- `arv-calculator` — Estimate ARV from comps
- `comp-pull-bot` — Pull comparable sales
- `quick-underwrite` — Full 60-second deal analysis
- `auction-monitor` — Track courthouse + online auctions
- `arv-drift-alert` — Re-check ARV when comps shift
- `market-trend-analyzer` — Market-level context for deals

---

## Notes

- Best run daily at 7am before competition sees listings
- Price reductions + high DOM = motivated seller signal
- Always verify ARV with comps before making offers
- This skill scores potential — always validate with `quick-underwrite` before pursuing
