---
name: tenant-communication-bot
description: Automate tenant-facing messaging for rent reminders, late notices, maintenance updates, renewal nudges, and broadcast alerts across email, SMS, and voice drops. Use when you need consistent, logged communication without manually rewriting messages.
---

## Communication Types
1. **Rent Cycle**
   - Upcoming rent reminder (T-3 days)
   - Rent due today
   - Grace period ending
   - Late notice + late fee warning
2. **Maintenance & Access**
   - Work order received, technician scheduled, follow-up survey
   - Entry notices (24/48-hour access)
3. **Renewal & Retention**
   - 120/90/60-day renewal check-ins
   - Lease increase explanation, renewal links, decline confirmation
4. **Broadcast Alerts**
   - Emergency water shutoff, severe weather, community events
   - Policy updates (parking, trash, amenity closures)

## Inputs
```
Tenant profile: name, unit, contact channels (SMS, email, voice), timezone, language preference
Lease data: rent amount, due date, grace period, renewal date, late fee rules
Maintenance data: work order id, technician, appointment window, instructions
Templates: stored at references/tenant-comm/templates/{category}/{channel}.md
Automation platform: GoHighLevel, Twilio, Postmark, Mailgun, Slack webhook
```

## Workflow
1. **Segment & Trigger**
   - Query Rent Tracker or CRM for target cohort (e.g., rent due in 3 days, delinquent >5 days, renewal window, open maintenance ticket).
   - Ensure opt-out status respected.

2. **Template Selection**
   - Choose template by category + channel.
   - Templates use token syntax `{{tenant_first}}`, `{{rent_due}}`, `{{link_portal}}`.
   - For bilingual delivery, store `es/` variants.

3. **Personalization Payload**
   - Gather merge variables: amount due, balance, payment link, ticket status, technician ETA.
   - Include compliance statements (e.g., “This is a rent reminder” in SMS for TCPA).

4. **Delivery**
   - SMS: Twilio/GoHighLevel sequences.
   - Email: HTML template with RE Reset branding.
   - Voice drop: upload mp3 produced via ElevenLabs (if permitted) to voicemail drop provider.
   - Push notifications (optional) via property app.

5. **Logging**
   - Write every outbound event to `communications_log` table: tenant_id, timestamp, channel, template_id, status, user_id.
   - Capture replies and escalate to human if flagged keywords (heat, water, legal, threat).

6. **Follow-Up Logic**
   - Auto-snooze follow-up when payment received or maintenance ticket closed.
   - Escalate to manager if 2 notices ignored or tenant replies “Stop”.
   - For legal notices, ensure physical delivery or certified mail handled outside automation but logged here.

## Setup Checklist
- Verify opt-in list; scrub DNC numbers before SMS.
- Configure quiet hours per timezone (no sends before 8 AM or after 8 PM local).
- Load tenant portal link + support contact (phone + email) into template variables.
- Map notice types to compliance requirements (e.g., 3-day notice must include statutory language, may need PDF attachment).

## Outputs
- Message previews for QA (rendered HTML + SMS text)
- CSV of recipients for compliance review
- Delivery summary (sent, delivered, bounced, replied) with next action suggestions
- Ready-to-send docx for statutory notices when automation not permitted

## Quality
- Use plain, calm tone. No threats. Reference lease clauses for fees.
- Double-check currency formatting and due dates.
- Always include payment/support link and opt-out instructions for SMS.
- Track escalation tasks in ClickUp or Notion.
