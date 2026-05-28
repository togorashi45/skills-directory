---
name: market-snapshot-report
description: "Produce weekly market snapshots (listings, pendings, price change, DOM). Use when Jake wants quick market intel for content, client briefings, or acquisition decisions."
---

# Market Snapshot Report

This skill converts MLS/exported data into a one-page market brief. It highlights supply, demand, and pricing pressure so Jake can speak confidently on podcasts, newsletters, or sales calls.

---

## Inputs
| Input | Description |
| --- | --- |
| MLS feed / API export | CSV/JSON with rows containing `status`, `list_price`, `dom`, and a flag for price changes. Pull from data warehouse or local MLS download. |
| Geographic scope | County, zip bundle, or metro. Include in prompt + chart labels. |
| Period label | Usually "Week of {{date}}". |
| Supplemental intel | News items (rate changes, builder announcements) to add color. |

---

## Workflow
1. **Download** data for the target period (new listings + status changes).
2. **Clean** statuses (Active, Pending, Closed) and ensure DOM/list price numeric.
3. **Run helper script**:
   ```bash
   python skills/market-snapshot/scripts/market_snapshot.py \
     --input exports/mls_week_2026-03-29.csv \
     --market "DFW" \
     --period "Week of Mar 29"
   ```
4. **Layer context**: pull Mortgage News Daily rate average, track notable builder incentives, etc.
5. **Compose** narrative/table via prompt.
6. **Deliver** as Slack/Telegram summary, docx for newsletter, or Notion card.

---

## Prompt Template
```
SYSTEM: You write concise real estate market briefs.
USER:
Market stats JSON: ```{{snapshot_json}}```
Context bullets: {{context}}
Comparisons: {{last_week_json}}
Audience: {{buyer_agents|investors}}

Produce:
1. Title "{{market}} Market Snapshot — {{period}}"
2. Table with columns Metric | This Week | WoW Δ
3. 3 bullets on supply, demand, pricing
4. "Watch List" section with risks/opportunities (rates, builders, legislation)
Tone: confident, data-driven, short sentences.
```

---

## Script Reference
**`scripts/market_snapshot.py`**
- Counts new listings, pendings, closings, price changes.
- Computes median list price and average DOM.
- Accepts CSV/JSON and customizable column names.
- Extend by adding absorption-rate or months-of-inventory calculations.

---

## Output Checklist
- Title includes market + week ending date
- Table metrics: New Listings, Pendings, Closed, Price Changes, Median List Price, Avg DOM
- Bullets translate stats into action ("New listings +12% WoW; more negotiation leverage")
- Watch list contains 2–3 short items with owners if actions required
- Provide CTA when used in content ("Book a Bottleneck call")

---

## QA
- [ ] Counts reconcile with MLS filters
- [ ] DOM + price values rounded (whole days, nearest $100)
- [ ] WoW deltas positive/negative labeled with ↑/↓ or +/-
- [ ] Context references actual data (no speculation without attribution)
- [ ] Report saved under `reports/market-snapshot/<market>/<YYYY-MM-DD>.docx`

---

## Extensions
- Add zip-level appendices in `references/` if needed for deep dives.
- Use same script output to feed Instagram carousel templates or the newsletter.
