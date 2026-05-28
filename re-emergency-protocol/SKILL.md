---
name: re-emergency-protocol
description: "Emergency protocol manager (#83). Generate step-by-step response plans for on-property emergencies (fire, gas leak, flooding, break-in) with escalation trees, resident comms, and after-action logging." 
---

# Skill: Emergency Protocol Manager (#83)

## Purpose
When an emergency hits, the team needs a clear script. This skill classifies the incident, references property-specific SOPs, generates communication templates, and coordinates vendors, public safety contacts, and internal stakeholders. It also produces after-action reports and insurance documentation checkpoints.

## When to Use
- Resident reports burst pipe, active leak, or sprinkler discharge.
- Security alarm or camera alert indicates break-in or vandalism.
- Fire department/911 dispatch notifies the team of an incident.
- Severe weather warning requires property-wide preparation or post-storm assessment.

## Required Inputs
- Incident description (who, what, when, photos/video if available).
- Property roster with emergency contacts (onsite team, regional, owners, insurance adjuster).
- Preferred vendors for mitigation, restoration, board-up, security (from `re-vendor-management`).
- Resident directory for impacted units.
- Insurance policy requirements (notice time, documentation checklist).
- Regulatory obligations (fire marshal reporting, city notifications).

## Workflow
1. **Incident Classification**
   - Parse the incoming report, identify type (fire, medical, water, electrical, security, weather) and severity.
   - Determine if emergency services already engaged; if not, prompt to call 911.
2. **Immediate Actions**
   - Provide first-step checklist (shut off water main, evacuate building, cut power) tailored to property systems.
   - Send resident alert template (SMS/email) with instructions and safe locations if needed.
3. **Escalation Tree**
   - Notify internal stakeholders in the correct order (onsite → regional → Jake → insurance) with channel-specific drafts.
   - Assign roles: incident commander, communications lead, vendor liaison.
4. **Vendor Dispatch**
   - Recommend mitigation vendors (water extraction, board-up, security) with contact details and ETA expectations.
   - Include access notes, scope, and pictures to capture for insurance.
5. **Documentation & After-Action**
   - Generate incident log capturing timeline, actions taken, costs, photos, police/fire report numbers.
   - Outline follow-up tasks: resident accommodation, insurance claim filing, inspection scheduling.
   - Schedule debrief meeting and lessons-learned entry.

## Outputs
- Incident playbook tailored to event type with ordered steps.
- Draft messages (residents, internal team, vendors, insurance).
- Vendor dispatch packet with scope and access instructions.
- After-action template summarizing impact, costs, and next steps.

## Integrations
- Pull vendor data from `re-vendor-management` and warranty coverage from `re-warranty-tracker` when equipment damage occurs.
- Log incident summary to ClickUp Emergency board and Supabase `pm_incidents` table.
- Trigger calendar reminders for inspections, claim deadlines, or resident follow-ups.

## Example Prompts
- "Burst pipe reported at Building B, units 201-205. Create the emergency protocol response."
- "We have a power outage affecting 40 units with extreme cold outside. Draft communications and action plan."
- "Prepare a hurricane readiness checklist for Bayside Apartments with pre-landfall steps and post-storm inspections."

## QA Checklist
- Safety instructions include turning off utilities or evacuating when appropriate.
- All required stakeholders receive notifications with clear owners.
- Vendor selection references availability and relevant trade.
- After-action log captures timeline, damages, insurance requirements, and scheduled follow-ups.
- Resident communication is clear, calm, and contains support contacts.
