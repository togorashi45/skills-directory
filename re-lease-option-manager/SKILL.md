# Lease-Option Manager — Skill #134

## Description
Tracks and manages lease-option deals throughout their full lifecycle. Monitors option terms, rent credits earned, expiration dates, and exercise/exit workflow. Sends proactive alerts at 12, 6, 3, and 1 month before option expiration. Handles both sandwich lease-options and direct lease-options.

Use when: managing an active lease-option deal, checking how much credit a tenant-buyer has accumulated, tracking option expiration, or coordinating the exercise/exit process.

## Trigger Phrases
- "Track my lease-option on [address]"
- "How much credit has [tenant-buyer] built up?"
- "When does the option expire on [address]?"
- "Check my lease-option portfolio"
- "Option expiration alerts"
- "Set up lease-option tracking for [address]"
- "Manage my rent-to-own deals"
- "How many months until the option expires?"

## Inputs Required
```
Property:
- Address
- Purchase price (option strike price)
- Option fee paid / received
- Option term start date
- Option term end date (or length in months)

Rent Credit Terms:
- Monthly rent amount
- Monthly credit amount ($ or % of rent)
- Credit cap (if any)
- Credits accumulated to date

Parties:
- Seller (if sandwich lease-in)
- Tenant-buyer name + contact
- Deal type: Direct | Sandwich | Assigned

Deal Stage:
- Active | Expiring Soon | Under Exercise | Completed | Defaulted
```

## What This Skill Produces

### 1. Deal Status Summary
```
Property: 123 Main St, Dallas TX
Deal Type: Sandwich Lease-Option
Option Expiration: Sept 15, 2025 — 8 months away ⚠️
Option Strike Price: $285,000

Tenant-Buyer: John & Sarah Torres
- Monthly Rent: $1,850
- Monthly Credit: $250 (13.5% of rent)
- Credits Earned: $6,750 (27 months × $250)
- Credits Remaining Cap: $3,250 to max ($10,000)

Your Spread:
- Rent In: $1,850 / mo
- Rent Out: $1,400 / mo  
- Monthly Spread: $450 / mo
- Option Fee Earned: $5,000
```

### 2. Alert Timeline
Generates the 4 proactive touchpoints before expiration:
- **12 months out**: Status check + financing nudge to tenant-buyer
- **6 months out**: Pre-qualification reminder + lender referral trigger (feeds into Skill #135)
- **3 months out**: Formal notice + exercise checklist + escalation if no response
- **1 month out**: Final notice + default plan if they won't exercise

### 3. Exercise Workflow Checklist
When tenant-buyer exercises the option:
- [ ] Confirm total credits accumulated
- [ ] Contact title company
- [ ] Order title search
- [ ] Coordinate closing date
- [ ] Apply credit toward purchase
- [ ] Settle underlying mortgage (sandwich deals)
- [ ] Issue closing statement

### 4. Portfolio View
For multiple deals — lists all active lease-options with:
- Address, expiration date, months remaining
- Credits accumulated vs. cap
- Monthly spread per deal
- Alert status (On Track / Needs Attention / Expiring Soon / At Risk)

### 5. Default/Non-Exercise Plan
If tenant-buyer won't or can't exercise:
- Notice requirements by state
- Credit forfeiture language
- Re-listing strategy: relisting to new tenant-buyer vs. sell vs. hold
- Estimated re-marketing timeline

## Example Workflow
```
User: "Check the status of my lease-option on 456 Oak Ave"

Marcus: [Pulls deal data from context or asks for it]

Deal Status: 456 Oak Ave
Tenant-Buyer: Marcus & Linda Webb
Option Expiration: March 2026 — 14 months out
Option Strike: $230,000
Credits Earned: $4,500 (18 months × $250)
Monthly Spread: $375

Status: ON TRACK — No immediate action needed.
Next touchpoint: Alert at 12 months (January 2025) — trigger Skill #135 
(Tenant-Buyer Financing Pipeline) to start credit improvement process.
```

## Integration Points
- **Skill #135** (Tenant-Buyer Financing Pipeline): Triggered at 6-month mark to start buyer financing prep
- **Skill #77** (Lease-Option Analyzer): Used to structure new deals before they enter tracking
- **Skill #73** (Lease-Option Structurer): Used at deal creation stage
- **Skill #136** (Creative Finance Portfolio Dashboard): Feeds deal data to unified view
- **Skill #137** (Creative Finance AI Narrative Report): Included in monthly narrative

## Notes
- Rent credits are contractual — document every month's credit in writing
- Option fee is typically non-refundable unless otherwise stated in contract
- If TREC or state contract forms used, cross-reference with local RE attorney requirements
- Sandwich deals require careful coordination on the underlying loan servicer at close
- Store active deal data in Supabase or Notion for persistence across sessions
