# Market Rent Analyzer — Skill #163

## Description
Input any rental property's specs and location → AI pulls comps from Rentometer, Zillow Rent, Apartments.com, Craigslist, and Facebook Marketplace, adjusts for amenities, and returns a recommended rent range with confidence tier. Built for landlords, property managers, and investors pricing a vacancy or evaluating a new acquisition.

> **Related:** Skill #13 (Market Rent Bot) covers the same core comp pull for deal analysis context. Skill #163 is the tenant-facing / PM-workflow version — optimized for vacancy pricing with confidence scoring, days-to-lease estimates, and syndication-ready output.

## When to Use
- Pricing a vacant unit before listing
- Evaluating whether a current tenant's rent is at market
- Analyzing a potential acquisition's rent potential
- Setting rent on a BRRRR or flip-to-rent property
- Responding to a tenant's request for rent reduction with market data

## Inputs
- Property address (or city + neighborhood if address-sensitive)
- Beds / baths / square footage
- Property type: SFR, duplex, triplex, apartment, townhome
- Condition: A (turnkey), B (average), C (dated)
- Amenities: garage, W/D in-unit, W/D hookups, yard, pets allowed, utilities included, central A/C
- Target lease type: long-term (12-month), month-to-month, mid-term (MTR 1-6 months)
- ARV or purchase price (optional — for rent-to-price analysis)

## Outputs
- Rental comp table (4-8 comps)
- Adjusted rent range: conservative / market rate / aggressive
- Single recommended asking rent
- Confidence tier: HIGH / MEDIUM / LOW (based on comp density)
- Estimated days-to-lease at each price point
- Rent-to-price ratio (if ARV provided)
- Optional: shareable summary block for partners or clients

## Steps

### 1. Gather Inputs
Confirm all required inputs. Ask if any are missing. Note condition grade and key amenities — these drive the adjustment math.

### 2. Pull Rental Comps

Search in this order. Use web_search or browser for live data.

**Primary Sources:**
1. **Rentometer** — https://www.rentometer.com — enter address for instant percentile comps
2. **Zillow Rental Manager** — https://www.zillow.com/rental-manager/price-my-rental/ — Zestimate Rent
3. **Apartments.com** — search active rentals in same zip/neighborhood
4. **Craigslist** — craigslist.org → Housing → Apts/Housing for Rent (filter by beds/area)
5. **Facebook Marketplace** — search rentals in neighborhood
6. **Redfin / Realtor.com** — secondary rental estimates

**Comp selection criteria:**
- Same bed/bath count (±1 acceptable)
- Same property type
- Same zip code or adjacent zip (within 1 mile in urban; 3 miles in rural)
- Active listings or rented within 90 days
- Note: active listing price ≠ actual leased price (active listings often run 3-8% above market)

**Target:** 5-8 comps minimum. Flag if fewer than 4 are available (low confidence market).

### 3. Build Comp Table

```
ADDRESS / AREA       | Type  | Bed/Ba | Sqft  | Rent/Mo | $/sqft | Amenities           | Status / DOM
------------------------------------------------------------------------------------------------------
123 Oak St           | SFR   | 3/2    | 1,450 | $1,850  | $1.28  | Garage, W/D hookup  | Active 14d
456 Elm Ave          | SFR   | 3/2    | 1,380 | $1,800  | $1.30  | No garage           | Leased 30d ago
789 Pine Rd          | SFR   | 3/1.5  | 1,400 | $1,750  | $1.25  | W/D hookup          | Active 45d+
[etc.]
```

### 4. Apply Rental Adjustments

Adjust each comp to match subject property:

| Amenity / Factor              | Adjustment (monthly) |
|-------------------------------|----------------------|
| Bedroom (per bedroom)         | ±$75–150             |
| Bathroom (per bath)           | ±$50–100             |
| Square footage (per 100 sqft) | ±$30–60              |
| 1-car garage                  | ±$75–150             |
| 2-car garage                  | ±$100–200            |
| W/D in-unit                   | ±$75–100 vs hookups  |
| W/D hookups vs. shared/none   | ±$50–75              |
| Pet-friendly premium          | ±$50–100             |
| Fenced yard                   | ±$50–100             |
| Updated kitchen/bath          | ±$100–200            |
| Utilities included (per util) | ±actual cost         |
| Central A/C                   | ±$50–75 vs. window   |
| Condition A vs. B             | ±$75–150             |
| Condition B vs. C             | ±$50–100             |

### 5. Calculate Rent Range

```
RENTAL ANALYSIS — [Address]
============================
Adjusted comp values: $X, $X, $X, $X, $X
Mean adjusted rent:   $X,XXX/mo
Median adjusted rent: $X,XXX/mo

RENT RANGE:
Conservative: $X,XXX — price to lease in 7-14 days; zero vacancy risk
Market Rate:  $X,XXX — RECOMMENDED; typical 14-21 day lease-up
Aggressive:   $X,XXX — top of market; expect 30-60+ days; qualify tenants carefully

Recommended Asking Rent: $X,XXX/month
```

