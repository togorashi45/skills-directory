---
name: kpi-tracker
description: "Calculate and narrate weekly KPI dashboards (offers, win rate, profit, speed). Use when Jake asks for KPI status, needs dashboard copy, or wants to compare against targets."
---

# KPI Tracker

This skill standardizes how we calculate and present core KPIs for The Real Estate Reset or client accounts. It keeps definitions consistent (what counts as an offer, win, profit, response time) and packages the data into a shareable dashboard snippet.

---

## Inputs
| Input | Description |
| --- | --- |
| Dataset | CSV/JSON with at least `created_at`, `stage`, `offers_made`, `offers_accepted`, `net_profit`, `close_date`, `response_minutes`. Export from CRM, Airtable, or Supabase view. |
| Date window | Start/end dates for the KPI view (defaults to entire dataset if omitted). |
| Targets | Optional revenue, win-rate, or speed targets for comparison. |
| Qualitative notes | Observations about experiments, hiring, or marketing pushes impacting the numbers. |

---

## Workflow
1. **Pull data** from Lead Forge/CRM for the requested period (e.g., last 7 days, MTD).
2. **Normalize** columns (rename to match script defaults or pass flags).
3. **Run helper script**:
   ```bash
   python skills/kpi-tracker/scripts/kpi_trends.py \
     --input exports/pipeline_events.json \
     --start 2026-03-01 --end 2026-03-29 \
     --offer-field offers \
     --accepted-field accepted \
     --profit-field net_profit \
     --response-min-field first_response_minutes
   ```
4. **Augment** raw metrics with targets (e.g., store target file in `targets/kpi.json`).
5. **Narrate** using prompt below to produce dashboard-ready text plus table.
6. **Log** result in Notion KPI dashboard and Drive (docx) if going to a client.

---

## Prompt Template
```
SYSTEM: You are the KPI analyst for The Real Estate Reset.
USER:
Metrics JSON: ```{{kpi_json}}```
Targets: {{target_notes}}
Highlights/risks: {{context}}

Produce:
1. KPI table (Metric | Actual | Target | Δ)
2. Short summary (≤120 words) covering wins, gaps, actions
3. Stage distribution bullet list (top 3 stages by count)
4. Next actions (max 3) with owners
Tone: data-first, zero fluff.
```

---

## Script Reference
**`scripts/kpi_trends.py`**
- Filters rows by date window.
- Calculates offer volume, acceptance rate, profit, cycle time, response speed, stage counts.
- Output JSON is ideal for dashboard ingestion or prompt context.
- Extend by editing `compute()` to add new KPIs (e.g., `avg assignment fee`).

---

## KPI Definitions
- **Offers Made**: number of written offers delivered to sellers/investors.
- **Offers Accepted**: signed or verbal yes (moves to Contract or Escrow stage).
- **Win Rate**: accepted ÷ offers made (percentage).
- **Avg Profit**: average net profit per closed deal.
- **Median Profit**: mitigates outlier flips.
- **Avg Close Days**: days from deal creation to closing, includes escrow time.
- **Avg Response Minutes**: speed-to-lead; anything above 15 min should be flagged.

---

## Output Format
```
KPI Dashboard — Week of {{date}}
Metric | Actual | Target | Δ
offers_made | 18 | 15 | +3
...

Summary: ...
Stage mix: • Lead (24) • Discovery (12) • Proposal (8)
Next actions: [Marcus] tighten follow-up day 2 ...
```
Deliver as Markdown (for Notion/Slack) and docx if needed for clients.

---

## QA Checklist
- [ ] Script counts reconcile with CRM rows
- [ ] Win rate <=100%
- [ ] Profit metrics exclude pending deals
- [ ] Response-time data flagged if missing for >20% of rows
- [ ] Targets clearly stated or labeled "n/a"

---

## Storage
- Save JSON outputs under `reports/kpi/YYYY-MM-DD.json`.
- Snapshot docx to Drive (`Clawd Output/Analytics/KPI`).
- Update Notion KPI dashboard entry with summary + link.
