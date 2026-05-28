---
name: monthly-pnl-report
description: "Produce monthly property P&L snapshots. Use when Jake requests income/expense rollups, category deltas, or YTD vs prior-month comparisons."
---

# Monthly P&L Report

This skill turns bookkeeping exports into a crisp monthly profit & loss package. It covers gross income, expenses by category, property-level net cash, and YTD performance so Jake can brief clients or internal stakeholders without reopening QuickBooks.

---

## Inputs Required
| Item | Details |
| --- | --- |
| Ledger export | CSV/JSON with `date`, `property`, `category`, `type` (income/expense), `amount`. Pull from QuickBooks, AppFolio, or Airtable. |
| Target month | `YYYY-MM` string. Usually most recent closed month. |
| Comparison month | Optional. Prior month or same month last year. |
| Notes | Major one-off events (insurance refund, CapEx) for context. |

---

## Workflow
1. **Export** transactions for YTD (ensures YTD math accurate).
2. **Clean** data: ensure all amounts positive, set type `income` or `expense`, map categories to standard taxonomy (R&M, Marketing, G&A, Financing, Taxes).
3. **Run helper script**:
   ```bash
   python skills/monthly-pnl/scripts/monthly_pnl.py \
     --input exports/qbo_ledger.csv \
     --month 2026-02 \
     --compare 2026-01 \
     --type-field txn_type \
     --category-field bucket 
   ```
   The script returns JSON with category totals, property-level net, comparison deltas, and YTD rollup.
4. **Spot-check** totals vs QuickBooks (income-expense = net). Adjust rounding or currency as needed.
5. **Narrative** – summarize top/bottom categories, anomalies, and actions.
6. **Deliver** docx/Notion block with tables + commentary.

---

## Prompt Pattern
```
SYSTEM: You analyze real estate financial statements.
USER:
Month: {{month}}
Comparison: {{comparison_month}}
JSON: ```{{script_output}}```
Notes: {{context}}

Write a concise P&L briefing that includes:
1. Top-line table (income, expense, net for month + WoW or MoM delta)
2. Category callouts (biggest movers, reasons)
3. Property net ranking (top/bottom 3)
4. YTD trajectory vs goal (if provided)
5. Action items (cash leaks to plug, expenses to reclass, revenue levers)
Tone: CFO-style, short sentences, avoid fluff.
```

---

## Script Reference
**`scripts/monthly_pnl.py`**
- Aggregates by month, category, and property.
- Calculates YTD totals and optional comparison month.
- Accepts custom column names via CLI flags.
- Output JSON can be stored in `reports/pnl/YYYY-MM.json` for audit trail.

---

## Output Checklist
- Table: `Metric | Current | Prior | Δ | Notes`
- Category section with bullet commentary.
- Property leaderboard chart/table.
- Calls out non-operating items (CapEx, loan draws) separately.
- Attach CSV/JSON plus Google Sheet if Jake needs to audit numbers.

---

## QA Checklist
- [ ] Net = Income − Expense for both current and comparison months
- [ ] Category totals reconcile to ledger export within $1
- [ ] One-off transactions labeled ("CapEx", "Owner Draw")
- [ ] YTD totals match QuickBooks report
- [ ] Deliverable saved in Drive → Clawd Output → `Finance/Monthly P&L` (docx + JSON)

---

## Escalation Rules
- If net cash is negative two months in a row, ping Jake immediately.
- Highlight any category variance >20% vs average of prior 3 months.
- Flag missing receipts or uncategorized expenses before finalizing report.
