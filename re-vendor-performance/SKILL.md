---
name: re-vendor-performance
description: "Vendor Performance Tracker (#149). Auto-send post-job surveys, aggregate quality/timeliness/price scores, and maintain a vendor leaderboard for property management operations."
---

# Skill: Vendor Performance Tracker (#149)

## Purpose
Track how every vendor performs over time. After each completed work order, auto-send a quick survey to the property manager or resident, aggregate scores across job types and properties, and surface a ranked leaderboard. Lets you reward great vendors with more work and cut the ones dragging the portfolio down.

## When to Use
- After any work order is marked complete in AppFolio or ClickUp.
- Quarterly vendor review to decide who stays on the preferred list.
- When a new vendor category is being evaluated (comparing candidates).
- Preparing a formal vendor scorecard for portfolio audits or lender docs.

## Required Inputs
- Completed work order details (vendor name, job type, property, cost, completion date).
- Survey responses (quality, timeliness, price fairness — 1-5 scale + optional comment).
- Vendor roster from `re-vendor-management` for full context.
- Historical scores (pull from Supabase `vendor_performance` table if available).

## Workflow
1. **Survey Dispatch**
   - On work order close, draft a 3-question survey via GHL or email:
     - Quality of work (1-5)
     - On-time completion (1-5)
     - Price vs. estimate (1-5)
     - Optional: "Would you use this vendor again? Any notes?"
   - Send to property manager (and optionally the tenant who filed the request).
2. **Score Ingestion**
   - Parse survey responses and log to Supabase `vendor_performance` table with fields: vendor_id, job_type, property_id, date, quality_score, timeliness_score, price_score, composite_score, notes.
   - Composite score = weighted average (quality 40%, timeliness 40%, price 20%).
3. **Leaderboard Generation**
   - Query last 90 days of scores, grouped by vendor.
   - Rank by composite score, then by job volume (more jobs = more reliable sample).
   - Flag vendors below 3.0 composite as "At Risk" and above 4.5 as "Preferred."
4. **Vendor Review Report**
   - Generate markdown/docx report with ranked list, trend arrows (improving/declining), and recommendation (promote to preferred, keep, or remove).
   - Flag vendors with fewer than 3 jobs as "Insufficient Data."
5. **Alerts**
   - If a vendor gets two consecutive scores below 3.0 on any dimension, create a ClickUp task for Jake to review and decide whether to remove.

## Outputs
- Survey email/text templates (ready to send via GHL or direct email).
- Supabase log entries for each completed job.
- Ranked vendor leaderboard (markdown table) with composite scores, trend, and status.
- Quarterly vendor review report (docx, uploaded to Drive Clawd Output folder).
- ClickUp alert tasks for underperforming vendors.

## Integrations & Dependencies
- Pulls vendor roster from `re-vendor-management`.
- Writes performance data to Supabase `vendor_performance` table.
- Sends surveys via GHL (use v2 PIT token) or direct email via `gog gmail`.
- Creates ClickUp tasks via ClickUp API (token in TOOLS.md).
- Uploads reports to Drive folder `1EPakHgKl7eOlInEZN0kLeD2Y-WI5lQSb`.

## Example Prompts
- "Work order #1042 at Cedar Ridge (plumber, $380 job) is closed. Send the post-job survey and log it."
- "Generate the quarterly vendor leaderboard for all trades at the Amarillo portfolio."
- "Which vendors have declined the most in score over the past 90 days? Flag them for review."
- "Show me all plumbing vendors sorted by composite score with job counts."

## QA Checklist
- Survey sent within 24 hours of work order close.
- Composite score formula applied consistently (40/40/20 weighting).
- Vendors with <3 jobs labeled "Insufficient Data" — not ranked against others.
- "At Risk" vendors (composite <3.0) have a ClickUp alert task created.
- Report uploaded to Drive and link returned.
