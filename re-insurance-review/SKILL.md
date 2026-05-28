# insurance-review

**Skill #70 — Insurance Review Bot**

Review property insurance quotes for real estate investors. Identifies coverage gaps, flags overpriced or underpriced policies, and benchmarks quotes against typical market rates for common investor property types.

## Trigger Phrases
- "Review this insurance quote"
- "Do I have the right coverage for this property?"
- "Is this a good insurance policy for a flip?"
- "What insurance do I need for a rental?"
- "Check my insurance for gaps"
- "What type of coverage do I need for a vacant property?"

## Inputs
- Insurance quote document or pasted quote details
- Property type (SFR, MFR, commercial, vacant land)
- Deal stage (acquisition, active rehab, occupied rental, vacant, for sale)
- Deal type (flip, rental, wholesale, sub-to, owner finance)
- Property value / ARV
- Location / state

## Outputs
- Coverage gap analysis
- Premium benchmarking vs. market rates
- Red flags in the policy
- Recommended coverage additions or removals
- Coverage checklist by property type and deal stage
- Questions to ask your insurance agent

## Steps

### Step 1: Identify Property Type and Deal Stage

**Coverage needs vary dramatically by:**
- Is the property **vacant** or **occupied**?
- Is it under **active renovation**?
- Is it a **rental** (tenant in place)?
- Is it a **commercial/multifamily** asset?

### Step 2: Apply Coverage Checklist

