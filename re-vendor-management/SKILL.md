---
name: re-vendor-management
description: "Vendor management system (#81). Maintain a live roster of maintenance vendors with pricing, response times, compliance documents, and performance scores so dispatch decisions are data-backed." 
---

# Skill: Vendor Management System (#81)

## Purpose
Centralize every third-party vendor used for maintenance, turns, landscaping, cleaning, security, and specialty trades. The skill ingests contracts, insurance certificates, pricing sheets, and historical job feedback, then returns a scored directory that maintenance ops can query by trade, geography, cost, and availability.

## When to Use
- Refreshing the preferred vendor list for a new market.
- Preparing bids or comparing quotes for a specific asset.
- Auditing vendor compliance (COI expiration, W-9 on file).
- After a job completes and you need to log quality feedback.

## Required Inputs
- Vendor details: company name, trade(s), service areas, coverage hours, licensing, insurance, emergency surcharge rules.
- Pricing references: hourly rates, trip charges, unit turn packages, seasonal retainers.
- Compliance docs: insurance certificate expiry dates, W-9 status, contracts.
- Historical performance metrics: response time, jobs completed, first-time fix %, resident satisfaction, cost variance vs. estimate.
- Preferred ranking rules (ex: prioritize vendors with <2 hr response for HVAC emergencies).

## Workflow
1. **Data Intake**
   - Parse spreadsheets, PDFs, GHL/CRM notes, and ClickUp tasks for vendor info.
   - Normalize fields (currency, units, coverage window, license numbers).
2. **Scoring & Tagging**
   - Compute composite vendor score: (Response Time 30%, Quality 30%, Cost 20%, Compliance 10%, Capacity 10%).
   - Tag specialties (HVAC, plumbing, electrical, make-ready, handyman, mitigation).
   - Flag vendors missing documents or with expired COI.
3. **Availability & Capacity**
   - Store standard lead times plus emergency response commitments.
   - Track current workload if integrations provide (number of open jobs, paused status).
4. **Matching Engine**
   - Build queryable view: filter by property zip radius, issue type, SLA tier, warranty-authorized provider.
   - Recommend top 3 per request with reasoning (score, rate, distance, on-call status).
5. **Feedback Loop**
   - After each job, collect quality rating, time-to-complete, cost variance.
   - Update running averages and trigger re-approval if score drops below threshold.

## Outputs
- Markdown/JSON vendor directory grouped by trade with key stats (score, rate, coverage, documents on file).
- Heatmap or table showing service gaps (no plumbing vendor for East Fort Worth, etc.).
- Alerts for expiring insurance or licenses within 30 days.
- Recommended vendor shortlist for a specific ticket when invoked by other skills.

## Integrations & Storage
- Sync roster to Supabase table `pm_vendors` for use by `re-maintenance-triage` and `re-preventive-maintenance`.
- Optionally push compliance alerts to ClickUp (Maintenance Ops list).
- Store documents in Drive folder and reference link inside output.

## Example Prompts
- "Update the vendor roster with these three new plumbers and show me who covers 24/7 emergencies in Denton." 
- "Which HVAC vendor has the fastest average response time and valid COI for 123 Main?"
- "Generate a markdown table of all vendors whose insurance expires within 30 days."

## QA Checklist
- Every vendor entry includes trade, coverage area, contact, response time, pricing, compliance status, and composite score.
- Expired documents flagged with date and required action.
- Recommendations cite both data (score, cost) and constraints (on-call window, distance).
- Output free of duplicate vendor IDs and aligned with latest Supabase records.
