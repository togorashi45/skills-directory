# Note Tape Screener (AI) — Skill #128

## Description
Rapidly screen a note tape (list of notes for sale) to identify the best candidates for purchase. Filters by LTV, yield, state, lien position, payment status, and investor criteria. Produces a ranked shortlist with analysis for each note worth pursuing.

Use when: evaluating a tape from a note fund, broker, or hedge fund; looking to acquire notes; or building a note buying business.

## Trigger Phrases
- "Screen this note tape"
- "Which notes in this tape are worth buying?"
- "Analyze this note tape"
- "Note tape — grade these"
- "AI tape screener"
- "Best notes to buy in this tape"
- "Rank these notes"
- "Filter this note list"

## Inputs Required
- Note tape (CSV, spreadsheet, or pasted list) with:
  - Loan ID / reference number
  - Property address and state
  - UPB (unpaid principal balance)
  - Original loan amount
  - Interest rate
  - Monthly payment
  - Remaining term
  - Lien position (1st, 2nd)
  - Payment status (current, DPD, FC, BK, REO)
  - BPO / estimated property value
  - Occupancy status (owner-occupied, tenant, vacant)
  - Asset type (SFR, 2-4 unit, MFR, condo)
- Your target yield (e.g., 12%, 15%)
- Your target LTV at basis (e.g., 65% max)
- Your acquisition budget (total and per-note)
- States you will/won't buy in

## What This Skill Produces
1. **Tier 1 — Buy List** — notes meeting all criteria, ranked by yield potential
2. **Tier 2 — Maybe List** — notes with one issue that might be resolved
3. **Tier 3 — Pass List** — notes failing key criteria (with reason)
4. **Per-Note Analysis Card** (Tier 1 only) — full breakdown
5. **Tape Summary Stats** — overall tape quality metrics

## Screening Criteria

### Automatic Pass (Tier 3)
- LTV > 85% on non-performing (insufficient equity cushion)
- 2nd lien in judicial foreclosure state with no equity
- Bankruptcy active and no equity
- REO with title problems
- States you've excluded
- Unpriceable (missing data — flag for follow-up)

### Strong Buy Signals (Tier 1)
- LTV at 65% or below (strong equity cushion)
- 1st lien position
- Non-judicial foreclosure state (faster remedies)
- Sub-performing (paying occasionally) at 50-60% of UPB → re-performing potential
- SFR owner-occupied (borrower most motivated to save home)
- Clean title
- Current or 1-30 days late at deep discount

### Yellow Flags (Tier 2, investigate)
- LTV 65-80% — acceptable if price is right
- 2nd lien — higher risk, needs deep discount
- Vacant property — vandalism risk, carrying costs
- Bankruptcy filed — timeline uncertainty, but potential settlement
- Judicial state — longer foreclosure, factor carrying costs
- Missing BPO — need to verify before pricing

## Step-by-Step Process

### Step 1 — Ingest Tape
Accept raw data in any format. Normalize column names. Flag missing fields.

### Step 2 — Apply Hard Filters
Remove / flag notes that automatically fail your criteria (LTV limits, excluded states, incomplete data).

### Step 3 — Score Remaining Notes

**Scoring Model (100 points max):**

| Factor | Weight | Scoring |
|--------|--------|---------|
| LTV at UPB | 25 pts | <55% = 25, 55-65% = 20, 65-75% = 15, 75-85% = 8, 85%+ = 0 |
| Lien Position | 20 pts | 1st = 20, 2nd = 8 |
| Payment Status | 20 pts | Current = 20, 1-30 DPD = 16, 31-60 DPD = 12, 61-90 DPD = 8, 90+ = 4, FC/BK = 2 |
| State (FC law) | 15 pts | Non-judicial = 15, Judicial = 8 |
| Occupancy | 10 pts | Owner-occ = 10, Tenant = 7, Vacant = 3 |
| Asset Type | 10 pts | SFR = 10, Condo = 7, 2-4 unit = 8, MFR = 6 |

**Score thresholds:**
- 70+ = Tier 1 (Buy — price it)
- 50-69 = Tier 2 (Maybe — investigate)
- Below 50 = Tier 3 (Pass)

### Step 4 — Price Tier 1 Notes

For each Tier 1 note, calculate bid price at your target yield:

```
Bid Price = PV(monthly_rate, remaining_months, monthly_payment) × (1 + balloon_factor)

Where balloon_factor adjusts if note has balloon payment at end.

At 12% yield: monthly_rate = 0.01
At 15% yield: monthly_rate = 0.0125
At 18% yield: monthly_rate = 0.015
```

Also calculate: LTV at your bid price (bid / BPO × 100) — must stay within your target LTV.

### Step 5 — Build Shortlist

```
NOTE TAPE SCREENING RESULTS
━━━━━━━━━━━━━━━━━━━━━━━━━━

TAPE SUMMARY
Notes received: [N]
Total UPB: $[X]
Average LTV: [X]%
Status breakdown: [X]% current, [X]% sub-performing, [X]% NPL

TIER 1 — BUY CANDIDATES ([N] notes)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Loan ID] | [State] | [UPB] | [BPO] | LTV [X]% | [Status] | Score: [X]
Bid at 15%: $[X] | Bid LTV: [X]% | Equity cushion: $[X]
Key strengths: [Why this is a good note]
Watch: [Any caveats]

[Repeat for each Tier 1 note]

TIER 2 — INVESTIGATE ([N] notes)
[Loan IDs + one-line reason]

TIER 3 — PASS ([N] notes)
[Loan IDs + one-line reason each]

RECOMMENDED OFFER STRATEGY
Total Tier 1 UPB: $[X]
Recommended total bid: $[X] ([X]% of UPB)
Priority note to lead with: [Loan ID]
```

## Due Diligence Checklist (before wiring funds on Tier 1)
- [ ] Order independent BPO — don't trust seller's BPO
- [ ] Run title search — confirm no other liens
- [ ] Verify payment history with current servicer
- [ ] Confirm occupancy status (drive-by or property management)
- [ ] Review original note and mortgage documents
- [ ] Verify property insurance is active
- [ ] Check property taxes — current or delinquent?
- [ ] Review state-specific foreclosure timeline and costs
- [ ] Confirm UPB with servicer — demand payoff statement

## Integration Notes
- Pair with #131 Note Yield Calculator for deep pricing on top picks
- Pair with #121 Note Portfolio Tracker to add purchased notes
- Pair with #130 Note Due Diligence Coordinator for full DD
- Pair with #129 Note Workout Strategy Modeler for NPL analysis
