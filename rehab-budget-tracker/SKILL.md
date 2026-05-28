# Rehab Budget Tracker — Skill #50

**Skill ID:** rehab-budget-tracker  
**Category:** Rehab & Project Management  
**Status:** Built  
**Target Users:** RE investors, flippers, rehabbers, project managers

## Description

Track rehab budget vs. actuals in real time. Manages budget deltas, contingency drawdowns, and change order impacts. Surfaces variance alerts before they become surprises. Works as a running log you update as invoices come in.

## When to Use

- Project kick-off: enter SOW budget as baseline
- Throughout construction: log invoices and payments as they happen
- Change orders: update budget impact immediately
- Weekly: review variance report to catch overruns early
- Project close: generate final P&L and lessons learned

## Inputs

1. **Baseline budget** — winning contractor bid or SOW estimate
2. **Property address and project name**
3. **Contingency amount** — typically 10–15% of total budget
4. **Invoice/payment records** — contractor, amount, date, line item, payment method
5. **Change orders** (if any) — from `change-order-manager` skill
6. **Draw schedule** — planned payment milestones

## Outputs

- **Budget vs. Actual table** — by line item and trade
- **Variance report** — dollar and % over/under for each item
- **Contingency status** — how much remains, rate of burn
- **Projected final cost** — based on current run rate
- **Overspend alerts** — line items >10% over budget
- **Project-close P&L summary**

## Steps

1. **Set up baseline** — use SOW estimate or winning bid to populate budget column
2. **Set contingency** — enter 10–15% reserve line in the tracker
3. **Log each invoice** — as paid; include trade, description, amount
4. **Run variance check** — weekly minimum; immediately after any change order
5. **Update contingency** — draw down when overruns occur
6. **Close out** — generate final P&L when project complete

## Example Prompts

### Project Setup
```
Set up a rehab budget tracker for this project.

Property: [ADDRESS]
Project Type: [Flip/BRRRR/Rental]
Start Date: [DATE]
Expected Completion: [DATE]
Target ARV: $[XXX,XXX]

Baseline Budget (from winning bid):
[PASTE LINE ITEMS AND AMOUNTS]

Contingency: 12% = $[XXX]

Format as a budget tracking table with columns:
- Line Item | Trade | Budget | Spent to Date | Remaining | Variance % | Status
Add a totals row and a contingency row.
```

### Weekly Variance Update
```
Update my rehab budget tracker with these new invoices.

Current Tracker State:
[PASTE CURRENT TRACKER]

New Invoices This Week:
1. [Contractor] — [Description] — $[Amount] — [Date]
2. [Contractor] — [Description] — $[Amount] — [Date]
...

Please:
1. Update the Spent to Date column for each affected line item
2. Recalculate Remaining and Variance % for all items
3. Flag any line item now >10% over budget
4. Update contingency balance if any overruns were absorbed
5. Project final cost based on current spending trajectory
```

### End-of-Project P&L
```
Generate a final rehab P&L summary for this project.

Property: [ADDRESS]
Purchase Price: $[XXX,XXX]
Acquisition Costs: $[XXX] (closing costs, inspection, etc.)
Holding Costs: $[XXX] (interest, taxes, utilities, insurance)
Final Rehab Cost: [FROM TRACKER]
Sale Price: $[XXX,XXX]
Selling Costs: $[XXX] (commissions, closing, concessions)

Show:
- Total project cost
- Gross profit
- Net profit
- ROI %
- Equity multiple
- Lessons: what line items went over and by how much
```

## Scripts

### Budget Tracker Template (CSV-ready)

```
Line Item,Trade,Budget,Invoice 1,Invoice 2,Invoice 3,Total Spent,Remaining,Variance $,Variance %,Status
Kitchen Remodel,GC,12000,,,,,,,, 
Bath #1,Plumbing/GC,5000,,,,,,,,
Bath #2,Plumbing/GC,4500,,,,,,,,
Roof,Roofing,9000,,,,,,,,
HVAC,HVAC,7500,,,,,,,,
Electrical,Electrical,4000,,,,,,,,
Flooring,GC,6000,,,,,,,,
Interior Paint,GC,3500,,,,,,,,
Exterior Paint,GC,4000,,,,,,,,
Landscaping,GC,1500,,,,,,,,
Misc/GC,GC,2000,,,,,,,,
Contingency (12%),RESERVE,7200,,,,,,,,
TOTAL,,66200,,,,,,,,
```

### Variance Alert Rules

| Variance | Action |
|----------|--------|
| <5% over | Monitor — within normal tolerance |
| 5–10% over | Flag — investigate cause, notify GC |
| 10–20% over | Alert — draw from contingency, assess impact on deal |
| >20% over | Escalate — stop work if needed, full project review |
| <0% (under) | Great — bank the savings or apply to another line |

### Contingency Drawdown Log

```
CONTINGENCY TRACKER
Starting Balance: $[XXX]
Date | Line Item | Reason | Amount Used | Balance Remaining
[DATE] | [ITEM] | [REASON] | $[AMT] | $[BAL]
```

## Tips

- Log invoices same day you pay — don't let it pile up
- Separate contingency from budget — never start a project without it
- Track by trade, not just by contractor (one GC may do multiple trades)
- Take photos of each completed milestone before releasing payment
- Use the `draw-schedule` skill to tie payments to milestones, not calendar dates
- Red flag: if contingency is 50%+ consumed before 50% complete — stop and reassess

## Related Skills

- `scope-of-work` — source of the baseline budget
- `contractor-bid-analyzer` — winning bid becomes budget baseline
- `change-order-manager` — updates this tracker when scope changes
- `draw-schedule` — planned payment milestones align with this tracker
