---
name: move-in-out-inspection
description: Generate digital move-in and move-out inspection reports with photo proof, condition scoring, damages, and deposit recommendations. Use when onboarding a new tenant, performing interim inspections, or reconciling deposits at move-out.
---

## Deliverables
- Room-by-room checklist (mobile-friendly form or PDF)
- Photo/video archive organized by room + fixture
- Condition delta summary (move-out vs move-in)
- Damage cost worksheet + deposit disposition letter template

## Prep
1. Load property baseline data: room list, materials, appliance serials, paint color, flooring type.
2. Store templates in `references/inspections/checklists/` (move-in, move-out, furnished vs unfurnished).
3. Ensure cloud photo folder naming standard: `inspections/{property}/{yyyy-mm-dd}-{move-in|move-out}/`
4. Equip inspector with phone or tablet app (Jotform, Happy Inspector, custom Notion form) configured with required fields.

## Inputs
```
Property ID, unit address, tenant names, lease dates
Inspector name, date/time, weather (for exterior issues)
Room matrix: [Room Name, Surfaces to check, Fixtures]
Security deposit amount, itemized allowances (pets, furnishings)
```

## Workflow
1. **Schedule & Notify**
   - Send tenant notice (48h) for move-out inspections. Provide checklist so tenant can self-prep.
   - Confirm utilities on during inspection.

2. **Capture Move-In Condition**
   - Walk each room clockwise. For each surface/fixture record: condition (Excellent/Good/Fair/Poor), notes, required repairs, photo.
   - Mark meter readings, smoke/CO detector status, key/fob inventory.
   - Tenant signs acknowledgment (digital signature) at end.

3. **Move-Out Inspection**
   - Repeat same route to ensure apples-to-apples comparison.
   - Note cleaning status, damages, unauthorized alterations, missing items.
   - Collect keys, remotes, fobs. Document return condition.

4. **Compare + Score**
   - Create comparison sheet linking move-in vs move-out scores.
   - Auto-classify issues: normal wear vs tenant damage (use HUD/industry guide).
   - Estimate cost using pricing table (paint touch-up, carpet cleaning, appliance repair). Link invoices when available.

5. **Deposit Disposition**
   - Summarize charges: unpaid rent, damages, cleaning, other fees.
   - Subtract from deposit, calculate refund. Include statutory interest where required.
   - Generate letter template with itemization and mailing deadline (state law: 14–45 days).

6. **Storage & Sharing**
   - Store report + photos in Drive folder.
   - Share summary with tenant (PDF) and owner (detailed doc + cost table).
   - Sync damages into maintenance ticketing if repairs needed.

## Tools
- Image compression script to keep reports under email limits
- QR codes at property to restart form per room if disconnected
- Optional: 360 camera for walkthroughs

## Quality Checklist
- Every room photographed with wide + detail shots
- Condition scale applied consistently
- Date/time stamps visible on media
- Tenant signature captured
- Deposit letter references statute and delivery method (certified mail/email)
