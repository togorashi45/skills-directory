---
name: lead-source-roi-tracker
description: "Analyze marketing channel performance (cost per lead/deal, ROI, reallocation ideas). Use when Jake asks which channels deserve more budget or why acquisition cost is drifting."
---

# Lead Source ROI Tracker

This skill evaluates every paid/organic channel so Jake can reallocate budget quickly. It standardizes CPL/CPD/ROI formulas and produces a narrative + recommendations.

---

## Inputs
| Input | Description |
| --- | --- |
| Performance export | CSV/JSON with columns: `channel`, `spend`, `leads`, `deals`, `revenue` (gross profit per channel). Pull from GHL, Meta, Google Ads, or Airtable. |
| Date range | Usually last 30 days or campaign period. |
| Budget targets | Channel caps or minimums to respect. |
| Notes | Qualitative context (new creative test, tracking bug, staffing change). |

---

## Workflow
1. **Export** channel data plus any offline wins (e.g., referrals) so totals match CRM.
2. **Normalize** channel names (merge "Meta" + "Facebook" etc.).
3. **Run helper script**:
   ```bash
   python skills/lead-source-roi/scripts/lead_roi.py \
     --input exports/channel_performance.csv \
     --channel-field source \
     --spend-field spend_usd \
     --lead-field leads \
     --deal-field deals \
     --revenue-field gross_profit
   ```
4. **Review** JSON output for outliers (0 leads, negative ROI, etc.).
5. **Cross-check** CRM conversions to ensure deals align with marketing data.
6. **Compose** narrative + recommendation table via prompt.
7. **Publish** to Notion marketing dashboard + Slack/Telegram.

---

## Prompt Template
```
SYSTEM: You are a marketing analyst prioritizing budget.
USER:
Channel metrics JSON: ```{{roi_json}}```
Budget notes: {{budget_context}}
Upcoming goals: {{goals}}

Deliver:
1. Table (Channel | Spend | Leads | Deals | CPL | CPD | ROI)
2. Summary paragraph (what's working, what's dragging)
3. Recommendations (Increase / Maintain / Pause) with dollar suggestions
4. Risks or data gaps (if any)
Tone: direct, quant-heavy, no fluff.
```

---

## Script Reference
**`scripts/lead_roi.py`**
- Aggregates spend/leads/deals/revenue per channel.
- Calculates CPL, CPD, deal rate, ROI %, revenue per deal.
- Output ready for prompt context or dashboards.
- Extend to include appointment or call metrics by adding new fields.

---

## Output Checklist
- Numbers rounded: spend to whole dollars, CPL/CPD to $0.01, ROI as %.
- Table sorted descending by ROI or deals (whichever Jake requests).
- Recommendations include specific amounts ("Shift $2K from Google PPC to Direct Mail").
- Mention tracking issues ("Lead source blank for 14 deals").
- Provide next review date if budgets change.

---

## QA
- [ ] Sum of channel spend equals accounting export
- [ ] Deals count aligns with CRM for same window
- [ ] ROI values sanity-check (no divide-by-zero or 10,000% outliers without reason)
- [ ] Reallocation suggestions respect minimum commitments
- [ ] Report saved to Drive → `Clawd Output/Marketing/Lead Source ROI/<YYYY-MM-DD>.docx`

---

## Extensions
- Feed output into Postiz for content recap slides.
- Pair with `weekly-pipeline-report` to prove marketing → pipeline causality.
