# CRM Output Formatter — Lead Auto-Qualifier

## GHL (GoHighLevel) Field Mapping

When outputting a qualified lead to GHL, map these fields:

| LPMAMA Output | GHL Field |
|---|---|
| Seller Name | Contact: First/Last Name |
| Property Address | Contact: Address |
| Lead Score | Custom Field: lead_score |
| Grade (A/B/C/D) | Custom Field: lead_grade |
| Deal Type Flag | Custom Field: deal_type |
| Motivation Summary | Contact: Notes (first line) |
| Next Action | Task: Title + Due Date |
| LPMAMA Breakdown | Custom Field: lpmama_notes |

**Pipeline Stage by Grade:**
- A-Lead → "Hot Lead" stage (book appointment)
- B-Lead → "Warm Follow-Up" stage (24h callback)
- C-Lead → "Drip Sequence" stage (automated nurture)
- D-Lead → "Disqualified" or "Long-Term Nurture"

## ClickUp Field Mapping

Task Name: `[GRADE] Seller Name — Address — Score/100`
List: Lead Pipeline
Priority: A=Urgent, B=High, C=Normal, D=Low

Custom Fields:
- Lead Score: [number]
- Deal Type: [dropdown: Wholesale / Subject-To / Seller Finance / Disqualify]
- Motivation: [text]
- Next Action: [text]

## Podio Field Mapping

App: Seller Leads
- Contact Name → "Lead Name"
- Score → "Lead Score" (number)
- Grade → "Priority" (category: Hot/Warm/Cool/Cold)
- Deal Type → "Strategy" (category)
- Notes → "Intake Notes"

## Batch Export Format (CSV)

For batch processing, output one row per lead:

```csv
Name,Address,Score,Grade,DealType,Motivation,NextAction,Notes
"John Smith","123 Main St Lubbock TX",82,B,Wholesale,"Wants to sell, timeline 60 days","Call back within 24h","Inherited property, needs roof, owes $40k"
```
