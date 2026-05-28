# Skill: Predictive Seller Scoring (#101)

## Description
Score leads by predicted seller motivation using data signals — equity, liens, vacancy, life events (divorce, probate, inheritance). Surfaces the highest-probability sellers so Jake works the hottest leads first instead of calling cold lists blind.

## When to Use
- Received a batch of leads from a list pull (PropStream, BatchLeads, DataTree, etc.)
- Running a direct mail campaign and want to prioritize follow-up calls
- Scrubbing a raw list before cold calling
- Building a "cherry-picked" A-list vs B-list vs C-list segmentation

## Scoring System

### Signal Categories & Point Values

**Equity Signals (max 30 pts)**
| Signal | Points |
|---|---|
| Equity ≥ 50% | 30 |
| Equity 30–49% | 20 |
| Equity 15–29% | 10 |
| Equity < 15% | 0 |
| Upside-down / negative equity | -10 |

**Motivation Signals (max 40 pts)**
| Signal | Points |
|---|---|
| Divorce / lis pendens | 20 |
| Probate / estate sale | 18 |
| Pre-foreclosure / NOD | 18 |
| Tax delinquent (2+ years) | 15 |
| Code violations on file | 12 |
| Vacant property | 12 |
| Inherited property | 10 |
| Absentee owner (out-of-state) | 8 |
| Landlord with eviction history | 8 |
| Long-term ownership (15+ yrs, no refi) | 6 |

**Property Condition Signals (max 20 pts)**
| Signal | Points |
|---|---|
| No recent permits pulled | 8 |
| Low assessed value vs market | 8 |
| Structural/roof issues (public records) | 6 |
| No improvements in 10+ years | 4 |

**Contact Signals (max 10 pts)**
| Signal | Points |
|---|---|
| Owner is an individual (not LLC) | 5 |
| Skip-traced phone verified | 3 |
| Owner lives locally | 2 |

### Score Tiers
| Total Score | Tier | Action |
|---|---|---|
| 70–100 | 🔥 A-List (Hot) | Call same day, mail priority, maximize touches |
| 45–69 | 🟡 B-List (Warm) | Include in standard sequence, follow up 2x/week |
| 20–44 | 🟢 C-List (Cool) | Low-priority, mail only or automated drip |
| 0–19 | ❄️ D-List (Cold) | Skip or archive; not worth manual effort |

## How to Use

### Input Format
Provide lead data in any of these formats:
- CSV export from PropStream / BatchLeads
- Manual lead details (address, owner info, equity %, known signals)
- Pasted property info from a list

### Process
1. Parse each lead's available data points
2. Map to scoring categories above
3. Sum total score → assign tier
4. Output prioritized list sorted by score (high → low)
5. Flag top 10 for immediate action

### Example Scoring
```
Property: 1234 Oak St, Lubbock TX
- Equity: 62% → 30 pts
- Divorce filing found → 20 pts
- Absentee owner → 8 pts
- No permits in 12 yrs → 8 pts
- Owner is individual → 5 pts
- Phone verified → 3 pts

TOTAL: 74 pts → 🔥 A-List
Recommended Action: Call today, send yellow letter this week
```

## Outputs
- Scored lead list (CSV or table format), sorted by score
- Tier breakdown: # of A/B/C/D leads
- Top 10 "call today" list with specific motivation notes per lead
- Suggested messaging angle per motivation type (see below)

## Messaging Angles by Motivation

| Motivation | Best Opening Line |
|---|---|
| Divorce | "I work with families going through transitions — sometimes selling quickly removes a big stressor." |
| Probate | "I specialize in helping families settle estates quickly and fairly." |
| Tax delinquent | "I can help you avoid foreclosure and walk away with cash in hand." |
| Vacant property | "I noticed the property at [address] may be vacant — I work with owners looking for a quick, hassle-free sale." |
| Pre-foreclosure | "You may have more options than you realize — I can help you sell before the bank takes it." |
| Absentee/landlord | "Managing property from a distance is exhausting — I buy as-is, no showings, quick close." |
| Long-hold | "You've owned it a long time — if you've ever thought about cashing out, I'd love to give you an offer." |

## Data Sources
- **PropStream** — equity, liens, MLS history, pre-foreclosure
- **BatchLeads** — skip trace, absentee flag, vacancy
- **DataTree / ATTOM** — tax data, ownership history, deed transfers
- **County Recorder** — divorce filings, probate, lis pendens
- **Code Enforcement** — violation history (usually public records portal)

## Notes
- Not a live ML model — this is a rule-based scoring system Marcus applies to lead data
- For bulk lists (1,000+ leads), export from Marcus to a Google Sheet with scores added
- Update scoring weights quarterly based on which leads actually converted
