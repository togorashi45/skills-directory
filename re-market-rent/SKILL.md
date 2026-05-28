# Market Rent Bot — Skill #13

**Description:** Determine market rent for any residential property using rental comps from Rentometer, Zillow Rent, Craigslist, Facebook Marketplace, and local rental listings. Outputs a rent range, recommended asking rent, and rent-to-price ratio for investment decision-making.

## Inputs Required
- **Property address** (full address)
- **Property details:** beds, baths, sqft, year built, condition
- **Amenities:** garage Y/N, washer/dryer hookups Y/N, pets allowed, utilities included Y/N
- **Target use:** Long-term rental (LTR) or Short-term rental (STR)
- **ARV** (optional — used to calculate rent-to-price ratio)

## Outputs
- Rental comp table (3-6 comps minimum)
- Recommended rent range (low / mid / high)
- Single recommended asking rent
- Rent-to-price ratio (if ARV provided)
- Cash flow quick-check (optional)
- Market vacancy and demand notes

## Steps

### 1. Gather Inputs
Confirm all required inputs. Note any special amenities that impact rent (garage, laundry, yard, updated kitchen/bath).

### 2. Pull Rental Comps

Search these sources in order:

**Primary Sources:**
1. **Rentometer** — `https://www.rentometer.com/` — enter address for instant rent comps
2. **Zillow Rent** — `https://www.zillow.com/rental-manager/price-my-rental/` — Zestimate Rent
3. **Apartments.com / Rent.com** — search active rentals in same zip
4. **Craigslist** — `https://craigslist.org/` → Housing → Apartments/Housing for Rent
5. **Facebook Marketplace** — search rentals in the neighborhood
6. **Redfin / Realtor.com** — some show rental estimates

**What to look for in comps:**
- Same bed/bath count (±1 is acceptable)
- Same property type (house vs. duplex vs. apartment)
- Same zip code or adjacent zip
- Currently listed OR rented within 90 days
- Note: listed rent ≠ actual rent (active listings may be asking above market)

**Target:** 4-6 rental comps minimum

### 3. Build Rental Comp Table

```
ADDRESS (or area)   | Beds/Ba | Sqft  | Rent/Mo | $/sqft | Amenities           | Notes
-------------------------------------------------------------------------------
123 Oak St (active) | 3/2     | 1,450 | $1,850  | $1.28  | Garage, W/D hookup  | Active 14 days
456 Elm Ave (rented)| 3/2     | 1,380 | $1,800  | $1.30  | No garage           | Rented quickly
789 Pine Rd (active)| 3/1.5   | 1,400 | $1,750  | $1.25  | W/D hookup          | Active 30+ days
[etc.]
```

### 4. Apply Rental Adjustments

Adjust comps to match subject property:

| Factor | Adjustment |
|--------|-----------|
| Bedroom (per bed) | +/- $75-150/month |
| Bathroom (per bath) | +/- $50-100/month |
| Square footage (per 100 sqft) | +/- $30-60/month |
| Garage (1-car) | +/- $75-150/month |
| Garage (2-car) | +/- $100-200/month |
| W/D in-unit | +/- $75-100/month vs. hookups |
| W/D hookups | +/- $50-75/month vs. laundromat |
| Pets allowed | +/- $50-100/month premium |
| Yard (fenced) | +/- $50-100/month |
| Updated kitchen/bath | +/- $100-200/month |
| Utilities included | +/- actual utility cost |
| Central A/C | +/- $50-75/month vs. window units |

### 5. Calculate Rent Range

```
RENTAL ANALYSIS
===============
Adjusted comp values: [$X, $Y, $Z, ...]
Average adjusted rent: $X,XXX/month
Median adjusted rent: $X,XXX/month

RENT RANGE:
Conservative (low): $X,XXX — bottom of comp range, suitable for fast lease-up
Mid (recommended): $X,XXX — market rate, target for most situations  
Aggressive (high): $X,XXX — top of market; expect 30-60+ days to place tenant

Recommended Asking Rent: $X,XXX/month
```

### 6. Rent-to-Price Ratio (if ARV provided)

```
RENT-TO-PRICE ANALYSIS
======================
ARV: $XXX,XXX
Monthly Rent: $X,XXX
Gross Rent Multiplier (GRM): ARV / (Rent × 12) = X.X years
Rent-to-Price Ratio: (Rent / ARV) × 100 = X.XX%

Benchmarks:
1%+ rule: $1 rent per $100 purchase price (strong cash flow market)
0.75-1%: Acceptable in most markets
0.5-0.75%: Common in higher-priced markets, thinner margins
<0.5%: Appreciation play; cash flow likely negative

Status: [MEETS/NEAR/BELOW] 1% rule at X.XX%
```

### 7. Quick Cash Flow Check (Optional)

```
QUICK CASH FLOW ESTIMATE
========================
Monthly Rent: $X,XXX
Vacancy (8%): -$XXX
Management (10%): -$XXX
Taxes (est.): -$XXX
Insurance (est.): -$XXX
Maintenance (est. 10%): -$XXX
────────────────────────
Gross Operating Income: $X,XXX
Operating Expenses: -$X,XXX
Net Operating Income (NOI): $X,XXX

(Add mortgage payment for cash-on-cash calculation)
```

