---
name: re-warranty-tracker
description: "Warranty tracker (#84). Track appliance, system, and contractor warranties by property with expiration alerts, claim instructions, and integration hooks for maintenance routing." 
---

# Skill: Warranty Tracker (#84)

## Purpose
Stop paying for repairs that should be covered. This skill builds a structured registry of all warranties (HVAC, roofs, appliances, service contracts, smart locks, solar, etc.), monitors expiration dates, and surfaces coverage details when maintenance tickets arrive. It also stores claim procedures, required documentation, and preferred service contacts.

## When to Use
- Onboarding a new property or after major capex projects.
- Before dispatching a vendor to verify if the item remains under warranty.
- Monthly audit to renew extended service plans or track expiring coverage.
- Preparing insurance claims or lender reports that require proof of upkeep.

## Required Inputs
- Inventory list per property: asset name, serial/model number, install date, vendor, cost.
- Warranty documents (PDF, email, contract) with coverage duration, inclusions/exclusions, claim process, authorized servicers.
- Preventive maintenance logs (to prove compliance with warranty requirements).
- Contact info for manufacturer or service provider.
- Alert preferences (days before expiration, who to notify).

## Workflow
1. **Document Capture**
   - Parse PDFs/emails to extract coverage length, start date, conditions, claim contact, and RMA steps.
   - Standardize fields (date format, coverage type, asset category).
2. **Registry Build**
   - Store in Supabase/Notion table with unique IDs linked to property and unit.
   - Tag whether warranty transfers to new owner or resident.
3. **Monitoring & Alerts**
   - Calculate expiration date and alert windows (30/60/90 days) based on alert settings.
   - Flag assets missing proof of required maintenance.
4. **Ticket Integration**
   - When `re-maintenance-triage` or `re-preventive-maintenance` runs, cross-check asset coverage and suggest warranty claim path before dispatching a paid vendor.
   - Provide claim checklist (photos, serial plate, maintenance receipts) and contact info.
5. **Renewal & Replacement Planning**
   - Produce monthly summary of expiring warranties, replacement cost, and renewal options.
   - Note if extended coverage is recommended vs. equipment replacement.

## Outputs
- Warranty roster report sorted by property, including asset, coverage type, expiration, authorized vendor, claim steps.
- Alert digest of coverage expiring within defined window.
- Claim packet template with documentation checklist and contact script.
- API-ready object for maintenance integrations (asset_id, under_warranty flag, vendor contact).

## Integrations
- Feeds coverage flags directly to `re-maintenance-triage`, `re-preventive-maintenance`, and `re-emergency-protocol`.
- Stores structured data in Supabase `pm_warranties` table with webhook notifications to ClickUp.
- Optional Drive folder linking each asset to its source PDF and photos.

## Example Prompts
- "Ingest these HVAC warranty PDFs for Lakeshore Townhomes and show what expires this year."
- "Before dispatching for Unit 210 dishwasher leak, confirm if the appliance is still under warranty and outline the claim steps."
- "Generate a monthly report of all warranties expiring within 60 days plus suggested renewal actions."

## QA Checklist
- Each record includes asset, serial/model, start date, expiration date, coverage summary, claim contact, and maintenance requirement notes.
- Alerts list is deduplicated and grouped by property/responsible owner.
- Claim instructions specify documentation needed before contacting manufacturer.
- Integration payload includes boolean flag for under_warranty and authorized vendor references.
- Source document link or filename recorded for audit trail.
