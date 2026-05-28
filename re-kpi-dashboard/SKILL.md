# Skill: KPI Dashboard Generator (#95)

## Description
Generate weekly/monthly KPI reports for real estate investment operations — deals analyzed, offers made, closed, profit, and other key performance metrics. Outputs formatted reports as `.docx` and uploads to Google Drive.

## Trigger Phrases
- "generate KPI report"
- "weekly KPI summary"
- "monthly performance report"
- "how are we performing"
- "KPI dashboard"
- "deal stats"
- "performance metrics"

## What This Skill Does
1. **Collects data** from available sources (ClickUp tasks, GHL pipeline, manual input, or Jake's input)
2. **Calculates KPIs** across the reporting period
3. **Generates a formatted report** with trend indicators
4. **Uploads to Google Drive** → Rspur Team → Clawd Output

## KPIs Tracked

### Deal Flow
- Deals Analyzed (leads reviewed/underwritten)
- Offers Made
- Offers Accepted / Acceptance Rate
- Deals Under Contract
- Deals Closed

### Financial Performance
- Gross Revenue (closed deals)
- Net Profit (after costs)
- Average Deal Profit
- Total Acquisition Cost
- Total Rehab Cost
- ARV vs Purchase Price spread

### Portfolio Health
- Active Rentals
- Occupied Units / Vacancy Rate
- Monthly Cash Flow (actual vs projected)
- Total Portfolio Value (estimated)

### Pipeline Health
- Leads in Pipeline (GHL)
- Stage-by-stage breakdown
- Conversion rates between stages

## Data Sources (in priority order)
1. Jake provides numbers directly in chat
2. GHL pipeline API (see TOOLS.md for credentials)
3. ClickUp tasks with deal data
4. Manual spreadsheet/notes Jake pastes

## Report Formats

### Weekly Report
```
RE Reset — Weekly KPI Report
Week of [date range]

DEAL FLOW
✅ Deals Analyzed: X
📋 Offers Made: X
🤝 Offers Accepted: X (XX%)
📝 Under Contract: X
🏠 Closed: X

FINANCIAL
💰 Revenue This Week: $X
📈 Net Profit: $X
💵 Avg Deal Profit: $X

PIPELINE (GHL)
🔵 Total Leads: X
[Stage breakdown]

NOTES
[Any context Jake added]
```

### Monthly Report
Full version of above plus:
- Month-over-month comparisons
- YTD totals
- Top deal of the month
- Biggest bottleneck / opportunity

## Output
1. Report as `.docx` with RE Reset branding
2. Upload to Google Drive → Clawd Output
3. Share link in chat

## Usage Instructions

**Step 1: Ask Jake for the period**
"What period are we reporting on — this week, last week, this month?"

**Step 2: Collect data**
Either pull from GHL/ClickUp automatically or ask Jake:
- "How many deals did you analyze this [period]?"
- "Offers made? Accepted?"
- "Any closes? What was the profit?"

**Step 3: Generate report**
Fill the template with real numbers. Calculate rates and totals.

**Step 4: Format and deliver**
Create `.docx` with RE Reset colors (#C65E2C terracotta headings, #36544F dark green accents).
Upload to Drive. Share link.

## GHL Pipeline Pull (Automated)
```bash
# Pull leads from GHL Ready to Reset Sales pipeline
curl -s "https://rest.gohighlevel.com/v1/pipelines/4YToLqGgxqlQMRmeXHRg/opportunities" \
  -H "Authorization: Bearer $GHL_API_KEY" | python3 -c "
import sys, json
data = json.load(sys.stdin)
opps = data.get('opportunities', [])
from collections import Counter
stages = Counter(o.get('pipelineStageId','unknown') for o in opps)
print(f'Total: {len(opps)}')
for stage, count in stages.items():
    print(f'  {stage}: {count}')
"
```

## Notes
- Always ask Jake to confirm numbers before publishing
- Flag if any metric is significantly below prior period
- Keep reports scannable — bullet points over paragraphs
- Upload every report, even quick ones — Jake reviews via Drive