### 6. Confidence Tier

| Comp Count | Comp Match Quality  | Confidence |
|------------|---------------------|------------|
| 6+ comps   | Same type, same zip | HIGH       |
| 3-5 comps  | Similar type/area   | MEDIUM     |
| <3 comps   | Mixed type or area  | LOW — note limitations |

LOW confidence = flag explicitly. Recommend pricing at conservative end until more market data is available.

### 7. Days-to-Lease Estimate

| Price Point   | Typical Days to Lease |
|---------------|-----------------------|
| Conservative  | 7–14 days             |
| Market Rate   | 14–21 days            |
| Aggressive    | 30–60+ days           |

Note: hot markets compress this. Slow markets extend it. Adjust based on DOM observed in comps.

### 8. Rent-to-Price (if ARV/purchase price provided)

```
RENT-TO-PRICE ANALYSIS
========================
Purchase Price / ARV: $XXX,XXX
Monthly Rent (recommended): $X,XXX
Annual Rent: $XX,XXX
GRM (Gross Rent Multiplier): X.X years
Rent-to-Price Ratio: X.XX%

Benchmarks:
✅ 1%+     — Meets 1% rule; strong cash flow market
🟡 0.75–1% — Acceptable; verify expenses closely
⚠️ 0.5–0.75% — Thin margins; appreciation market
🔴 <0.5%   — Likely negative cash flow; pure appreciation play

Status: [MEETS / NEAR / BELOW] 1% rule at X.XX%
```

### 9. Market Notes
After comp pull, note:
- Average days on market for active listings in area
- Any concessions observed (first month free, waived deposit)
- Seasonal demand factors (college town, winter slow, summer peak)
- New supply coming (new apartment complexes under construction)
- Overall trend: RISING / FLAT / DECLINING

### 10. Optional — Shareable Summary Block

```
MARKET RENT ANALYSIS
====================
Property:  [Address]
Date:      [Today]
Type:      [SFR/Duplex/etc.] | [X bed / X bath] | [X,XXX sqft]
Condition: [A/B/C] | Key Amenities: [list]

COMPS REVIEWED: X comparable rentals

RENT RECOMMENDATION:
Conservative: $X,XXX/mo  (7–14 day lease-up)
Market Rate:  $X,XXX/mo  ← RECOMMENDED (14–21 day lease-up)
Top of Market:$X,XXX/mo  (30–60+ day lease-up)

CONFIDENCE: [HIGH / MEDIUM / LOW]

INVESTMENT METRICS:
Rent-to-Price: X.XX% | GRM: X.X years
[1% rule status]

MARKET NOTES:
[Key observations]

Prepared by Marcus (AI Operations) | RE Reset
```

## Mid-Term Rental (MTR) Note
For 1-6 month furnished rentals (traveling nurses, relos, corporate):
- Price at 1.5–2.5x LTR rate depending on furnishing quality
- Check Furnished Finder (furnishedfinder.com) and Airbnb for comps
- Factor: utilities included, furnishings, all bills
- Typical tenant: traveling nurse, corporate relo, divorce/transition situation
- Demand signal: hospital proximity + employer density

## STR (Short-Term Rental) Note
For Airbnb/VRBO analysis:
- Pull AirDNA (airdna.co) for occupancy, ADR, RevPAR data
- Conservative projection: 60-65% occupancy
- Optimistic: 75-80% occupancy
- STR income = 1.5–3x LTR but with higher expenses (furnishing, cleaning, 20-30% management)
- Always check local STR regulations before committing

## Quick Scripts

### Rent-to-Price Calculator
```python
def rent_to_price(arv, monthly_rent):
    annual = monthly_rent * 12
    grm = arv / annual
    rtp = (monthly_rent / arv) * 100
    
    if rtp >= 1.0:
        status = "✅ MEETS 1% rule"
    elif rtp >= 0.75:
        status = "🟡 NEAR 1% rule — acceptable"
    elif rtp >= 0.5:
        status = "⚠️ BELOW 1% rule — thin margins"
    else:
        status = "🔴 WEAK — likely negative cash flow"
    
    return {
        "monthly_rent": monthly_rent,
        "annual_rent": annual,
        "grm": round(grm, 1),
        "rtp_pct": round(rtp, 2),
        "status": status
    }
```

## Rules of Thumb
- Always prefer **leased comps** over active listings — active may be overpriced
- Long DOM (30+ days on active listing) = above market signal
- In landlord markets: price at market; in tenant markets: price 2-3% below to cut vacancy
- Never factor in upgrades not visible to prospects (electrical, plumbing, HVAC)
- Run conservative rent for lender/BRRRR underwriting — lenders underwrite tight
