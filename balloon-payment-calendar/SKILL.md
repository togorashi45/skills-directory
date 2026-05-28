# Balloon Payment Calendar — Skill #120

## Description
Track and manage upcoming balloon payments across a portfolio of seller-financed notes and wrap mortgages. Surfaces due dates, calculates estimated balloon amounts, generates advance warning alerts, and helps plan refinance or payoff strategy before the balloon comes due.

Use when: managing a portfolio of notes with balloon terms, approaching a balloon date, helping a buyer understand their balloon obligation, or planning a refinance before balloon maturity.

## Trigger Phrases
- "When does my balloon come due?"
- "Track balloon payment dates"
- "Set up balloon calendar"
- "Balloon is coming up in [X] months"
- "Balloon reminder for this note"
- "Calculate my balloon amount"
- "Help me plan for the balloon"
- "Buyer's balloon is due soon"
- "Balloon payment strategy"
- "Add note to balloon tracker"

## Inputs Required

For each note:
- Loan ID or property address
- Note origination date
- Note amount (original principal)
- Interest rate
- Monthly payment amount
- Balloon term (how many years until balloon due)
- Balloon date (calculated or exact)
- Buyer name and contact
- Current UPB (or calculate from amortization)
- Intended balloon resolution: buyer refinance, investor refinance, extend, sell note

## What This Skill Produces

### 1. Balloon Calendar Entry

For each note with a balloon:

```
Note ID:          [ID/Address]
Buyer:            [Name]
Original Amount:  $[amount]
Origination Date: [MM/DD/YYYY]
Balloon Date:     [MM/DD/YYYY]
Days Remaining:   [X] days
Months Remaining: [X] months
Est. Balloon UPB: $[calculated amount]
Resolution Plan:  [Buyer refi / Extend / Sell note / Other]
```

### 2. Balloon UPB Estimate

```
Monthly Rate:              [rate ÷ 12]
Payments made to date:     [count]
Remaining UPB formula:     PV × (1+r)^n - PMT × [(1+r)^n - 1] / r

Where:
  PV = original note amount
  r  = monthly interest rate
  n  = number of payments made
  PMT = monthly payment
```

For most practical use, run the full amortization schedule and look at the balance on the balloon month.

### 3. Advance Alert Timeline

Tiered alert system built into the calendar:

| Time to Balloon | Alert |
|----------------|-------|
| 12 months out   | Yellow — initiate planning conversation with buyer |
| 6 months out    | Orange — buyer should start lender conversations |
| 3 months out    | Red — buyer must have a plan in place by now |
| 60 days out     | Critical — confirm refinance in process or extension agreement needed |
| 30 days out     | Final countdown — contact buyer weekly |
| Balloon date    | Due — collect full payoff or execute extension |

### 4. Buyer Communication Templates

**12 Months Out:**
> "Hey [Buyer], just a heads-up — your balloon payment on [Address] is due [Date], about 12 months out. That balloon amount will be approximately $[X]. Now is a great time to start talking to lenders about refinancing options. Let me know if you have any questions or want to explore extending the terms."

**6 Months Out:**
> "[Buyer], your balloon on [Address] is 6 months away (due [Date], estimated balance $[X]). Please start the refi process now — lenders typically need 60-90 days minimum. If a traditional refi isn't possible, let's talk about options. I'm here to help make this work."

**3 Months Out:**
> "IMPORTANT: Your balloon payment of approximately $[X] is due [Date] — 90 days from now. Please confirm whether your refinance is in process or let's schedule a call immediately to discuss alternatives. We need a plan in place NOW."

**Extension Agreement Trigger:**
If buyer cannot refinance by balloon date, use this to document a note extension:
- New balloon date (typically +12-24 months)
- Any rate adjustment (optional — can keep same rate)
- Catch-up on any arrears
- Extension fee (if applicable — typically 1-2% of UPB)
- Document with a Note Modification Agreement (get attorney to draft)

### 5. Portfolio Balloon Summary

For reporting across all held notes:

```
BALLOON PAYMENT CALENDAR — Portfolio Summary

CRITICAL (< 90 days):
  [Property 1]: Due [Date], Est. $[X], Buyer: [Name], Status: [Refi in progress]
  [Property 2]: Due [Date], Est. $[X], Buyer: [Name], Status: [Extension needed]

ACTION REQUIRED (90-180 days):
  [Property 3]: Due [Date], Est. $[X], Buyer: [Name], Status: [Not started]

MONITOR (180-365 days):
  [Property 4]: Due [Date], Est. $[X], Buyer: [Name], Status: [Planning]

LONG TERM (365+ days):
  [Property 5]: Due [Date], Est. $[X], Buyer: [Name], Status: [On track]
```

