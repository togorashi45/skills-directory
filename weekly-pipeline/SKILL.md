---
name: weekly-pipeline-report
description: "Generate investor-grade weekly pipeline updates. Use when a CRM export needs to be summarized into stage counts, conversion rates, stuck deals, and next actions." 
---

# Weekly Pipeline Report

This skill converts raw CRM exports into a weekly pipeline briefing that Jake can drop into emails, investor updates, or the Mission Control dashboard. It standardizes how we count deals in each stage, highlight movement week-over-week, and surface bottlenecks before they stall revenue.

---

## When to Trigger
- Jake asks for a "pipeline update" or "weekly pipeline report"
- Preparing a Monday briefing, investor call, or partner touchpoint
- Need to compare pipeline health versus prior week or forecast cash-in dates

---

## Required Inputs
| Input | Description |
| --- | --- |
| CRM export | CSV or JSON dump with at minimum `deal_id`, `stage`, `owner`, `last_activity`, `value`, `created_at`, `close_date` |
| Stage order | Ordered list of stages (e.g., `Lead → Discovery → Proposal → Contract → Closed Won`). Required for conversion math. |
| Reporting window | Typically trailing 7 days. Note wins, losses, new deals created within the window. |
| Context | Wins/losses worth calling out, objections overcome, new experiments running. |

---

## Data Hygiene Checklist
1. **Normalize stages** – map ad-hoc names (`"Contract Sent"`, `"Contract Out"`) into canonical stage list before running calculations.
2. **Dates** – ensure `last_activity` is populated. The helper script treats blank dates as stuck.
3. **Currency** – convert all values to USD before totals.
4. **Duplicates** – dedupe on `deal_id`.

---

## Workflow
1. **Extract** CRM data filtered to active + recently closed deals.
2. **Normalize** columns (rename headers to match defaults or pass custom flags to the script).
3. **Run helper script** to generate quantitative metrics:
   ```bash
   python skills/weekly-pipeline/scripts/pipeline_metrics.py \
     --input exports/pipeline_2026-03-29.csv \
     --stage-field stage \
     --date-field last_activity \
     --value-field deal_value \
     --stuck-threshold 10 \
     --ordered-stages "Lead" "Discovery" "Proposal" "Contract" "Closed Won"
   ```
4. **Capture deltas** – compare counts and conversion rates versus last week's JSON output (store prev outputs under `reports/pipeline/YYYY-MM-DD.json`).
5. **Qualitative scan** – read stuck deal list, Slack/CRM notes, and calendar invites to learn why deals froze.
6. **Compose narrative** using prompt pattern below.
7. **QA** using checklist.
8. **Deliver** as:
   - Slack/Telegram summary
   - Google Doc section for investor update
   - Notion log entry (Pipeline Dashboard)

---

## Prompt Template (Claude / Sonnet)
```
You are Marcus generating the Real Estate Reset weekly pipeline report.

Context:
- Stage order: {{stage_order}}
- This week metrics JSON: ```{{current_metrics}}```
- Last week metrics JSON (optional): ```{{prior_metrics}}```
- Notable wins/losses: {{highlights}}
- Experiments/tasks in flight: {{inflight}}

Create a briefing with:
1. Top-line movement (new deals, wins, fallout, total pipeline value)
2. Conversion funnel table (stage, count, value, WoW delta, conversion %)
3. Stuck deals worth escalation (why, owner, next move)
4. Action items for Marcus + Jake (max 3)
Tone: confident, numbers-first, no fluff. Short sentences.
```

---

## Script Reference
**`scripts/pipeline_metrics.py`**
- Outputs JSON with stage counts, stage value totals, conversion rates, and stuck deal rows.
- Accepts CSV or JSON. Use `--ordered-stages` to control conversion math.
- Extendable: add fields like `probability` or `owner` by editing the helper functions.
- Store outputs under `reports/pipeline/<date>.json` to unlock WoW comparisons.

---

## Output Structure
1. **Executive summary** – single paragraph with wins/losses + total pipeline value.
2. **Stage table** – Markdown table with Stage | Deals | $ Volume | Δ WoW | Conv %.
3. **Stuck deals** – bullet list `Deal — Owner — Days stuck — blocker — next move`.
4. **Action items** – 2–3 bullets tagged `[Owner]`.

---

## QA Checklist
- [ ] Stage counts reconcile with CRM export totals
- [ ] Conversion percentages add up logically (no >100% unless justified)
- [ ] Highlighted stuck deals have explicit owners + next steps
- [ ] Values rounded to nearest $100 (or specify exact if low volume)
- [ ] Deliverable saved to Notion Pipeline page + Drive folder (`reports/pipeline/YYYY-MM-DD.docx`)

---

## Handoff Notes
- Attach the script output JSON + final report when sharing with Jake.
- Update Mission Control after posting.
- If major swing (>20% delta) occurs, flag in Telegram immediately instead of waiting for the weekly brief.
