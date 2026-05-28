# rent-payment-tracker

**Skill #155 — Rent Payment Tracker**

Daily rent payment monitoring. Checks bank/payment app confirmations, updates the rent tracker, and flags who hasn't paid — before you have to wonder. Replaces manual ledger chasing.

## Trigger Phrases
- "Who hasn't paid rent yet?"
- "Update rent tracker for April"
- "Check rent payments"
- "Rent collection status"
- "Who's late this month?"
- "Mark [tenant name] as paid"
- "Run daily rent check"
- "Flag unpaid rents"
- "Rent roll update"

## Inputs
- Rent roll (CSV, Google Sheet, AppFolio export, or pasted list)
  - Required fields: Tenant name, unit/property, monthly rent amount, due date, payment method
- Payment confirmations (any of the below):
  - Bank statement / transaction export (CSV)
  - Venmo/Zelle transaction history (pasted or exported)
  - AppFolio payment records (if connected)
  - Manual confirmation ("Mark John Smith as paid — $1,200")
- Month/year to track (defaults to current month)

## Payment Method Detection
Recognize payments from:
- **ACH/Bank transfer**: Match by amount + approximate date (±3 days)
- **Zelle**: Match by name + amount
- **Venmo**: Match by username or display name + amount
- **Check**: Manual confirmation required
- **Cash**: Manual confirmation required
- **AppFolio**: Auto-pull if connected

## How It Works

### Step 1 — Load Rent Roll
Pull current month's rent expectations:
| Unit | Tenant | Amount Due | Due Date | Payment Method |
|------|--------|-----------|----------|----------------|
| 123 Main #1 | Jane Doe | $1,200 | 1st | Zelle |
| 456 Oak #2 | John Smith | $950 | 3rd | ACH |

### Step 2 — Match Payments
For each expected payment, search transaction records:
- ✅ Match found → Mark PAID, log date and method
- ❌ No match → Flag as UNPAID
- ⚠️ Partial match → Flag as PARTIAL (amount mismatch)
- 🕐 Not yet due → Mark PENDING

### Step 3 — Generate Status Report
**Paid:** 8 of 12 units ($9,600 of $13,200)
**Unpaid — Past Due:** 2 units ($2,100)
**Unpaid — Not Yet Due:** 2 units ($1,500)
**Partial:** 0

### Step 4 — Flag Late Tenants
For each unpaid unit past due date:
- Days late
- Last payment history (on-time, chronic late)
- Suggested action (reminder call, late fee, notice)

## Output Format

**Summary:**
> "Rent check — April 1. 8 of 12 units paid ($9,600). 2 past due: Jane Doe (5 days, $1,200) and Mike Ross (2 days, $950). 2 not yet due. Late fee threshold reached for Jane — recommend notice."

**Full Tracker Table:**
| Unit | Tenant | Amount | Status | Days Late | Notes |
|------|--------|--------|--------|-----------|-------|
| 123 Main #1 | Jane Doe | $1,200 | ❌ Late | 5 | Chronic |
| 456 Oak #2 | John Smith | $950 | ✅ Paid | — | 4/1 ACH |

**Action Items:**
- Send late fee notice to Jane Doe (5 days → fee triggers at 5)
- Call Mike Ross — $950 outstanding
- Log both in GHL contact activity

## Automation Potential (When Fully Wired)
- Daily 9 AM cron: pull bank transactions → update tracker → alert if late
- AppFolio auto-sync: payments reflected in real time
- GHL integration: log payment activity to contact record
- Late fee auto-notice at day 5 (with Jake approval)

## Notes
- Skill #155 in the AI Skills Directory
- Works in manual mode — paste transaction list + rent roll, Marcus does the matching
- Existing skill `rent-collection-tracker` covers basic tracking; this is the AI-enhanced version with auto-matching and daily automation
- Related: #156 Tax Prep Package, #154 Multi-Entity Cash Flow Forecaster
