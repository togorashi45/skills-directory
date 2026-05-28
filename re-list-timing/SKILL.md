# Skill: List Timing Advisor (#104)

## Description
Analyzes holding costs, market velocity, and renovation completion status to recommend the optimal listing date for a flip or property sale. Answers: "When should I list this?"

## When to Use
- Renovation is nearing completion — when to hit the market?
- Deciding between listing now (incomplete) vs. waiting for full completion
- Seasonal market considerations (holiday slowdowns, spring surge)
- Multiple properties in pipeline — which to list first?

## How It Works

### Step 1 — Gather Inputs

**Property Status:**
- Renovation completion percentage
- Estimated completion date
- Remaining punch list items (cosmetic vs. critical)
- Photography/staging readiness

**Financial Position:**
- Daily holding cost (hard money interest, taxes, insurance, utilities)
- Total investment to date
- Remaining renovation budget
- Target sale price / ARV

**Market Conditions:**
- Current avg DOM in this market/price band
- Active competing inventory count
- Seasonal patterns (local, not national)
- Pending/sold ratio (market momentum indicator)
- Any known market events (interest rate changes, new development, school year)

### Step 2 — Analyze Timing Scenarios

Run 3 scenarios:

**Scenario A — List Now (As-Is or Near Complete)**
```
List date: [Today/ASAP]
Condition: [X]% complete — [remaining items]
Expected DOM: [X] days (as-is premium adds [Y] days)
Holding cost to close: $[X] ([DOM + closing timeline] × daily cost)
Expected sale price: $[ARV × as-is discount factor]
Net profit: $[sale price - total investment - remaining holding costs]
```

**Scenario B — List at Completion**
```
List date: [Estimated completion date]
Condition: 100% complete, staged, photographed
Expected DOM: [X] days (market avg for this condition level)
Additional holding cost to completion: $[X]
Holding cost to close: $[X] (additional hold + DOM + closing)
Expected sale price: $[full ARV]
Net profit: $[sale price - total investment - all holding costs]
```

**Scenario C — Strategic List Date**
```
List date: [Optimal date based on market factors]
Rationale: [Why this date — e.g., "Spring market opens March 15",
  "Current competing inventory drops after Feb closings",
  "List Thursday for maximum weekend showing traffic"]
Expected DOM: [X] days
Net profit: $[calculated]
```

### Step 3 — Decision Framework

**List NOW if:**
- Daily holding cost > $100/day AND renovation is 90%+ complete
- Market is softening (rising DOM, increasing inventory)
- You have a buyer in hand or strong pre-market interest
- Remaining work is cosmetic only (paint, landscaping, staging)
- Competing inventory is low right now but rising

**WAIT if:**
- Major items incomplete (kitchen, bathrooms, HVAC) — these kill first impressions
- Seasonal upswing is within 30 days (spring market, post-holiday)
- Market DOM is short (<14 days) — a brief wait won't cost much in holding
- Photography isn't ready — bad photos = stale listing immediately
- Holding cost savings from waiting < expected price premium for complete property

**NEVER list if:**
- Property can't pass buyer inspection (safety, structural issues)
- No utilities connected (buyers can't visualize living there)
- Landscaping is destroyed (curb appeal kills online click-through)

### Step 4 — Optimal Day-of-Week Analysis

Based on MLS data patterns:
- **Thursday listing** → maximum visibility for weekend showings
- **Avoid Monday listing** → gets buried in weekend's new listings
- **Holiday weeks** → low activity, but less competition (can work for unique properties)
- **First week of month** → more qualified buyers (post-paycheck psychology)

### Step 5 — Output Recommendation

```
LIST TIMING ANALYSIS — [Address]

CURRENT STATUS:
Renovation: [X]% complete | Est. finish: [date]
Holding cost: $[X]/day ($[Y]/month)
Days held so far: [X] | Total carrying costs to date: $[X]

SCENARIO COMPARISON:
                    List Now    At Completion    Strategic Date
List Date:          [date]      [date]           [date]
Expected DOM:       [X] days    [X] days         [X] days
Sale Price:         $[X]        $[X]             $[X]
Total Hold Cost:    $[X]        $[X]             $[X]
Net Profit:         $[X]        $[X]             $[X]
Difference:         baseline    +$[X]/-$[X]      +$[X]/-$[X]

✅ RECOMMENDATION: [Scenario X]
Reason: [Clear, concise rationale — e.g., "Waiting 3 weeks to complete
costs $2,100 in holding but gains $8,000 in sale price. Net gain: $5,900."]

OPTIMAL LIST DATE: [Day, Date]
List on Thursday [date] for maximum weekend showing exposure.

PRE-LIST CHECKLIST:
☐ Final walkthrough
☐ Professional photography
☐ Staging [if applicable]
☐ MLS listing prep
☐ Buyer pre-marketing to hot leads
```

## Inputs
- Renovation status and timeline
- Financial position (investment, holding costs, target price)
- Market data (DOM, inventory, comps, seasonality)
- Buyer pipeline status (any pre-market interest?)

## Outputs
- **3-scenario comparison** with financials
- **Specific date recommendation** with day-of-week optimization
- **Pre-list checklist**
- **Risk assessment** for each timing option

## Notes
- Most flippers list too late (perfectionism) or too early (impatience). Both cost money.
- The math usually says: if the daily holding cost × days to complete > the price premium for completion, list now.
- Pre-marketing to your buyer list before MLS can reduce DOM significantly.
- "Coming soon" listings can build anticipation but can also create stale perception if overused.
- In hot markets, intentionally listing on a Thursday and taking "best and final" by Monday creates natural urgency.
