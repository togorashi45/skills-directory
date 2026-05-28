# Note Investing Evaluator — Skill #78

## Description
Analyze performing and non-performing real estate notes (mortgage notes, deeds of trust, land contracts). Evaluates UPB, LTV, BPO, yield, and risk grade. Helps investors determine whether to buy, price, or pass on a note — and what exit strategy to pursue.

Use when: evaluating a note tape from a fund/broker, pricing a single note purchase, deciding between performing vs. non-performing strategy, or analyzing the yield on a note you're creating (via seller finance or wrap).

## Trigger Phrases
- "Analyze this note"
- "Should I buy this note?"
- "Non-performing note — is it worth it?"
- "Price this note"
- "Note tape analysis"
- "What's the yield on this note?"
- "Performing vs. non-performing note"
- "Note investing — does this deal work?"
- "UPB, LTV, BPO analysis"

## Inputs Required
- UPB (unpaid principal balance)
- Interest rate and monthly payment
- Remaining term
- Property: type, state, address or zip, estimated value (BPO/ARV)
- Loan type: 1st lien, 2nd lien, land contract
- Borrower status: performing / non-performing / sub-performing
- Your purchase price (or ask: what price should I pay?)
- Your target yield / exit strategy

## Key Terms Defined
- **UPB** — Unpaid Principal Balance (what the borrower owes)
- **BPO** — Broker Price Opinion (estimated property value)
- **LTV** — Loan-to-Value (UPB / BPO)
- **NPV** — Net Present Value
- **ITB** — Investor's Target Basis (what you pay)
- **YTM** — Yield to Maturity
- **Re-performing** — NPL returned to payments after workout

## What This Skill Produces
1. **Note Summary Card** — all key metrics at a glance
2. **Risk Grade** — A through D based on LTV, lien position, state laws, borrower status
3. **Pricing Analysis** — what to pay for target yield (8%, 12%, 15%, 18%)
4. **Yield Calculation** — YTM at various purchase prices
5. **Exit Strategy Matrix** — re-perform, foreclose + sell, deed-in-lieu, modify, sell the note
6. **Go / No-Go Recommendation**

## Step-by-Step Process

### Step 1 — Gather Note Data

Collect from tape or seller:
- UPB, rate, payment, remaining term
- Property address and estimated value (BPO)
- Lien position (1st or 2nd)
- Loan type (conventional, land contract, wrap, seller finance)
- Borrower status (current, 30/60/90+ days late, bankruptcy, vacant)
- State (foreclosure timelines vary wildly)

### Step 2 — Calculate Core Metrics

**LTV:**
```
LTV = UPB / BPO × 100
Good: <70% | Acceptable: 70-80% | Risky: 80%+ (especially NPL)
```

**Yield at Various Purchase Prices:**
```
Use: rate = RATE(nper, -pmt, pv, 0) × 12
Where pv = your purchase price (negative), pmt = monthly payment, nper = remaining months
```

Quick yield table example:
| Purchase Price | YTM |
|---------------|-----|
| 100% of UPB | 6.5% (face rate) |
| 80% of UPB | ~9.2% |
| 65% of UPB | ~12.8% |
| 50% of UPB | ~18.1% |

**Equity Cushion (for NPL):**
```
Equity Cushion = BPO - UPB
After Foreclosure Basis = Purchase Price + Foreclosure Costs
Post-Foreclosure Profit = BPO - After Foreclosure Basis
```

### Step 3 — Risk Grade Matrix

| Grade | LTV | Lien | Status | State | Meaning |
|-------|-----|------|--------|-------|---------|
| A | <60% | 1st | Performing | Judicial <12mo | Low risk, yield 8-10% |
| B | 60-75% | 1st | Performing | Any | Solid, yield 10-13% |
| C | 75-85% | 1st | Sub-performing | Non-judicial | Moderate, yield 13-16% |
| D | 85%+ | 2nd | Non-performing | Judicial 24mo+ | High risk, yield 18%+ or flip |

**State foreclosure speed matters:**
- Fast (non-judicial, <6mo): TX, GA, CO, AZ — better for NPL
- Slow (judicial, 12-24mo): NY, NJ, FL, IL — need bigger discount
- Very slow (24mo+): NY, NJ — avoid unless massive discount

### Step 4 — Pricing Analysis

**For Performing Notes:**
```
Price for 12% yield:
P = PMT × [1 - (1 + 0.12/12)^(-n)] / (0.12/12)
Where PMT = monthly payment, n = remaining months
```

**For Non-Performing Notes (foreclosure path):**
```
Max Price = (BPO × 0.65) - Foreclosure Costs - Carrying Costs - Profit Margin
Foreclosure costs: $3K-$15K depending on state
Carrying costs: 6-18 months holding
Target: 30-50 cents on dollar for NPL
```

**For Re-Performance Path:**
```
If borrower re-performs after workout:
NPV = sum of modified payments discounted at target yield
Compare to foreclosure path — take higher of the two
```

### Step 5 — Exit Strategy Matrix

| Strategy | Best For | Timeline | Profit Source |
|---------|---------|----------|--------------|
| **Hold to maturity** | Performing notes, stable rate | Term of note | Monthly yield |
| **Re-perform + hold** | NPL with contactable borrower | 3-6mo workout | Yield post-modification |
| **Re-perform + sell note** | NPL you don't want to hold | 3-12mo | Note sale premium |
| **Foreclose + REO flip** | NPL, no borrower cooperation, strong equity | 6-18mo | REO profit |
| **Deed-in-lieu** | Borrower wants out, you want property fast | 1-3mo | Faster than foreclosure |
| **Sell the note** | Quick exit, you bought below market | Anytime | Discount arbitrage |

### Step 6 — Deal Summary Card Output

```
NOTE ANALYSIS SUMMARY
──────────────────────────────────
Property: 456 Elm St, Tulsa OK 74105
UPB: $87,500 | BPO: $145,000 | LTV: 60.3%
Rate: 7.5% | Payment: $612/mo | Remaining: 278 months
Status: Non-Performing (90+ days)
Lien: 1st position | State: Oklahoma (non-judicial)

PRICING ANALYSIS:
At $65,000 (74% of UPB): Yield = 13.1% performing
At $52,000 (59% of UPB): Yield = 17.8% performing
At $52,000: Foreclosure path profit = $145K × 0.85 - $52K - $8K costs = $63K

RISK GRADE: B+ (Low LTV, 1st lien, fast foreclosure state)

RECOMMENDATION: Offer $52,000-$58,000
Target: Re-performance or foreclose + flip REO
Strong equity cushion protects downside
──────────────────────────────────
```

## Notes
- Pairs with `re-seller-financing` and `re-wrap-mortgage` (when you're the note creator, not buyer)
- Pairs with `re-subject-to-analyzer` (evaluating underlying existing debt)
- Key data sources: FCI Exchange, Paperstac, Cascade Note, BiggerPockets note forums
- Always order a title search before closing on a note
- 2nd lien notes: deeply discounted for a reason — 1st lien must be current or you're responsible
- Recommend note servicer (AMER, Allied, Madison) for all performing note acquisitions
