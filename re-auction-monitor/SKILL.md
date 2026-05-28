---
name: re-auction-monitor
description: Track courthouse steps, online auctions (Hubzu, Auction.com, XOME, RealtyBid), and tax sales for deals in target real estate markets. Calculates bid limits, flags opening bids below threshold, and logs upcoming auctions with deal criteria. Use when monitoring foreclosure auctions, courthouse auctions, or tax sales. Triggers on: auction monitor, courthouse auction, Hubzu, auction.com, XOME, tax sale, foreclosure auction, bid limit, upcoming auctions, track auctions.
---

# Auction Monitor — Skill #15

**Description:** Tracks courthouse steps, online auctions (Hubzu, Auction.com, XOME, RealtyBid), and tax sales for deals in target markets. Calculates bid limits, flags opening bids below threshold, and logs upcoming auctions.

**Trigger phrases:** auction monitor, courthouse auction, Hubzu, auction.com, XOME, tax sale, foreclosure auction, bid limit, upcoming auctions

---

## Inputs Required

| Input | Description | Example |
|-------|-------------|---------|
| `markets` | Target counties/cities | Taylor County TX, Abilene TX |
| `criteria` | Property type and price range | SFR, max bid $120k |
| `deal_type` | Flip, rental, wholesale | flip |
| `auction_sources` | Which platforms to monitor | Courthouse, Hubzu, Auction.com |

---

## What It Does

1. Searches active auctions in target market across platforms
2. Identifies upcoming sales matching buy-box criteria
3. Calculates max bid based on estimated ARV and target profit
4. Flags deals where opening bid is below or near max bid
5. Tracks auction dates, case numbers, and property details
6. Outputs upcoming auction calendar with bid limits and deal scores

---

## Step-by-Step Instructions

### Prompt Template

```
Run Auction Monitor for [your market].

Target criteria:
- Markets: [county name, state]
- Property types: [SFR, multi-family, etc.]
- Max bid: $[X] or [X]% of estimated ARV
- Target profit: $[X] minimum
- Deal type: [flip / rental / wholesale]

Search these auction sources:
1. Courthouse steps: [county name] county foreclosure auction
2. Online: Hubzu.com, Auction.com, XOME.com
3. Tax sales: [county] tax delinquent auction

For each property found:
1. Pull address, opening bid, auction date, case number
2. Research estimated ARV (use Zillow Zestimate as rough proxy)
3. Calculate max bid at 65% ARV minus estimated repairs
4. Flag if opening bid < max bid (= potential deal)
5. Output as auction calendar table sorted by date
```

---

## Auction Sources by Type

### Courthouse Steps (Foreclosure Auctions)
Best for deeply discounted properties — but no inspection, title risk.

**How to search:**
- Google: `[county name] foreclosure auction list site:gov`
- County treasurer or sheriff website
- Texas: `texasforeclosures.com` or county appraisal district
- National: `foreclosure.com/sheriff-sales/`

**What to look for:**
- Opening bid = lender's credit bid
- Properties where bid < 60% of ARV = potential deals
- Watch for IRS liens (Federal tax liens can redeem up to 120 days post-sale)

### Online Auctions

| Platform | URL | Best For |
|----------|-----|----------|
| Auction.com | auction.com | Bank REO, foreclosures |
| Hubzu | hubzu.com | REO, distressed SFR |
| XOME | xome.com | REO, short sales |
| RealtyBid | realtybid.com | Bank-owned properties |
| Ten-X | ten-x.com | Commercial, multifamily |
| GovPlanet | govplanet.com | Government-owned |

**Search workflow for each platform:**
1. Set location filter → target city/county
2. Filter by property type (residential)
3. Sort by "Auction Date" → Soonest first
4. Export or copy listings meeting price criteria

### Tax Deed / Tax Lien Sales
County sells properties for unpaid property taxes.

**How to find:**
- Google: `[county name] county tax deed sale schedule 2026`
- Bid4Assets.com — many counties use this platform
- SRI Tax Lien Services — national tax lien research

---

## Bid Limit Calculator

### Flip Strategy
```
Max Bid = (ARV × 0.65) − Estimated Repairs − Closing Costs − Desired Profit
Example: ARV $175k, repairs $30k, closing $5k, profit $25k
Max Bid = ($175k × 0.65) − $30k − $5k − $25k = $113,750 − $60k = $53,750
```

### Rental / Buy-and-Hold Strategy
```
Max Bid = Monthly Rent × 100 (rough 1% rule)
Or: Max Bid = (NOI ÷ Target Cap Rate) − Rehab Cost
Example: Monthly rent $1,400, target 10% cap rate, $15k repairs
Stabilized value = ($1,400 × 12) ÷ 0.10 = $168,000
Max Bid = $168,000 × 0.75 − $15k = $111,000
```

### Wholesale Strategy
```
Max Bid = Buyer's MAO − Your Wholesale Fee − Your Risk Buffer
Example: Buyer will pay $110k, fee $10k, buffer $5k
Max Bid = $110k − $10k − $5k = $95,000
```

---

## Scripts

### `scripts/bid-limit-calculator.py`

