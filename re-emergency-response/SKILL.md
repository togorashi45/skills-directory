---
name: re-emergency-response
description: "Emergency Response Protocol System (#150). Pre-defined SOP + automation for flood, fire, gas leak, no heat, lockout, and major electrical events — instant tenant + vendor + PM response chain."
---

# Skill: Emergency Response Protocol System (#150)

## Purpose
When a property emergency hits, every second counts. This skill activates a pre-built response protocol based on the emergency type: immediately notifying the right people, dispatching emergency vendors, documenting the incident, and walking the property manager through each required step. No scrambling. No missed calls.

## When to Use
- Tenant reports a flood, burst pipe, sewage backup, no heat, gas leak, fire, lockout, or major electrical issue.
- Property manager gets an after-hours emergency alert.
- Insurance claim needs to be started alongside the physical response.
- Documenting an incident post-response for legal/insurance records.

## Required Inputs
- Emergency type (flood, fire, gas leak, no heat in winter, lockout, electrical, sewage backup, carbon monoxide).
- Property and unit identifier.
- Tenant contact info and access status.
- Vendor emergency contacts (pull from `re-vendor-management`).
- Local utility emergency numbers for the property (gas, electric, water shutoffs).
- Insurance policy number and carrier emergency contact.

## Emergency Protocols

### Flood / Burst Pipe
1. Instruct tenant to shut off water at unit or main valve (provide location).
2. Dispatch emergency plumber immediately (on-call vendor from `re-vendor-management`).
3. Dispatch water mitigation company (add to vendor list under "Water Damage").
4. Notify Jake + property manager via text/Telegram.
5. Document time, scope, photos in incident log.
6. Open insurance claim if damage appears significant (threshold: >$1,000 estimated).

### Gas Leak
1. Instruct tenant: DO NOT use electrical switches, leave the property immediately.
2. Call 911 and local gas company emergency line.
3. Notify Jake immediately.
4. Do NOT enter property until gas company clears it.
5. Document incident, log utility shut-off confirmation.

### No Heat (Winter — Below 40°F Outside)
1. Dispatch HVAC emergency vendor within 2 hours (tenant habitability law trigger).
2. If overnight and vendor ETA >4h, arrange temporary space heater delivery or hotel accommodation.
3. Notify tenant of ETA and steps being taken.
4. Log the issue; if recurring for same HVAC unit, flag for equipment replacement review.

### Fire
1. Confirm 911 has been called by tenant or call immediately.
2. Notify Jake immediately.
3. Do not enter property until fire department clears it.
4. Contact insurance carrier to open claim.
5. Coordinate tenant temporary housing if unit uninhabitable.
6. Document all steps for insurance timeline.

### Lockout
1. Dispatch locksmith (non-emergency; response within 2 hours during business hours, 4 hours after).
2. Verify tenant identity (unit + name match in AppFolio) before authorizing entry.
3. Log the event (time, unit, resolution, cost).

### Sewage Backup
1. Instruct tenant to stop using all water fixtures.
2. Dispatch plumber + sewage remediation vendor.
3. If entire building affected, notify all residents.
4. Health hazard — treat as urgent (same priority as flood).

### Electrical Emergency (Sparking, Outage, Burning Smell)
1. Instruct tenant to flip main breaker if safe to do so.
2. Dispatch licensed electrician (emergency rate).
3. If smell of burning, evacuate and call 911.
4. Do not restore power until electrician clears.

## Workflow
1. **Classify the Emergency**
   - Map incoming report to one of the 7 protocol types above.
   - Assess severity: Life-Safety (gas, fire, carbon monoxide → 911 first), Habitability (no heat, flood), Property Damage (pipe, sewage), Administrative (lockout).
2. **Activate Protocol**
   - Pull the relevant SOP steps above.
   - Auto-generate a task checklist in ClickUp with assignees and deadlines.
   - Send initial response text to tenant (template below).
3. **Dispatch**
   - Pull emergency vendor contacts from `re-vendor-management`.
   - Draft vendor dispatch message with full address, tenant contact, and issue description.
4. **Incident Log**
   - Create incident record: type, property, unit, time reported, time vendor dispatched, time resolved, cost, photos, actions taken.
   - Log to Supabase `incidents` table.
5. **Follow-Up**
   - 24h after resolution: confirm with tenant that issue is resolved.
   - 48h: confirm final vendor invoice received.
   - 7d: check if any follow-up repairs or insurance claim actions are pending.

## Tenant Response Templates
**Initial Acknowledgement:**
"Hi [Name], we received your report about [issue] at [Unit]. We're on it. [Vendor] has been notified and will contact you by [ETA]. Stay safe — call 911 immediately if there's any risk to your safety. We'll follow up shortly."

**Life-Safety:**
"Hi [Name], for your safety: please leave the property immediately and call 911. Do not use any electrical switches. We've contacted the gas company and are coordinating the response. Text us when you're safely outside."

## Outputs
- Activated protocol checklist (ClickUp tasks with deadlines and assignees).
- Vendor dispatch message (ready to send via GHL SMS or direct text).
- Tenant acknowledgement text (ready to send).
- Incident log entry (Supabase + Notion).
- Insurance claim initiation note (if threshold met).

## Integrations & Dependencies
- Pulls emergency vendor contacts from `re-vendor-management`.
- Creates ClickUp tasks via ClickUp API.
- Sends SMS via GHL (v2 PIT token) or direct.
- Logs incidents to Supabase `incidents` table.
- Escalates to Jake via Telegram (chat ID: 7410871077).

## Example Prompts
- "Tenant at 204 Cedar Ridge just texted that there's water coming through the ceiling. Start the emergency protocol."
- "Gas smell reported at 1421 Oak. What do we do?"
- "Tenant locked out at 8 PM at the Amarillo SFR. Handle it."
- "Generate the emergency response checklist for a no-heat report at the Lubbock duplex."

## QA Checklist
- Life-safety emergencies always start with "call 911" instruction.
- Tenant receives acknowledgement text within 10 minutes.
- Vendor dispatched with full address and tenant contact info (not just a name).
- Incident logged with timestamps at each step.
- Follow-up reminders set for 24h, 48h, and 7d after resolution.
