---
name: re-preventive-maintenance
description: "Preventive maintenance scheduler (#82). Build rolling maintenance calendars by property, trade, and asset type so critical systems are serviced before they fail." 
---

# Skill: Preventive Maintenance Scheduler (#82)

## Purpose
Stay ahead of HVAC, plumbing, life-safety, roofing, elevator, generator, and appliance maintenance. This skill consolidates manufacturer schedules, warranty requirements, and local code mandates, then generates a 12-month calendar with work orders, vendor assignments, and budget forecasts.

## When to Use
- Quarterly O&M planning for multifamily or SFR portfolios.
- Onboarding a new property and needing a baseline PM schedule.
- Preparing lender/insurance documentation proving scheduled maintenance.
- Identifying gaps that could void warranties or create liability.

## Required Inputs
- Property roster with asset types (HVAC tonnage, roof age, boiler type, elevators, pools, fire systems).
- Manufacturer recommended service intervals and warranty conditions (pull from `re-warranty-tracker`).
- Vendor availability + pricing from `re-vendor-management`.
- Historical maintenance logs (optional) to understand seasonality or missed events.
- Budget constraints or caps per property/month.

## Workflow
1. **Asset Inventory**
   - Build structured list: system, make/model, install date, warranty expiry, last service date.
   - Flag regulatory requirements (sprinkler and alarm inspections, backflow testing, elevator certificates).
2. **Interval Mapping**
   - Map each asset to frequency (monthly, quarterly, annually, seasonal) and required technician type.
   - Apply climate-specific adjustments (HVAC filter changes monthly during high pollen months, etc.).
3. **Calendar Build**
   - Generate 12-18 month schedule with exact target weeks, buffer for vendor lead times, and groupings to reduce truck rolls.
   - Attach estimated cost per visit and highlight months exceeding budget thresholds.
4. **Dispatch Prep**
   - For each scheduled task, auto-create draft work order with scope, checklists, safety notes, warranty reminders.
   - Assign preferred vendor or in-house tech plus backup options.
5. **Monitoring**
   - Sync schedule to ClickUp or Google Calendar for reminders.
   - Track completion status, capture actual cost, and roll-forward missed tasks.

## Outputs
- Property-by-property maintenance calendar (table or ICS feed) with task, responsible party, ETA, cost.
- Budget rollup showing monthly preventive spend vs. target.
- Checklist package for each task (filters to change, photos to capture, data to log).
- Alert list for overdue tasks or upcoming warranty-critical visits.

## Integrations
- Consumes warranty data from `re-warranty-tracker` and vendor availability from `re-vendor-management`.
- Writes schedule + status into Supabase `pm_preventive_schedule` for reporting dashboards.
- Optionally posts reminders to Slack #maintenance or ClickUp automations.

## Example Prompts
- "Create a 12-month preventive maintenance calendar for the five Amarillo duplexes (gas furnaces, tankless water heaters, composition roofs)."
- "Are any upcoming tasks tied to warranties expiring in the next 60 days? Generate alerts."
- "Group March filter changes and dryer vent cleaning into one day per property with vendor assignments."

## QA Checklist
- Every critical system has at least one scheduled task before its recommended interval lapses.
- Vendor assignments respect capacity and coverage notes.
- Budget table totals match the sum of individual tasks.
- Overdue or missed tasks clearly marked with follow-up action.
- Output references source documents for regulatory tasks (permit numbers, inspection forms) when provided.
