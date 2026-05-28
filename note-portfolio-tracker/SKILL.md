# Note Portfolio Tracker — Skill #121

## Description
Track and manage an active portfolio of real estate notes (performing, sub-performing, and non-performing). Gives investors a live snapshot of UPB, LTV, yield, payment status, and equity position across all held notes. Flags risk and surfaces action items.

Use when: managing multiple notes, doing a monthly portfolio review, reporting to partners/lenders, or deciding which notes to sell or work out.

## Trigger Phrases
- "Show me my note portfolio"
- "Update my note tracker"
- "Portfolio review — notes"
- "How are my notes performing?"
- "Which notes are at risk?"
- "Note portfolio snapshot"
- "NPL vs performing ratio"
- "What's my total UPB?"

## Inputs Required
For each note:
- Borrower name / loan ID
- Property address and state
- Original loan amount
- UPB (unpaid principal balance)
- Interest rate and monthly payment
- Lien position (1st, 2nd)
- Remaining term (months)
- Estimated property value (BPO/AVM)
- Payment status: Current / 30 / 60 / 90+ / FC / BK / REO
- Purchase price paid (your basis)
- Purchase date
- Notes / flags

## What This Skill Produces
1. **Portfolio Summary Card**
   - Total notes held
   - Total UPB
   - Total equity (BPO − UPB across portfolio)
   - Weighted average yield
   - Performing vs. non-performing count + %
   - Total monthly cash flow (performing notes)

2. **Individual Note Cards** — one per note with:
   - LTV, yield at basis, current yield
   - Payment status and days past due
   - Equity cushion ($)
   - Risk grade (A–D)
   - Recommended action

3. **Risk Flags** — notes requiring attention:
   - LTV > 85%
   - 60+ days past due
   - Foreclosure/bankruptcy status
   - Balloon payments due within 90 days

4. **Action Queue** — prioritized list of next steps per flagged note

## Step-by-Step Process

### Step 1 — Collect Portfolio Data
Ask for current note list or have user paste a table/spreadsheet. Required fields: Loan ID, property state, UPB, BPO, rate, payment, remaining term, payment status, your basis.

### Step 2 — Calculate Per-Note Metrics

**LTV:**
```
LTV = UPB / BPO × 100
```

**Yield at Basis (YTM):**
```
YTM = RATE(remaining_months, -monthly_payment, purchase_price) × 12
```

**Equity Cushion:**
```
Equity = BPO - UPB
Equity % = (BPO - UPB) / BPO × 100
```

**Risk Grade:**
| Grade | LTV | Status | Lien |
|-------|-----|--------|------|
| A | <65% | Current | 1st |
| B | 65-75% | 1-30 DPD | 1st |
| C | 75-85% | 31-60 DPD | 1st or 2nd |
| D | 85%+ | 60+ DPD | Any |

### Step 3 — Build Portfolio Summary
Aggregate all note data. Flag outliers. Calculate weighted average yield and total monthly income.

### Step 4 — Generate Action Queue
For each D-grade note: recommend workout, mod, or foreclosure.
For notes approaching balloon: flag for re-finance or extension negotiation.
For 2nd liens with LTV > 80%: flag for possible settlement offer.

### Step 5 — Output
Deliver summary card + per-note table + action queue. Format for easy copy-paste into spreadsheet or Notion.

## Output Format

```
NOTE PORTFOLIO SNAPSHOT — [DATE]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PORTFOLIO SUMMARY
Total Notes: [N]
Total UPB: $[X]
Total BPO: $[X]
Portfolio LTV: [X]%
Performing: [N] ([X]%) | Non-Performing: [N] ([X]%)
Monthly Cash Flow (performing): $[X]/mo
Weighted Avg Yield: [X]%

RISK FLAGS — [N] notes need attention
[List flagged notes with action]

NOTE-BY-NOTE TABLE
[Loan ID] | [State] | [UPB] | [BPO] | [LTV] | [Status] | [Yield] | [Grade] | [Action]
```

## Integration Notes
- Can pull from a CSV, spreadsheet paste, or manual input
- Pair with #131 Note Yield Calculator for deep yield modeling
- Pair with #129 Note Workout Strategy for non-performers
- Pair with #127 Wrap Note Default Workflow for wrap-specific defaults

## Key RE Reset Context
Jake holds notes across seller finance, wrap, and purchased note deals. Portfolio spans Texas and surrounding states. Lien position and state foreclosure laws heavily influence risk grade. Always flag state-specific judicial vs. non-judicial foreclosure distinctions.
