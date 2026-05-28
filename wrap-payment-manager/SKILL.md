# Wrap & Owner Finance Payment Manager — Skill #119

## Description
Manage and track monthly payment flows for wrap mortgages and seller-financed notes. Handles the full payment waterfall — from buyer payment receipt through underlying servicer disbursement — logs payment history, flags delinquencies, and generates payment statements for buyers and investors.

Use when: managing wrap or seller-finance payments month-to-month, tracking who paid what, making sure the underlying mortgage is getting paid on time, or generating statements for buyers and tax purposes.

## Trigger Phrases
- "Log a wrap payment"
- "Track owner finance payments"
- "Did my buyer pay this month?"
- "Generate a payment statement"
- "Update payment ledger"
- "My wrap payment came in — how do I record it?"
- "Owner finance payment history"
- "Monthly payment tracking for my note"
- "Set up payment manager for this deal"
- "Wrap payment waterfall"

## Inputs Required
- Deal identifier (address or note ID)
- Buyer name / borrower
- Underlying loan info: servicer, account number, monthly P&I, due date
- Wrap/seller-finance note info: note amount, rate, monthly payment, due date
- Payment received: amount, date received, payment method
- Period covered (which month this pays for)

## What This Skill Produces

### 1. Payment Ledger Entry
Records each payment with:
- Date received
- Amount received
- Amount applied to underlying servicer
- Spread/carry retained
- Any late fee applied
- Running unpaid principal balance (UPB)
- Cumulative interest paid

### 2. Payment Waterfall Breakdown
For each payment:
```
Buyer Payment Received:    $[amount]    [date]
  → Underlying P&I:        $[amount]    (wire/ACH by [date])
  → Spread Retained:       $[amount]
  → Servicer Fee:          $[amount]    (if using third-party servicer)
  → Net Cash to Investor:  $[amount]
```

### 3. Monthly Payment Statement
Clean PDF-ready format showing:
- Loan number / property address
- Payment received date and amount
- Principal applied / interest applied breakdown
- New UPB (running balance)
- Next payment due date and amount
- Any outstanding late charges

### 4. Delinquency Flag
- 5+ days past due: soft reminder trigger
- 15+ days past due: formal late notice prompt
- 30+ days past due: escalate to Wrap Note Default Workflow (Skill #127)

### 5. Year-End Statement
Annual summary for tax purposes (1098 equivalent for seller-finance):
- Total interest paid by buyer
- Total principal reduction
- Ending UPB as of 12/31
- Total payments received

## Payment Tracking Format

Use this structure per deal (can be maintained in a CSV, Notion DB, or GHL custom field):

```
Deal ID:            [Address or Note ID]
Buyer:              [Name]
Note Amount:        $[amount]
Note Rate:          [X]%
Monthly Payment:    $[amount]
Payment Due:        [1st / 15th]

| Month | Due Date | Received | Amount | On Time? | UPB After | Underlying Paid | Spread |
|-------|----------|----------|--------|----------|-----------|-----------------|--------|
| Jan   | 02/01    | 01/31    | $X     | Yes      | $X        | $X              | $X     |
| Feb   | 03/01    | 03/07    | $X     | Late 6d  | $X        | $X              | $X     |
```

## Underlying Loan Protection Protocol

**Standing rule: Underlying servicer payment is ALWAYS made on time regardless of whether buyer has paid.**

1. Buyer payment received → immediately schedule underlying payment
2. Buyer has NOT paid by the 10th → make underlying payment from reserves ANYWAY
3. Log the reserve disbursement and start default clock
4. Never let the underlying go delinquent — it's your personal liability

**Recommended underlying payment timing:**
- If due date is 1st: wire underlying by the 28th of prior month
- If due date is 15th: wire underlying by the 12th

## Late Fee Calculation

Standard seller-finance late fee structure:
- Grace period: 10-15 days (set in note)
- Late fee: 5% of monthly payment (common; set in note at closing)
- Maximum late fee: varies by state — confirm with RE attorney

```
Monthly Payment:  $1,200
Grace period:     15 days (due 1st, late after 15th)
Late fee:         5% × $1,200 = $60
```

Log late fees as a separate line item. Collect at the time of late payment — do not waive routinely (sets a bad precedent).

## Servicer Integration Note
If using a third-party note servicer (AmeriNote, LOANADMIN, Dovenmuehle, Madison Management):
- Payment flows directly to servicer — they handle the waterfall
- Pull monthly servicer statement for your ledger
- Servicer handles 1098 generation at year end
- Still maintain your own backup log for verification

See **Skill #126** (Note Servicer Comparison) for servicer selection.

## Amortization Schedule Helper

When a buyer makes a payment, split principal vs. interest:

```
Remaining UPB:      $[balance]
Annual Rate:         [X]%
Monthly Rate:        [X]% ÷ 12 = [Y]%
Interest this month: $[balance] × [Y]% = $[interest]
Principal this month: $[payment] − $[interest] = $[principal]
New UPB:            $[balance] − $[principal] = $[new balance]
```

## Integration with Other Skills

- **Skill #120** (Balloon Payment Calendar): Auto-flag when balloon date is approaching
- **Skill #122** (RMLO Coordination): Confirm RMLO reviewed deal if owner-occupied
- **Skill #123** (Seller Finance Note Creator): Pull note terms from original note document
- **Skill #127** (Wrap Note Default Workflow): Escalate if buyer 30+ days delinquent

## Quick Reference: Common Issues

| Issue | Action |
|-------|--------|
| Buyer paid short | Accept partial, note the shortage, send a deficiency notice |
| Buyer paid late but within grace | Log as on-time (no fee) |
| Buyer paid late past grace period | Assess late fee, log both separately |
| Buyer overpaid | Apply excess to principal unless they specify otherwise |
| Wire bounced / check NSF | Log NSF fee (if in note), restart the late clock |
| Can't reach buyer | Send certified letter, escalate to Skill #127 if no response in 7 days |

## State-Specific Notes

- **Texas**: Very favorable for wraps. Use TREC-approved forms. RMLO required for 3+ deals/year by natural persons.
- **California**: Due-on-sale clause risk is higher. Use Land Contract or wrap with clear disclosure.
- **Florida**: No statutory due-on-sale protections. Get title insurance. Servicer recommended.
- **All states**: Confirm usury limits — seller finance rates must not exceed state maximums.

Always coordinate with a local RE attorney for state-specific documentation requirements.