## Balloon Resolution Playbook

When a balloon comes due, there are 5 possible outcomes:

### Option 1: Buyer Refinances (Best Case)
- Buyer gets a conventional or non-QM loan
- Pays off your note in full
- You receive wire for full UPB
- Deal is done — document payoff receipt and release the lien

**Planning steps:**
1. Get current payoff quote (include any accrued interest and payoff fees)
2. Provide payoff instructions to buyer's new lender title company
3. Wire lands → release Deed of Trust / Mortgage within 5-7 business days
4. Issue 1099-INT if $600+ interest paid in the year of payoff

### Option 2: Note Extension Agreement
- Buyer can't refi yet (credit, market, rate environment)
- You agree to extend balloon by 12-24 months
- Optionally adjust rate to current market
- Protects deal — keeps buyer paying vs. default

**Requirements:**
- Written Note Modification Agreement (attorney drafted)
- Any extension fee (optional)
- New balloon date clearly documented
- Recorded if needed by state

### Option 3: Sell the Note
- Balloon creates urgency — good time to sell at par or near-par
- Note buyer pays you lump sum; takes over the position
- Use Skill #129 (Note Sale Readiness) to prep
- List on Paperstac, NotesDirect, or reach out to note buyers directly

### Option 4: Refinance on Your Side
- Wrap scenario: you (as the wrap holder) can pay off the underlying and convert to a clean seller-financed position
- Or: use a line of credit / hard money to pay off underlying and hold a clean first lien note

### Option 5: Default / Foreclosure
- Buyer doesn't pay balloon and won't cooperate
- Trigger Skill #127 (Wrap Note Default Workflow) immediately
- Do NOT let this drag — balloon default = same rights as payment default in most states

## Balloon Date Calculation

If you don't have the exact balloon date:

```
Origination date: [MM/DD/YYYY]
Balloon term:     [X] years

Balloon date = Origination date + [X × 12] months

Example:
  Originated: January 15, 2022
  Balloon: 5 years
  Balloon date: January 15, 2027
```

**Tip:** Calendar the balloon date the day you close the deal. Set a reminder in GHL as a task with due date. Don't rely on memory.

## Setting Up Automated Reminders

### In GHL (GoHighLevel):
1. Create a custom field on the contact: `balloon_date`
2. Set up a workflow trigger: "X days before balloon_date"
3. Set alerts at: 365 days, 180 days, 90 days, 60 days, 30 days
4. Auto-generate tasks for each milestone
5. Assign tasks to follow-up pipeline stage

### In Notion:
- Create a database: "Note Portfolio"
- Columns: Note ID, Buyer, Address, Balloon Date, Est. UPB, Resolution Plan, Status
- Enable date reminders on Balloon Date column
- Filter view: "Balloons in next 12 months" sorted ascending

### Manual Backup:
Add balloon dates to Google Calendar as annual events with 12-month lead reminders. This is your safety net if CRM automation fails.

## Integration with Other Skills

- **Skill #119** (Wrap Payment Manager): Pull current UPB to calculate balloon amount
- **Skill #121** (Note Portfolio Tracker): Update portfolio status as balloon approaches
- **Skill #123** (Seller Finance Note Creator): Confirm balloon terms match original note
- **Skill #127** (Wrap Note Default Workflow): Escalate if buyer fails to pay balloon
- **Skill #129** (Note Sale Readiness): Prepare note for sale before balloon if needed

## Quick Math: Common Balloon Scenarios

### 30-Year Amortization / 5-Year Balloon (Most Common)
- Buyer makes full P&I payments as if on a 30-year loan
- At month 60, owes the remaining balance (big)
- **Typical balloon amount:** ~94-96% of original note (very little principal paid in 5 years)

### Interest-Only / Balloon at Maturity
- Buyer pays interest only every month
- At balloon: owes 100% of original note amount
- Common for short-term holds and land contracts

### Fully Amortizing / No Balloon
- No balloon risk — buyer pays off at end of term
- Lower risk for buyer, lower yield for investor (no balloon premium)
- Common for 10-15 year seller finance notes

## State-Specific Balloon Considerations

- **Texas**: Note must state balloon clearly. Residential homestead property has protections — balloon on primary residence may require RMLO review.
- **California**: Balloon terms must be disclosed conspicuously. Anti-deficiency protections may apply.
- **Florida**: No statutory limit on balloon terms. Recommend 5-7 year balloons as market standard.
- **Federal (Dodd-Frank)**: Qualified Mortgages (QM) generally prohibit balloon terms for owner-occupied loans — most seller finance deals must go through RMLO (Skill #122) if balloon is less than 5 years or property is owner-occupied.

Always confirm balloon enforceability with your RE attorney in the state of origination.
