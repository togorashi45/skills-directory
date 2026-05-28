# Cash Offer Analyzer — SKILL.md

## Description
Evaluate incoming cash offers on wholesale deals. Score and compare offers by price, proof of funds, close speed, contingencies, and reliability signals. Identify red flags and help you choose the best buyer — not just the highest bidder.

## When to Use
- You receive multiple offers on a wholesale deal
- A buyer submits an offer and you need to evaluate it quickly
- You're deciding between a higher offer with contingencies vs. a lower clean offer
- You want to counter or negotiate from a position of knowledge

## Inputs
- Offer price
- Buyer name / company
- Proof of funds (amount, institution, date)
- Earnest money deposit (amount, hard/soft)
- Requested close date
- Contingencies listed (inspection, financing, partner approval, etc.)
- Past relationship with buyer (new vs. repeat)
- Any special terms or requests

## Outputs
- Offer scorecard (0-100)
- Comparative matrix if multiple offers
- Red flag list
- Counter-offer recommendation
- Decision recommendation with rationale

## Steps

### 1. Input All Offer Details
Provide all terms from the offer. The more complete, the better the analysis.

### 2. Run the Scorecard
Marcus scores each offer across 5 dimensions (20 points each):

| Dimension | What's Evaluated |
|---|---|
| **Price** | How close to asking? Any gap to fill? |
| **Proof of Funds** | Current, verified, sufficient amount? |
| **Earnest Money** | Amount and is it hard (non-refundable)? |
| **Close Speed** | Can they close by your assignment deadline? |
| **Reliability** | Contingencies, track record, red flags |

### 3. Red Flag Check
Marcus checks for:
- Proof of funds older than 30 days or from unknown source
- EMD under 1% of purchase price
- Inspection contingency on an as-is deal
- "Partner approval" clause (escape hatch)
- Buyer you've never worked with asking for extended due diligence
- Close date that bleeds past your contract expiration

### 4. Get Counter or Decision
Based on score, Marcus recommends:
- **Accept** — Clean deal, solid buyer, fair price
- **Counter** — Deal is close; here's what to push on
- **Decline** — Too many red flags; here's why

## Example Prompts

**Single offer evaluation:**
> "Evaluate this offer: Buyer is Tom Harris (new buyer). Offering $92,000. POF shows $150K in Chase checking, dated last week. EMD $2,000 (soft). Wants to close in 21 days. No contingencies listed. My contract expires March 31. Should I take it?"

**Multiple offer comparison:**
> "I have two offers on [address]:
> Offer A: $95K, POF verified, $5K hard EMD, closes March 28, no contingencies
> Offer B: $98K, POF not yet received, $1K soft EMD, wants 30 days, inspection contingency
> Which one is better and what should I counter?"

**Counter-offer advice:**
> "Buyer offered $88K on a deal I need $92K for. They have solid POF and can close in 10 days. How should I counter and what's my leverage?"

**Red flag check:**
> "Buyer submitted an offer with a 'partner approval' clause and a 45-day close. My contract expires in 30 days. Is this a red flag? What should I do?"

## Offer Scorecard Template

```
## Offer Analysis — [Address] — [Date]

**Buyer:** [Name / Company]
**Offer Price:** $[amount]

### Score Breakdown (out of 100)

| Category | Score | Notes |
|---|---|---|
| Price | /20 | [% of asking, gap analysis] |
| Proof of Funds | /20 | [Current? Sufficient? Verified?] |
| Earnest Money | /20 | [$amount, hard/soft] |
| Close Speed | /20 | [Days to close vs. deadline] |
| Reliability | /20 | [Contingencies, track record, red flags] |
| **TOTAL** | **/100** | |

### Red Flags
- [ ] POF issue: [details]
- [ ] EMD too low
- [ ] Contingency risk: [details]
- [ ] Timing issue: [details]

### Recommendation
[ ] Accept  [ ] Counter at $[amount]  [ ] Decline

**Rationale:** [1-2 sentences]
```

## Counter-Offer Cheat Sheet

| Situation | Counter Move |
|---|---|
| Buyer is solid but low | Counter at ask + hold firm 24h |
| Competing offers exist | "Best and final by [date/time]" |
| Contingency is a concern | Ask for hard EMD to offset risk |
| Close date is tight | Ask for faster close or gap coverage |
| New buyer, unknown | Require larger hard EMD before accepting |

## Notes
- Never accept verbal proof of funds — require a screenshot or letter
- Hard EMD is always better than soft — don't be shy about asking
- A lower clean offer often beats a higher contingency-heavy offer
- Know your contract expiration date before you negotiate — it sets your leverage
- Repeat buyers get more flexibility; new buyers need more scrutiny
