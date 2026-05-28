# Skill: Price Reduction Advisor (#92)

## Description
Analyzes days on market vs. comps to recommend specific price reductions with projected offer probability changes. Takes the emotion out of pricing decisions with data-driven analysis.

## When to Use
- A flip or wholesale deal has been listed 14+ days with no offers
- Buyer feedback consistently mentions price
- Market is shifting and original pricing may be stale
- Jake needs to decide: hold price, reduce, or add incentives
- Seller is asking "should we lower the price?"

## How It Works

### Step 1 — Gather Deal & Market Data
- **Current listing price**
- **Original list price** (and any prior reductions)
- **Days on market (DOM)**
- **Showing count** and showing-to-offer ratio
- **Buyer feedback** (common objections — price, condition, layout, location)
- **Active competing listings** in the same market/price band
- **Recent comps** (closed within 90 days, similar profile)
- **Avg DOM for the market** (current absorption rate)
- **Holding costs** (monthly carrying cost for this property)

### Step 2 — Analyze Position

**Market Position Score:**

| Factor | Analysis |
|---|---|
| **DOM vs. Market Avg** | If your DOM > 1.5x market avg, you're overpriced or under-marketed |
| **Showings vs. Market** | High showings, no offers = price issue. Low showings = marketing or price issue. |
| **Price per sqft vs. comps** | Where does your property sit relative to recent sales? Top 25%? Bottom? |
| **Active competition** | How many similar properties are competing right now? Priced above or below? |
| **Absorption rate** | At current pace, how long until your market's inventory clears? |

**Diagnose the Problem:**

| Signal | Diagnosis |
|---|---|
| Many showings, zero offers | **Price is the issue.** Buyers like the property but can't make the numbers work. |
| Few showings, zero offers | **Price or marketing issue.** May need both a reduction and better exposure. |
| Offers coming in 10%+ below ask | **Priced 10-15% too high.** Market is telling you. |
| Offers close to ask but not converting | **Negotiation or terms issue.** May not need a price cut — try incentives. |
| No activity at all | **Major disconnect.** Either way overpriced, poorly marketed, or property has a stigma. |

### Step 3 — Generate Recommendation

**Option A — Strategic Price Reduction**
```
RECOMMENDATION: Reduce to $[new price] (a [X]% reduction)

Rationale:
- Current DOM: [X] days (market avg: [Y] days)
- Active comps at $[price range] are moving in [Z] days
- A $[reduction] cut puts you at $[price/sqft] per sqft — aligned with recent closings
- Projected impact: [X]% increase in showing activity, offer within [Y] days

Holding cost saved: At $[daily cost]/day, if this cut shaves [X] days off DOM,
you save $[savings] in carrying costs — more than the price reduction.
```

**Option B — Hold Price + Add Incentive**
```
RECOMMENDATION: Hold at $[price], add buyer incentive

Why: Showings are strong. Offers are close. Issue is closing gap, not price.
Suggested incentive:
- Offer $[X] closing cost credit
- Include appliance package ($[value])
- Offer repair credit of $[X] in lieu of fixing [issue]
- 7-day close bonus: reduce price $[X] for contract signed by [date]
```

**Option C — Major Repositioning**
```
RECOMMENDATION: Reduce to $[new price] (a [X]% reduction) + refresh marketing

Why: Property is stale. Market has shifted since listing.
- Re-photograph (or virtual staging if vacant)
- New listing description emphasizing [updated angle]
- Relaunch on MLS as "price improvement" (triggers new buyer alerts)
```

### Step 4 — Reduction Sizing Formula

**Conservative approach (tested in practice):**
- **First reduction (Day 14–21):** 3–5% below current price. Gets you to the next price band.
- **Second reduction (Day 30–45):** 5–8% below. You're now competing aggressively.
- **Nuclear option (Day 60+):** Price at or below lowest comp. Move it and move on.

**Quick math:**
```
Daily holding cost: $[X]
Days expected to save with reduction: [Y]
Holding cost savings: $[X × Y]
If savings > reduction amount → DO IT
```

### Step 5 — Output Report

```
PRICE REDUCTION ANALYSIS — [Address]

Current: $[price] | DOM: [X] days | Showings: [Y] | Offers: [Z]
Market avg DOM: [X] days | Your $/sqft: $[X] | Comp avg: $[Y]

DIAGNOSIS: [Price too high / Marketing issue / Terms issue / Market shift]

RECOMMENDATION: [Option A/B/C with specific numbers]

PROJECTED OUTCOME:
- New showing volume: +[X]%
- Est. days to offer: [X] days
- Holding cost savings: $[X]
- Net impact: [Positive/Negative $X after accounting for reduction]

RISK IF NO CHANGE:
- Continued DOM accumulation → stigma risk (buyers wonder "what's wrong with it")
- Additional holding costs: $[X] over next 30 days
- Comp erosion: newer/cheaper listings entering market
```

## Inputs
- Property details: address, price, DOM, showing data
- Comp data: recent sales, active listings, $/sqft
- Holding cost breakdown: mortgage/hard money, taxes, insurance, utilities, HOA
- Buyer feedback (if available)

## Outputs
- **Diagnosis** of why the property isn't moving
- **Specific price recommendation** with dollar amount and percentage
- **Projected outcome** including timeline and holding cost impact
- **Alternative options** (incentives, remarketing) when reduction isn't the best move

## Notes
- Emotion is the enemy of pricing decisions. This skill is about math, not feelings.
- "But I have $X into it" is not a pricing strategy. The market doesn't care about your basis.
- Price reductions work best when they move you into a new search bracket (e.g., $299K → $289K crosses the $300K filter).
- Never reduce by less than 2%. Small reductions signal desperation without changing buyer behavior.
- If you've reduced twice and still no offers, the deal has a bigger problem than price. Re-evaluate exit strategy.
