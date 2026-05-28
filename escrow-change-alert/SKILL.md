# Skill: Escrow Change Alert System (#116)

## Description
Monitor and alert on escrow account changes for subject-to and seller-finance properties. Catches unexpected balance changes, payment shortfalls, insurance/tax disbursements, and servicer errors before they become defaults. Use when managing a subject-to portfolio and you need early warning on escrow fluctuations that could trigger lender scrutiny or payment increases.

**Triggers on:** escrow change, escrow alert, escrow shortage, sub-to escrow, escrow analysis, mortgage payment increase, impound account change, servicer notice

## Inputs
- **Property address(es):** One or multiple sub-to/seller-finance properties
- **Servicer:** Mortgage servicer name (e.g., Mr. Cooper, SPS, BSI)
- **Current escrow balance:** From most recent statement
- **Monthly escrow payment:** Current impound amount
- **Last escrow analysis date:** When servicer last recalculated
- **Annual taxes:** Property tax amount (from county records or prior statement)
- **Annual insurance:** Hazard insurance premium
- **Prior year escrow balance:** For trend comparison
- **Alert threshold:** Dollar amount or percentage change to trigger alert (default: any increase >$50/mo)

## Outputs
- Escrow health score (Green / Yellow / Red)
- Projected escrow shortage or surplus for next 12 months
- Alert summary: what changed, why it likely changed, what to do
- Recommended action (pay shortage upfront, adjust reserves, contact servicer)
- Escrow analysis worksheet (monthly balance tracking table)
- Servicer contact script if dispute needed

## Steps

### Step 1 — Collect Escrow Data
```
Gather from borrower's monthly mortgage statement or escrow analysis letter:
- Current escrow balance
- Monthly escrow payment breakdown (tax + insurance + PMI if any)
- Servicer's projected low balance
- Annual disbursements scheduled
```

### Step 2 — Run Escrow Health Check
Prompt to use:
```
You are analyzing a subject-to property escrow account. 

Property: [address]
Servicer: [servicer]
Current escrow balance: $[amount]
Monthly escrow contribution: $[amount]
Annual property tax: $[amount]
Annual insurance premium: $[amount]
Prior escrow balance (same period last year): $[amount]

Calculate:
1. Required monthly escrow contribution (taxes + insurance / 12, plus 2-month cushion per RESPA)
2. Whether current contribution covers projected disbursements
3. Projected balance at next escrow analysis
4. Shortage or surplus amount
5. Recommended action

Flag as RED if: shortage >$500 or monthly payment will increase >$100
Flag as YELLOW if: balance trending down 3+ months, or increase $50-$100
Flag as GREEN if: balance stable or building cushion
```

### Step 3 — Identify Change Triggers
Common reasons for escrow changes to check:
- Property tax reassessment (check county assessor records)
- Insurance premium renewal (request new declarations page)
- PMI change (dropped or added)
- Servicer error (incorrect disbursement, duplicate payment)
- Prior year shortage being collected over 12 months

### Step 4 — Generate Alert Summary
For each flagged property, produce:
```
ESCROW ALERT — [Property Address]
Status: [RED/YELLOW/GREEN]
Change detected: [what changed]
Amount: [current vs. prior]
Root cause: [likely reason]
Impact: Monthly payment [increases/decreases] by $[amount] starting [date]
Action required: [specific next step]
Deadline: [if urgent]
```

### Step 5 — Log and Track
- Update property record in CRM (GHL or ClickUp) with escrow status
- Schedule next review (30 days for RED, 90 days for YELLOW, 6 months for GREEN)
- File servicer correspondence in property folder (Google Drive)

## Example Prompts

**Quick check:**
> "Run an escrow health check on 123 Main St. Current balance $1,200, monthly contribution $320, annual taxes $2,800, annual insurance $1,400. Last analysis was 8 months ago."

**Shortage alert:**
> "My servicer sent an escrow analysis showing a $680 shortage. Payment goes from $1,240 to $1,297 next month. Is this normal? What are my options?"

**Portfolio sweep:**
> "I have 6 sub-to properties. Here's the escrow data for each: [paste data]. Flag any that need attention this month."

**Dispute script:**
> "Write a servicer call script to dispute an escrow shortage. We believe the tax disbursement was processed twice."

## Scripts

### escrow-tracker.md
Monthly tracking template:
```
Property: [address]
Month | Balance | Contribution | Disbursements | Notes
------|---------|--------------|---------------|------
Jan   |         |              |               |
Feb   |         |              |               |
...
```

### shortage-calculation.md
RESPA shortage repayment formula:
- Shortage amount / 12 = monthly surcharge (servicer spreads over 12 months)
- Alternative: pay shortage lump sum upfront to avoid payment increase
- Rule of thumb: pay lump sum if shortage > $300 (saves $25+/mo ongoing)

## Notes
- RESPA requires servicers to maintain a minimum cushion = 2 months of escrow payments
- Servicers must send annual escrow analysis statements
- If servicer made an error, submit written dispute via certified mail — servicer has 60 days to respond under RESPA
- For sub-to deals: track under the original borrower's name in servicer records; Jake's entity is not on the loan
- Insurance changes are the most common surprise — always request renewal declarations 60 days before expiration

## Related Skills
- `poa-expiration-tracker` — tracks power of attorney for sub-to sellers
- `seller-portal` — seller-facing portal for sub-to updates
- `tc-creative-finance` — transaction coordinator for creative finance closings
