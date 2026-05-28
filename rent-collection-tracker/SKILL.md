---
name: rent-collection-tracker
description: Track rent invoices, payments, partials, late fees, payment plans, and portfolio-level collection KPIs. Use when reconciling monthly rent, monitoring delinquencies, or preparing owner updates.
---

## Goal
Provide a single source of truth for who has paid, who is late, and what actions are pending. The tracker ingests scheduled charges, syncs bank or processor deposits, applies late-fee logic, and produces dashboards plus notice-ready exports.

## Data Sources
- Charge schedule: property/unit, tenant, monthly rent, due date, concessions, autopay flag (CSV or Notion DB `Rent Schedule`)
- Payment feed: bank ledger export, payment processor CSV (Stripe, PayNearMe, AppFolio), or webhook JSON
- Adjustments: credits, NSF reversals, payment plan agreements
- Templates: `references/rent-tracker/notices/` (late notice, 3-day notice, payment plan memo)

## Required Fields
```
charges: charge_id, property_id, unit, tenant_id, due_date, amount_due, category (rent, pet, utility)
payments: payment_id, tenant_id, received_date, amount, method, reference, memo
payment_plan: tenant_id, plan_start, plan_end, installments[], status
settings: grace_period_days, late_fee_type (flat/%), late_fee_amount, daily_interest, threshold_for_notice
```

## Workflow
1. **Import Charges**
   - Load current month charges. Auto-generate future months (add 1 to due_date) for annual leases.
   - Mark concessions or prepaid amounts so they reduce amount due.

2. **Sync Payments**
   - Normalize deposit data (positive payments only).
   - Match payments to charges by tenant_id + nearest open charge. Support split payments and overpayments.
   - Flag unmatched payments for manual review.

3. **Apply Late Logic**
   - After grace period, assess late fee (flat or %). Create new charge line item `Late Fee`.
   - Optionally apply daily interest (rare). Document per state law.

4. **Status Engine**
   - Status definitions: Paid (balance ≤ $1), Partial (0 < balance < amount due), Late (past due date + grace and balance >0), Default (balance > 1 month), NSF (payment reversed).
   - Store status history with timestamp for audit trail.

5. **Payment Plans**
   - Attach plan record to tenant. Break plan into installments (plan_id, due_date, amount).
   - Merge with standard charges so total due each period is clear.
   - Auto-escalate to collections if installment missed.

6. **Outputs & Alerts**
   - Portfolio dashboard: collection % (received / billed), delinquency aging buckets (0-5, 6-15, 16-30, 31+).
   - Unit-level sheet for property managers.
   - Auto-generate notices: rent reminder (3 days before due), past due (grace+1), statutory notice (per state).
   - Owner packet summary: highlight delinquent units, actions taken, expected catch-up timeline.

7. **Integrations**
   - Push status changes to GoHighLevel or CRM for automated SMS/email.
   - Sync with accounting (QuickBooks/AppFolio) by exporting journal entries.

## File Layout
- `data/rent-tracker/charges-YYYY-MM.csv`
- `data/rent-tracker/payments-YYYY-MM.csv`
- `reports/rent-tracker/delinquency-dashboard-YYYY-MM-DD.xlsx`
- `notices/{tenant-last}-{notice-type}-{date}.docx`

## KPIs
- Collected percentage by 5th, 10th, 15th, EOM
- Total delinquency $ and count of units
- % on payment plans
- NSFs logged vs resolved

## Quality Checklist
- Every payment matched to a charge
- Late fees assessed per lease + law
- Notices logged with delivery method and timestamp
- Payment plan agreements signed and stored
- Reports shared with Jake + owners weekly
