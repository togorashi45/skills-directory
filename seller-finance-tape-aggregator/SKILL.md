---
name: seller-finance-tape-aggregator
description: Build a clean, buyer-ready tape for seller-finance or wrap notes. Use when someone needs to package performing notes for sale, capital raises, or lender due diligence ("build a note tape", "prepare my seller finance portfolio", "bundle these wraps for buyers").
---

# seller-finance-tape-aggregator

Aggregate loose note data into a standardized tape plus summary metrics for investors.

## Required Inputs
1. **Raw note exports** – CRM, servicing software, or spreadsheets listing note terms, borrowers, collateral.
2. **Payment performance** – at least 12 months of payment history or a status code (PIF, 30, 60, NOD).
3. **Collateral metrics** – original property value, current BPO/AVM, taxes, insurance, lien position.
4. **Servicing costs & reserves** – escrow balance, advances, forced-place insurance (if any).

## Standard Tape Columns
| Column | Description |
| --- | --- |
| `tape_id` | Unique id (e.g., `SF-2026-03-001`). |
| `note_status` | Performing, Re-performing, NPL. |
| `borrower_name` / `entity` | Use initials for privacy if needed. |
| `property_address`, `city`, `state`, `zip` |
| `property_type` | SFR, Duplex, MH, Land. |
| `lien_position` | 1st, 2nd, wrap, AITD. |
| `origination_date`, `seasoning_months` |
| `original_balance`, `current_balance`, `paid_to_date` |
| `interest_rate`, `amort_term`, `remaining_term` |
| `PI_payment`, `escrow_payment`, `total_payment` |
| `LTV_at_origination`, `current_LTV` |
| `DSC` (if rental collateral) |
| `arrears_amount`, `late_fees`, `last_payment_date` |
| `prepay_penalty`, `balloon_date` |
| `servicer`, `servicing_fee_bps` |

> Keep raw identifiers (loan number, GHL deal id) in a hidden column for traceability.

## Workflow
1. **Ingest** all source files into one workspace (CSV, Google Sheet, or Supabase table `seller_finance_notes`).
2. **Clean data**
   - Normalize monetary fields to USD decimals.
   - Convert dates to ISO (`YYYY-MM-DD`).
   - Standardize statuses (e.g., `Performing`, `30DPD`, `Foreclosure`).
3. **Compute derived metrics**
   ```python
   import pandas as pd
   df['seasoning_months'] = (report_date - pd.to_datetime(df['origination_date'])).dt.days // 30
   df['current_LTV'] = df['current_balance'] / df['current_value']
   df['yield_to_maturity'] = ((df['interest_rate']/12) / (1 - (1+df['interest_rate']/12)**(-df['remaining_term']))).round(4)
   ```
   - Weighted Average Coupon (WAC) and Weighted Average Remaining Term (WART).
   - Payment shock if rate resets or balloon hits.
4. **Score each note** – A/B/C tiers based on LTV, payment history, lien position, and geography.
5. **Validate** – no blanks in required columns, totals tie to source systems, escrow balances positive, lien info confirmed.
6. **Create investor summary** – include:
   - Total unpaid principal, average coupon, WAC, WART.
   - % collateral in each state, occupancy type (OO vs NOO).
   - Delinquency breakout (Performing, 30, 60, 90+).
7. **Export deliverables**
   ```bash
   mkdir -p deliverables/seller-finance-tapes
   python - <<'PY'
   import pandas as pd
   df = pd.read_csv('seller_finance_notes.csv')
   df.to_excel('deliverables/seller-finance-tapes/tape-{}.xlsx'.format(pd.Timestamp.now().strftime('%Y%m%d')), index=False)
   PY
   pandoc tape-summary.md -o deliverables/seller-finance-tapes/summary-$(date +%Y%m%d).pdf
   ```
8. **Link everything** back to the Notion task or CRM deal.

## Red Flags to Call Out
- Current LTV > 80% or collateral value unknown.
- Payment history gaps (no payment in >45 days) or forced-place insurance in effect.
- Wrap notes where underlying lien has balloon/ARM earlier than wrap maturity.
- Missing hazard insurance or taxes > 60 days delinquent.

## Output Structure
```
SELLER FINANCE PORTFOLIO — March 2026
Total UPB: $4.2MM across 37 notes (WAC 8.74%, WART 232 mo)

Tier Mix: 58% A  (LTV <70, OO, never late)
          32% B  (LTV 70-80 or 1x30 past 12m)
          10% C  (wraps with 2nd liens, watch list)

Top Variances
• Note SF-2025-014: current LTV 92% due to ARV downgrade; buyer discount needed.
• SF-2024-033: wrap balloon 2027 while underlying note balloons 2025 → payoff plan required.

Attachments: XLSX tape + PDF summary.
```

## Example Prompts
- "Normalize these five spreadsheets into a single seller-finance tape with all required columns and flag anything missing." 
- "Give me the investor-ready summary for the performing wraps in Dallas and export the tape." 
- "Highlight every note with balloon inside 24 months and add a caution column in the tape."

## Quality Checklist
- Required columns filled, currency formatted, dates ISO.
- Totals reconcile with servicing statements within ±$5.
- Summary explicitly states WAC, WALT, delinquency mix.
- Red-flag column populated for every exception.
- Deliverables saved under `deliverables/seller-finance-tapes/` with timestamp.
