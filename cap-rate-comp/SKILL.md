# Cap Rate Comp Tool — SKILL.md

## Description
Pulls comparable cap rates by asset class, submarket, and property vintage. Calculates implied value at different cap rates, cap rate spread vs. 10-year Treasury, and helps Jake determine whether a listed price is justified by local market cap rates or if there's room to negotiate.

## When to Use
- Evaluating whether a seller's asking price is at market
- Determining exit value at different stabilized cap rates
- Comparing cap rates across asset classes (SFR vs. small MF vs. large MF vs. commercial)
- Building lender packages that show market-rate cap rate support

## Inputs
| Field | Required | Notes |
|-------|----------|-------|
| Property type | Yes | SFR, duplex, 5-24 unit, 25-100 unit, 100+ unit, retail, industrial |
| Submarket / MSA | Yes | City + state minimum |
| Asset class | Yes | A, B, or C |
| Year built / vintage | No | Pre-1980, 1980-2000, 2000+ |
| NOI | Yes | For value calculation |
| Asking price | No | To compare vs. implied cap rate |
| 10-year Treasury rate | No | Defaults to current; provide if stress-testing |

## Outputs
1. **Market Cap Rate Range** — low/mid/high for the asset type and submarket
2. **Implied Value** — at low, mid, and high cap rates using input NOI
3. **Asking Price Analysis** — where the ask sits vs. market (above/at/below)
4. **Cap Rate Spread** — vs. current 10-year Treasury
5. **Exit Value Scenarios** — value at 3 different exit cap rates
6. **Negotiation Insight** — plain-English read on whether the price is defensible

## Steps

### Step 1 — Identify Market Cap Rates
Use known benchmarks and any local comp data provided. If web search is available, search for "[city] [asset type] cap rate 2025" to pull recent brokerage reports.

**National benchmarks (mid-2025 estimates):**

| Asset Type | Class A | Class B | Class C |
|-----------|---------|---------|---------|
| SFR (stabilized rental) | 4.5-5.5% | 5.5-6.5% | 7.0-8.5% |
| 2-4 unit | 5.0-6.0% | 6.0-7.5% | 7.5-9.0% |
| 5-24 unit MF | 5.0-6.0% | 5.5-7.0% | 7.0-8.5% |
| 25-100 unit MF | 4.5-5.5% | 5.5-6.5% | 6.5-8.0% |
| 100+ unit MF | 4.0-5.0% | 5.0-6.0% | 6.0-7.5% |
| NNN Retail | 5.0-6.5% | 6.5-8.0% | 8.0-10%+ |
| Industrial | 4.5-5.5% | 5.5-7.0% | 7.0-9.0% |

Adjust for local market:
- Gateway/top-10 MSA: compress 50-100bps
- Secondary market: use benchmark
- Tertiary/rural: expand 50-150bps

### Step 2 — Calculate Implied Values
```
Value at Cap Rate = NOI / Cap Rate
Example: NOI $100,000 at 5.5% cap = $100,000 / 0.055 = $1,818,182
```
Run at low, mid, and high market cap rates.

### Step 3 — Analyze Asking Price
```
Asking Cap Rate = NOI / Asking Price
Compare to market range
```
Classify: Well below market (overpriced) | At market | Below market (well-priced)

### Step 4 — Cap Rate Spread Analysis
```
10yr Treasury yield (current, e.g., 4.40%)
Spread = Market Cap Rate - Treasury Yield
Historical normal spread: 150-300bps
```
If spread is compressed (<150bps), the market is pricey relative to risk-free rate.

### Step 5 — Exit Scenarios
Show what the asset is worth at 3 potential exit cap rates (conservative, base, aggressive):
| Exit Cap Rate | Exit Value | Equity Gain/Loss |
|--------------|-----------|-----------------|
| 5.0% | | |
| 5.5% | | |
| 6.0% | | |

### Step 6 — Negotiation Insight
Plain-English summary: "At $1.8M ask, you're buying at a 4.9% cap in a 5.5-6.5% market. That's 60-160bps below market, which prices in upside that hasn't happened yet. Offer at $1.55M (6.0% cap) as an opening position."

## Example Prompt
"The seller is asking $2.1M for a 16-unit Class B apartment complex in Tulsa, OK. NOI is $126,000. Is the price at market? What's my entry cap rate and where does it sit vs. the Tulsa market? What's the value if I exit at a 6.5% cap in 5 years?"

## Reference Resources
- CBRE Cap Rate Survey (quarterly) — best institutional source
- Marcus & Millichap Market Reports — free, good for secondary markets
- CoStar / LoopNet comps — when access is available
- MSCI/RCA — institutional transaction data

## Scripts
See `scripts/` folder:
- `cap-rate-calc.py` — Input NOI + cap rates, output value matrix
- `spread-calculator.py` — Treasury yield + cap rate spread analysis
- `exit-scenario-table.py` — Multi-year exit scenario builder