### 8. Market Observations

Note any market conditions observed:
- Are rentals moving fast or sitting? (days on market)
- Are landlords offering concessions (1 month free, etc.)?
- Seasonal demand factors (college town, tourist area)
- New supply coming (new apartment complexes)
- Employment/economic trends affecting demand

## Example Prompt

```
Find market rent for: 1234 Main St, Denver CO 80205
3 bed / 2 bath, 1,450 sqft, post-rehab condition A
Amenities: 1-car garage, W/D hookups, no pets, central A/C
Long-term rental
ARV: $285,000
```

## Scripts

### rent-range-formatter.md
Output format for sharing with partners/clients:

```
MARKET RENT ANALYSIS
Property: [Address]
Date: [Today]
Beds/Baths: [X/X] | Sqft: [XXXX] | Amenities: [List]

COMPARABLE RENTALS:
[Table from Step 3]

RENT RECOMMENDATION:
Conservative: $X,XXX/month
Market Rate: $X,XXX/month ← RECOMMENDED
Top of Market: $X,XXX/month

INVESTMENT METRICS:
ARV: $XXX,XXX
Rent-to-Price: X.XX%
GRM: X.X years
[1%/0.75%/Below 0.75% rule indicator]

MARKET NOTES:
[Observations from Step 8]
```

### rent-to-price-checker.py
```python
def rent_to_price_analysis(arv, monthly_rent):
    """Calculate rent-to-price metrics for investment analysis."""
    
    annual_rent = monthly_rent * 12
    grm = arv / annual_rent
    rtp_ratio = (monthly_rent / arv) * 100
    
    # Benchmark assessment
    if rtp_ratio >= 1.0:
        benchmark = "STRONG — Meets 1% rule, excellent cash flow potential"
        emoji = "✅"
    elif rtp_ratio >= 0.75:
        benchmark = "ACCEPTABLE — Near 1% rule, solid cash flow likely"
        emoji = "🟡"
    elif rtp_ratio >= 0.5:
        benchmark = "MARGINAL — Below 1% rule, thin margins, verify expenses"
        emoji = "⚠️"
    else:
        benchmark = "WEAK — Appreciation play only, likely negative cash flow"
        emoji = "🔴"
    
    return {
        'monthly_rent': monthly_rent,
        'annual_rent': annual_rent,
        'arv': arv,
        'grm': round(grm, 1),
        'rtp_ratio': round(rtp_ratio, 2),
        'benchmark': benchmark,
        'emoji': emoji
    }

# Example:
# result = rent_to_price_analysis(285000, 1850)
# print(f"Rent-to-Price: {result['rtp_ratio']}% {result['emoji']}")
# print(f"Assessment: {result['benchmark']}")
```

## Vacancy Rate Reference (from market-rent-research)

| Market Type | Vacancy Rate |
|------------|-------------|
| Hot metro (Austin, Phoenix) | 4-6% |
| Mid-tier city | 7-9% |
| Rural / small city | 8-12% |
| Class C neighborhoods | 10-15% |

## Rule of Thumb Checks
- **1% Rule:** Monthly rent ≥ 1% of purchase price = cash flow positive (rough check)
  - $180k purchase → need $1,800/mo rent to pass
- **2% Rule:** Monthly rent ≥ 2% of purchase = strong cash flow (rare in today's market)
- **GRM (Gross Rent Multiplier):** Price ÷ Annual Rent — under 10 is strong

## Cap Rate
```
Cap Rate = (Annual NOI ÷ Purchase Price) × 100
```

## Quick Cash Flow Snapshot (from market-rent-research)
```
Monthly Rent:           $[X]
- Vacancy (8%):        -$[X]
- Property Mgmt (8%):  -$[X]    (skip if self-managing)
- Taxes (annual ÷ 12): -$[X]
- Insurance:           -$[X]
- Maintenance (1%/yr): -$[X]
= Net Operating Income (NOI): $[X]
- Debt Service (if financed): -$[X]
= Monthly Cash Flow:          $[X]
```

## Rent Trend Note
After pulling comps, note:
- Are rentals moving fast or sitting? (days listed)
- Are landlords offering concessions (1 month free)?
- Seasonal demand factors
- New supply coming (new apartment complexes)
- RISING / FLAT / DECLINING trend for the submarket

## STR (Short-Term Rental) Note
If analyzing for Airbnb/VRBO:
1. Check AirDNA (`https://www.airdna.co/`) for market data
2. Search active comparable listings on Airbnb for the area
3. Note: STR income is typically 1.5-3x LTR but with higher expenses (furnishing, cleaning, management at 20-30%)
4. Check local regulations — many markets restrict STR
5. Calculate based on projected occupancy (conservative: 60-65%, optimistic: 75-80%)

## Notes
- Always use **rented** comps over active listings when possible — active listings may be overpriced
- Long Days on Market (30+ days) = active listing is likely above market
- In landlord-friendly markets, run at market rate; in tenant-heavy markets, price slightly below to reduce vacancy
- Factor in local rent control laws before projecting long-term rent growth
- For BRRRR analysis, use conservative rent — lenders underwrite conservatively