**Vacant Property (pre-rehab or between tenants):**
- [ ] **Vacant/Unoccupied Property Policy** (standard homeowners won't cover if vacant >30-60 days)
- [ ] Fire, vandalism, theft coverage (squatters, copper theft common risk)
- [ ] Liability coverage ($300k-1M minimum)
- [ ] No Coverage Gap: confirm "vacancy" definition in policy — some have 30-day, some 60-day clauses

**Active Rehab / Fix & Flip:**
- [ ] **Builder's Risk Policy** (covers structure during renovation)
- [ ] Includes materials on-site (lumber, fixtures, etc.)
- [ ] Contractor liability — are subs covered or do they need their own COI?
- [ ] Coverage for tools and equipment theft
- [ ] Completed value vs. in-progress value — confirm which applies
- [ ] Fire/casualty during construction
- [ ] Soft cost coverage (architectural plans, permits) — optional but useful

**Occupied Rental (long-term tenant):**
- [ ] **Landlord Policy / Dwelling Fire Policy (DP-3 preferred)**
- [ ] Replacement cost coverage (not actual cash value)
- [ ] Loss of rents / rental income coverage (typically 12 months)
- [ ] Liability coverage ($300k minimum; $1M preferred)
- [ ] Vandalism and malicious damage coverage
- [ ] Water damage coverage (not flood — that's separate)
- [ ] Optional: Tenant default / eviction coverage

**Short-Term Rental (Airbnb/VRBO):**
- [ ] STR-specific policy (standard landlord policies exclude STR)
- [ ] Homeaway/Airbnb host protection NOT a substitute for standalone policy
- [ ] Liability ($1M minimum)
- [ ] Theft by guests coverage

**Flood:**
- [ ] Is property in FEMA flood zone? Check FEMA Flood Map: msc.fema.gov
- [ ] NFIP or private flood insurance if in Zone A, AE, or VE
- [ ] Regular homeowners/landlord policy does NOT cover flood

**Umbrella / Excess Liability:**
- [ ] Personal umbrella policy ($1M-5M) above individual property policies
- [ ] Commercial umbrella if owning 5+ properties or commercial assets

### Step 3: Premium Benchmarking

**Typical ranges (vary widely by state, market, property condition):**

| Policy Type | Typical Annual Premium |
|-------------|----------------------|
| Landlord DP-3 (SFR, $150k property) | $800 - $1,800/yr |
| Vacant Property (6-month policy) | $500 - $1,500 |
| Builder's Risk (6-month flip) | $1,000 - $3,000 |
| STR Policy (SFR) | $1,500 - $4,000/yr |
| Multifamily (4-unit, $400k) | $2,500 - $5,000/yr |
| Commercial (small retail/office) | $3,000 - $10,000/yr |
| Personal Umbrella ($1M) | $150 - $400/yr |

**Red flags on pricing:**
- Quote is >50% above typical range → ask what's driving it (prior claims, crime rating, roof age)
- Quote is significantly below range → verify it's not ACV (actual cash value) instead of replacement cost
- Very low liability limits → usually means corners were cut

### Step 4: Red Flag Checklist

Review quote for these common problems:
- [ ] **Actual Cash Value (ACV)** instead of Replacement Cost — ACV depreciates payout
- [ ] **Coinsurance clause** — if property is underinsured, claims are prorated
- [ ] **Exclusions** — check for mold, water backup, ordinance/law exclusions
- [ ] **Vacancy clause** — if tenant leaves, does coverage lapse after 30/60 days?
- [ ] **No loss of rents** — leaves investor exposed if property is uninhabitable after claim
- [ ] **Low liability limits** — under $300k on any investment property is a red flag
- [ ] **Named perils only** — all-risk (open peril) policies are superior
- [ ] **No water backup coverage** — common expensive claim not covered by base policy

### Step 5: Output Review Report

```
INSURANCE REVIEW — [Property Address]
Policy Type: [Landlord / Builder's Risk / Vacant / etc.]
Insurer: [Carrier Name]
Annual Premium: $[Amount]

COVERAGE ASSESSMENT:
✅ Good: [List what's well covered]
⚠️  Gap: [List missing or inadequate coverage]
❌ Red Flag: [List problems that need immediate attention]

BENCHMARKING:
Your premium: $[X]
Market range for this property type: $[low] - $[high]
Assessment: [Reasonable / High / Low — investigate]

RECOMMENDED CHANGES:
1. [Add/Remove/Adjust specific coverage]
2. [...]

QUESTIONS FOR YOUR AGENT:
1. "Is this replacement cost or actual cash value?"
2. "What's the vacancy clause and when does coverage lapse?"
3. "Is loss of rents included?"
4. [Additional specific questions]
```

## Example Prompts

### Flip Insurance Review
```
I'm closing on a flip next week. Here's the builder's risk quote my agent sent. It's a 1960s 3/2 in Dallas worth about $180k ARV, currently needs $45k in work. Is this coverage adequate?

[paste quote details]
```

### Rental Portfolio Gap Analysis
```
I have 6 rentals in Oklahoma. I just got renewal quotes for all of them. Can you review them for gaps and tell me if the pricing seems reasonable?
```

### "What do I need?" for a new deal
```
I'm buying a vacant house in Memphis to flip. What insurance do I need before closing, during renovation, and after listing?
```

## Scripts

### Coverage Checklist by Deal Stage
Always output a checklist matching the deal stage:
1. Pre-close / under contract → what to have in place at closing
2. During renovation → builder's risk checklist
3. Stabilized rental → landlord policy checklist
4. Vacant between tenants → vacancy policy triggers

### Premium Benchmarker
When given a quote, compare against the typical ranges above and flag if outside normal range. Ask: What's the property's age, condition, location, and prior claims history?

### 5 Questions to Ask Any Insurance Agent
1. Is this replacement cost or actual cash value?
2. What's the vacancy clause — how many days until coverage lapses?
3. Does this include loss of rents?
4. What's excluded? (Specifically ask about: mold, water backup, ordinance/law)
5. Is there a coinsurance clause, and what's the minimum coverage requirement?

## Notes
- This skill benchmarks and identifies gaps — always confirm final decisions with a licensed insurance agent
- State-specific requirements vary (Florida windstorm, California earthquake, coastal flood zones)
- Get multiple quotes — rates vary significantly by carrier for investor properties
- Recommended carriers for investors: Steadily, National Real Estate Insurance Group (NREIG), Darr Equipment, Erie, Lloyd's markets for unusual properties
