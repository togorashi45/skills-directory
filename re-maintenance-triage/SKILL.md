---
name: re-maintenance-triage
description: "Maintenance request triage (#80). Classify inbound maintenance requests by urgency, system, and SLA; dispatch the right vendor or in-house tech; and log the work order with the proper documentation." 
---

# Skill: Maintenance Request Triage (#80)

## Purpose
Use this skill whenever resident maintenance requests arrive through email, SMS, portal, or phone transcription. It standardizes the request, scores severity, checks warranties and service histories, and routes the job to the correct workflow (DIY, in-house tech, preferred vendor, or emergency escalation). Output includes a structured work order, ETA guidance back to the resident, and ClickUp/PM software updates.

## When to Use
- New maintenance ticket submitted through AppFolio/Yardi/Buildium.
- Resident texts or emails the team describing an issue.
- After-hours answering service transcript arrives and needs a decision.
- Portfolio review requires a list of outstanding issues by priority.

## Required Inputs
- Request text (raw message, ticket description, or transcript).
- Property and unit identifier plus resident contact info.
- Photo/audio/video attachments if available.
- Current vendor roster with service categories and coverage hours (pull from `re-vendor-management`).
- Warranty and service plan data for appliances/HVAC (pull from `re-warranty-tracker`).
- SLA matrix (what qualifies as Emergency, Urgent, Routine) with response time targets.

## Workflow
1. **Ingest + Enrich**
   - Normalize the request text, extract key facts (system affected, symptoms, access constraints).
   - Lookup resident and unit details (pets, accessibility notes, entry permissions).
2. **Severity Scoring**
   - Apply rules: water intrusion, gas leaks, HVAC failure during extreme temps, electrical arcing = Emergency.
   - Check request time vs. office hours to determine after-hours escalation.
   - Assign SLA tier (Emergency <4h, Urgent <24h, Routine <72h) and include reasoning.
3. **Decision Tree**
   - Verify warranty coverage to avoid dispatching paid vendor when appliance still covered.
   - Cross check open tickets to avoid duplicates. Merge if same issue active.
   - Decide route: DIY instructions to resident, assign in-house tech, or schedule vendor.
4. **Dispatch Package**
   - Create structured work order with issue summary, entry instructions, safety notes, resident availability.
   - Suggest top three vendors with availability pulled from `re-vendor-management`.
   - Draft resident communication (acknowledgement + ETA) and internal Slack/ClickUp update.
5. **Logging & KPIs**
   - Update maintenance log (Supabase / Notion) with SLA tier, root cause tags, estimated cost.
   - Trigger follow-up reminder based on SLA until status marked complete.

## Outputs
- JSON/markdown work order object (property, unit, issue, SLA, assigned vendor/tech, attachments list).
- Resident-facing acknowledgement template with clear ETA.
- Internal checklist of next actions (dispatch, parts, follow-up photos).
- KPI entry (new ticket + severity) for maintenance dashboard.

## Integrations & Dependencies
- Pull vendor capability matrix from `re-vendor-management`.
- Query warranty coverage via `re-warranty-tracker`.
- Push tasks to ClickUp Maintenance list or AppFolio work order via API.
- Optional SMS/email send through GHL or Twilio.

## Example Prompts
- "Apt 304 at Cedar Ridge reported water dripping from ceiling after storm. Triage this request."
- "After-hours voicemail transcription attached. Decide if emergency, choose vendor, and draft resident text."
- "Batch triage these 12 webform submissions and produce an SLA summary table."

## QA Checklist
- SLA tier assigned with explicit reasoning referencing symptoms.
- Vendor or tech assignment matches skill requirement and coverage hours.
- Duplicate detection performed (ticket ID included if merged).
- Resident communication includes ETA and instructions.
- Work order log entry lists warranty status and cost estimate (even if TBD).
