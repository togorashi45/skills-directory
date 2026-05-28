# Creative Finance Portfolio Health Dashboard — Skill #136

## Description
Unified portfolio view for all creative finance deals: Sub-To, wraparound mortgages, owner finance / seller finance notes, lease-options, and non-performing notes. Surfaces risk, cash flow, and upcoming events across the entire portfolio in a single snapshot. Designed to be run on-demand or included in the daily/weekly briefing.

Use when: wanting a full picture of all creative finance positions, preparing for a lender conversation, or doing monthly portfolio review.

## Trigger Phrases
- "Creative finance portfolio snapshot"
- "Show me all my creative deals"
- "Portfolio health check — creative finance"
- "What's my Sub-To exposure?"
- "Any balloon payments coming up?"
- "Creative finance monthly review"
- "How many active wraps do I have?"
- "What's my total creative finance cash flow?"

## Inputs Required
```
For each deal (pulled from context or provided):
- Deal type: Sub-To | Wrap | Owner Finance | Lease-Option | Note
- Address
- Underlying loan balance (if Sub-To or Wrap)
- Monthly PITIA in
- Monthly payment received / rent received
- Key dates: balloon due, option expiration, maturity date
- Equity position (current value - all balances)
- Tenant-buyer / payer status: Current | Late | Workout
```

## What This Skill Produces

### 1. Portfolio Summary Table
```
CREATIVE FINANCE PORTFOLIO — [Date]
─────────────────────────────────────────────────────────────────
Address          Type      Monthly  Net CF  Equity   Next Event
─────────────────────────────────────────────────────────────────
123 Main St      Sub-To    $1,450   $450    $48K     None (stable)
456 Oak Ave      Wrap      $1,850   $375    $62K     Option exp: Mar 26
789 Pine Ln      OF Note   $1,200   $1,200  $95K     Balloon: Oct 27
321 Elm St       Sub-To    $1,700   $290    $31K     ⚠️ Underlying due Aug 25
910 Birch Rd     Lease-Opt $2,100   $500    $77K     Option exp: Jun 26
─────────────────────────────────────────────────────────────────
TOTALS                     $8,300   $2,815  $313K
```

### 2. Risk Map
Flags deals requiring attention:

**🔴 Critical (Action Required)**
- 321 Elm St Sub-To: Underlying due date in 5 months. Needs refinance plan or sale.

**🟡 Watch (6 months or less)**
- 456 Oak Ave: Option expires March 2026. Tenant-buyer financing pipeline at Month 3. (See Skill #135)

**🟢 Stable**
- 123 Main St: Sub-To current, no events. +$450/mo.
- 789 Pine Ln: Note performing. Balloon not until 2027.
- 910 Birch Rd: Lease-option on track. 9 months to expiration.

### 3. Cash Flow Breakdown
```
MONTHLY CASH FLOW SUMMARY
─────────────────────────
Total Rents / Payments In:    $8,300
Total Underlying Payments:    $4,850
Total Owner Finance Payments: $1,235  [if any underlying on OF notes]
─────────────────────────────────────
Net Monthly Spread:           $2,815

Annualized Spread:            $33,780
Avg Spread per Deal:          $563/mo
```

### 4. Equity Position
```
EQUITY SNAPSHOT
────────────────────────────────────────
123 Main St:  $245K value − $197K owed = $48K equity
456 Oak Ave:  $310K value − $248K owed = $62K equity
789 Pine Ln:  $175K value − $80K owed  = $95K equity
321 Elm St:   $220K value − $189K owed = $31K equity ⚠️ thin
910 Birch Rd: $290K value − $213K owed = $77K equity
────────────────────────────────────────
Total Equity: $313,000 across 5 deals
```

### 5. Upcoming Events Calendar (Next 12 Months)
```
Aug 2025:  321 Elm St Sub-To — Underlying balloon due ⚠️
Mar 2026:  456 Oak Ave Wrap — Option expiration ⚠️
Jun 2026:  910 Birch Rd Lease-Opt — Option expiration
Oct 2027:  789 Pine Ln OF Note — Balloon due
```

### 6. Portfolio Health Score
```
Portfolio Health: 74/100 — GOOD with flags

Scoring:
+ Positive cash flow on all deals (+25)
+ No delinquent payers (+15)
+ Adequate equity cushion on most (+20)
- One deal with tight equity (-10)
- One deal with imminent balloon (-16)

Recommendation: Address 321 Elm St refinance within 90 days.
```

## Example Workflow
```
User: "Give me a creative finance portfolio snapshot"

Marcus: [Reviews deal data from memory or asks to confirm deals]

Running portfolio health check across 5 creative finance deals...

[Outputs Summary Table + Risk Map + Cash Flow Breakdown]

One item needs your attention this week:
321 Elm St Sub-To has an underlying balloon due in 5 months. 
Do you want me to model the refinance vs. sale options for that one?
```

## Integration Points
- **Skill #134** (Lease-Option Manager): Feeds lease-option status
- **Skill #137** (Creative Finance AI Narrative Report): This dashboard is the data source for the monthly narrative
- **Skill #138** (Creative Finance Seller Conversation Scripts): Use when talking to sellers about any deal in the portfolio
- **Skill #96** (Sub-To Analyzer): Run for Sub-To deal deep dives
- **Skill #211** (Seller Finance Tape Aggregator): For bulk note portfolio analysis
- **int-daily-briefing**: Can include portfolio alert summary in morning brief

## Data Storage
- Store each deal as a record in Supabase `creative_finance_deals` table or as a Notion database
- Update after every payment, event, or status change
- Pull from storage when dashboard is requested; prompt for missing data
