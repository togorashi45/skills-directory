# Skill: AI Deal Predictor (#107)

## Description
Scores an inbound lead on its likelihood to close as a deal. Uses seller motivation signals, property distress indicators, equity position, and historical pattern matching to output a Deal Score (0-100) with a recommended action. Prioritizes Jake's time by separating hot leads from time-wasters.

## When to Use
- New lead comes in from cold call, direct mail, or inbound inquiry
- Prioritizing a batch of leads before follow-up
- Deciding whether to make an offer or keep in nurture
- Pre-qualifying leads before assigning to a caller

## Inputs
Required:
- Property address
- Seller motivation (why are they selling? — freeform)
- Equity estimate (or ARV vs. owed)
- Property condition (rough description or grade: A/B/C/D)

Optional (improves score):
- Time pressure ("need to sell in X days", "facing foreclosure")
- Call notes or conversation summary
- Lead source (cold call, direct mail, PPC, referral, driving for dollars)
- Days since first contact
- Seller asking price vs. your target price

## Outputs
- Deal Score: 0-100
- Tier: 🔴 Hot (80+) / 🟡 Warm (50-79) / 🟢 Nurture (25-49) / ⚫ Dead (<25)
- Top 3 factors driving the score
- Recommended next action (specific, not generic)
- Best strategy type (wholesale / sub-to / creative / hold)

## Scoring Methodology

### Motivation Score (40% weight)
| Signal | Points |
|--------|--------|
| Divorce, death in family, medical bills | 35-40 |
| Job loss, relocation, financial hardship | 25-35 |
| Tired landlord, fed up with property | 20-30 |
| Downsizing / moving to assisted living | 20-25 |
| Probate / inherited property | 20-30 |
| "Just seeing what I can get" | 5-10 |
| No clear motivation stated | 0-5 |

### Equity Score (30% weight)
| Position | Points |
|----------|--------|
| 50%+ equity (free and clear) | 28-30 |
| 30-50% equity | 20-27 |
| 15-30% equity | 10-19 |
| Under 15% / overleveraged | 0-9 |

### Condition & Market Score (20% weight)
| Signal | Points |
|--------|--------|
| Distressed / major repairs needed | 16-20 |
| Moderate repairs, off-market opportunity | 10-15 |
| Move-in ready, retail pricing | 0-9 |

### Urgency Score (10% weight)
| Signal | Points |
|--------|--------|
| Foreclosure / auction date set | 9-10 |
| Must sell within 30 days | 7-8 |
| 30-60 day timeline | 4-6 |
| No urgency expressed | 0-3 |

## Output Format

```
DEAL PREDICTOR — [Property Address]
Lead Source: [Source] | Date: [Date]

DEAL SCORE: [X]/100 — [Tier] [Emoji]

SCORE BREAKDOWN:
- Motivation: [X]/40 — [key signal]
- Equity: [X]/30 — [estimated position]
- Condition: [X]/20 — [property grade]
- Urgency: [X]/10 — [timeline signal]

TOP FACTORS:
1. [Strongest positive signal]
2. [Second signal]
3. [Concern or risk factor]

RECOMMENDED STRATEGY: [Wholesale / Sub-To / Creative Finance / Hold]

NEXT ACTION:
→ [Specific: "Book appointment this week", "Send offer today", "30-day drip sequence", "Dead — close the lead"]

NOTES: [Any nuance worth capturing]
```

## Example Prompts
- "Score this lead: [paste call notes or lead info]"
- "Rate this as a deal: inherited house, no mortgage, seller wants $180K, ARV $260K, needs $40K work"
- "Is this worth pursuing? [description]"
- "Batch score these 5 leads and rank them."

## Notes
- This is a scoring aid, not a substitute for Jake's judgment. Flag edge cases.
- If critical data is missing (equity, motivation), ask for it before scoring — a score without data is worse than no score.
- Pairs well with `lead-auto-qualifier` for intake and `offer-letter-drip` for follow-up
