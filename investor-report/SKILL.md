---
name: investor-report-generator
description: "Draft LP/JV investor updates with capital, timeline, and next steps. Use when Jake needs an investor letter, loom script, or report pulled from project finance data."
---

# Investor Report Generator

This skill packages deal-level data into crisp updates for LPs, lenders, or JV partners. It keeps tone professional, highlights capital stewardship, and surfaces next milestones so Jake can keep investors confident without hunting through spreadsheets.

---

## Inputs
| Input | Description |
| --- | --- |
| Project dataset | CSV/JSON containing one row per investor per project with columns: `investor`, `project`, `status`, `capital_committed`, `capital_called`, `pref_rate`, `distributions_paid`, `timeline_phase`, `next_milestone`, `milestone_date`. |
| Supporting context | Construction photos, leasing wins, risks, lender asks. Drop links in the prompt. |
| Reporting period | Typically the last 30 days. |
| Audience | LP group, single investor, or lender? Adjust voice accordingly. |

---

## Workflow
1. **Collect data** from Airtable/QuickBooks (export to `exports/investors_YYYY-MM-DD.csv`).
2. **Filter** to investor or fund needing the update.
3. **Run helper script** to compute totals + pref accruals:
   ```bash
   python skills/investor-report/scripts/investor_snapshot.py \
     --input exports/investors_2026-03-29.csv \
     --investor "Acme Capital"
   ```
4. **Gather highlights**: progress photos, leasing metrics, blockers, decisions needed.
5. **Use prompt** below to create the narrative.
6. **Format** deliverable as:
   - Email draft (HTML) or Google Doc (docx) with branded header.
   - Optional Loom script for video updates.
7. **Store** final doc and JSON snapshot inside `reports/investors/<investor>/<date>/`.

---

## Prompt Template
```
SYSTEM: You are Marcus writing an LP update. Tone = confident, transparent, numbers-first.
USER:
Investor: {{investor_name}}
Snapshot JSON: ```{{snapshot_json}}```
Highlights: {{wins}}
Risks: {{risks}}
Requests/Next Steps: {{asks}}
Attachments: {{links}}

Write an update with sections:
1. Greeting + purpose
2. Portfolio snapshot (capital deployed, pref earned vs paid, distributions)
3. Project bullets (status, percentage complete, upcoming milestone with date)
4. Risks + mitigations
5. Next steps / requests (clear owner + due date)
Close with appreciation + contact info.
```

---

## Script Reference
**`scripts/investor_snapshot.py`**
- Aggregates committed/called capital, pref return, distributions, milestone timelines.
- Filter by investor via `--investor` flag.
- Outputs JSON ideal for prompts or dashboards.
- Extend schema by adding columns and editing the `Project` dataclass.

---

## Output Checklist
- Friendly salutation (“Hi {{Name}},”)
- Table summarizing capital metrics (Committed, Called, Pref Accrued, Paid, Gap)
- Per-project bullets: `Project — Status — % Complete — Next Milestone — Date`
- Risk section referencing actual blockers
- Explicit requests (e.g., "Approve change order", "Confirm ACH wiring details")
- Attachments/links enumerated at bottom

---

## QA
- [ ] Dollar amounts tie to ledger exports
- [ ] Pref gap explanation provided when gap > $0
- [ ] No jargon the investor wouldn’t recognize
- [ ] Sensitive info removed before emailing (internal budgets, hiring chatter)
- [ ] Document saved to Drive → `Clawd Output/Investor Reports/<investor>/<YYYY-MM-DD>.docx`

---

## Escalation
If distributions are behind schedule or significant timeline slips occur, flag Jake in Telegram before sending the update so he can add a personal note.