```python
def calc_flip_max_bid(arv, repair_estimate, target_profit=25000, closing_costs=5000, purchase_multiplier=0.65):
    """Calculate maximum bid for a flip deal."""
    max_bid = (arv * purchase_multiplier) - repair_estimate - closing_costs - target_profit
    return max(0, round(max_bid, -3))

def calc_rental_max_bid(monthly_rent, repair_estimate, target_cap_rate=0.10, ltv=0.75):
    """Calculate maximum bid for a rental deal using cap rate method."""
    annual_noi = monthly_rent * 12 * 0.60  # assume 40% expense ratio
    stabilized_value = annual_noi / target_cap_rate
    max_bid = (stabilized_value * ltv) - repair_estimate
    return max(0, round(max_bid, -3))

def score_auction_deal(opening_bid, max_bid):
    """Score how good an auction deal is (10 = exceptional)."""
    if max_bid <= 0:
        return 0
    spread = (max_bid - opening_bid) / max_bid
    if spread > 0.40: return 10
    elif spread > 0.25: return 8
    elif spread > 0.15: return 6
    elif spread > 0.05: return 4
    elif spread > 0: return 2
    else: return 0  # Opening bid exceeds max — skip

# Example usage
arv = 175000
repairs = 35000
opening_bid = 72000

max_bid = calc_flip_max_bid(arv, repairs)
score = score_auction_deal(opening_bid, max_bid)

print(f"ARV: ${arv:,}")
print(f"Max Bid: ${max_bid:,}")
print(f"Opening Bid: ${opening_bid:,}")
print(f"Deal Score: {score}/10")
print(f"Spread: ${max_bid - opening_bid:,}")
```

### `scripts/auction-tracker-template.md`
Tracking template for upcoming auctions:

```
# Auction Calendar — [Month Year]

| Date | Platform | Address | Opening Bid | Est ARV | Max Bid | Score | Status |
|------|----------|---------|-------------|---------|---------|-------|--------|
| 3/25 | Courthouse | 123 Oak St | $45,000 | $165,000 | $72,500 | 9/10 | WATCH |
| 3/28 | Hubzu | 456 Elm Ave | $89,000 | $145,000 | $51,500 | 0/10 | SKIP |
| 4/1  | Auction.com | 789 Pine Dr | $61,000 | $180,000 | $78,000 | 7/10 | BID |

## Notes
- Courthouse: Bring cashier's check. No contingencies. Research title first.
- Hubzu/Auction.com: Registration required. 5% buyer's premium typical.
- XOME: Bank-owned REO. Can inspect before auction on some listings.
```

---

## Pre-Auction Due Diligence Checklist

Before bidding on any auction property:

**Title Research**
- [ ] Pull title search (Courthouse) or check online (REO platforms)
- [ ] Check for IRS liens (federal tax liens survive foreclosure for 120 days)
- [ ] Check for HOA liens
- [ ] Verify no mechanic's liens

**Property Research**
- [ ] Drive by and assess exterior condition
- [ ] Zillow/Redfin for interior photos and listing history
- [ ] Check permit history at county
- [ ] Google the address for any news

**Financial Research**
- [ ] Pull comps — verify ARV estimate
- [ ] Estimate repairs from exterior (add risk buffer for unknowns)
- [ ] Calculate max bid using script above
- [ ] Set walk-away bid and stick to it

**Bidding Strategy**
- [ ] Know your max before you show up
- [ ] Courthouse: bring certified funds in multiple denominations
- [ ] Online: register 48 hours in advance
- [ ] Have backup plan if outbid (wholesale, wholetail)

---

## Automation Setup

### Daily Auction Check (Cron)
```
Schedule: Every weekday at 6am MST
Prompt: "Check Hubzu.com and Auction.com for new listings in [target market] under $[max price]. 
List any new properties with opening bid, est ARV, auction date. 
Alert if opening bid < $[threshold]."
```

### Weekly Courthouse Calendar (Cron)
```
Schedule: Every Monday 7am MST  
Prompt: "Search [county name] foreclosure auction schedule for this week. 
List all residential properties with case numbers, addresses, opening bids, and sale dates. 
Flag any where opening bid appears to be below 60% of estimated ARV."
```

---

## Related Skills

- `daily-mls-feed` — Regular MLS listings (non-auction)
- `arv-calculator` — Estimate ARV for bid limit calculation
- `comp-pull-bot` — Pull comps before bidding
- `quick-underwrite` — Full deal underwrite once property identified
- `distressed-property-scraper` — Find distressed sellers before they hit auction

---

## Pro Tips

1. **Best deals are at courthouse** — but highest risk (no inspection, title issues possible)
2. **Online auctions** (Hubzu/Auction.com) are safer — usually clean title, sometimes inspectable
3. **Tax sales** — best for subject-to-value plays; original owner has right of redemption in many states
4. **Opening bid ≠ final bid** — many auctions close far above opening
5. **Register early** — most online platforms require 24-48 hour advance registration
6. **Buyer's premium** — online platforms typically charge 5% — add to your cost basis
7. **Texas courthouse** — 10am first Tuesday of each month at county courthouse
