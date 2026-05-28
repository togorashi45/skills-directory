# Tenant Onboarding Automation — Skill #143

## Description
Automate the post-lease-signing onboarding sequence so new tenants get everything they need before Day 1. Triggered when a lease is signed, this skill generates a structured welcome email series covering utility setup, HOA rules, emergency contacts, maintenance request procedures, and payment instructions. The goal is zero confusion on move-in day and fewer "how do I..." calls in the first 30 days.

## When to Use
- Lease has been signed, move-in date is set
- New tenant needs onboarding materials sent
- Streamlining property management intake
- Reducing first-month support calls
- Creating a professional first impression

## Inputs
- Tenant name(s)
- Property address
- Move-in date
- Monthly rent amount and due date
- Late fee amount and grace period
- Payment portal URL or mailing address
- Utility providers for the area (electric, gas, water, internet)
- HOA name and rules doc (if applicable)
- Emergency maintenance contact (phone/email)
- Property manager contact info
- Any property-specific quirks (trash day, parking rules, key fob info, etc.)
- State

## Outputs
- Email 1 — Welcome + What to Expect (sent at lease signing)
- Email 2 — Utility Setup Checklist (sent 7 days before move-in)
- Email 3 — Move-In Day Briefing (sent 2 days before move-in)
- Email 4 — First Week Check-In (sent 7 days after move-in)
- Move-in checklist document (room-by-room condition walkthrough)
- Maintenance request instructions sheet

## Email Sequence

### Email 1 — Welcome (Sent: Lease Signing Day)
```
Subject: Welcome to [PROPERTY ADDRESS] — Here's Everything You Need

Hi [TENANT NAME],

Welcome to your new home at [ADDRESS]. We're glad to have you.

Here are the key dates and contacts to have on hand:

Move-In Date: [DATE]
Monthly Rent: $[AMOUNT] due on the [DAY] of each month
Grace Period: [X] days | Late Fee: $[AMOUNT]
Pay Online: [PAYMENT PORTAL URL]
Emergency Line: [CONTACT]

Over the next few days, I'll send you a utility setup checklist and a move-in briefing. 
If anything comes up in the meantime, reply to this email or call [PM CONTACT].

Talk soon,
[PM NAME]
```

### Email 2 — Utility Setup Checklist (Sent: 7 Days Before Move-In)
```
Subject: Action Required — Set Up Your Utilities Before [MOVE-IN DATE]

Hi [TENANT NAME],

Move-in is one week out. Here's what to set up before [DATE] so everything's ready Day 1:

UTILITIES TO SET UP:
□ Electric: [PROVIDER] | [PHONE / URL] — transfer service to your name by [DATE]
□ Gas: [PROVIDER] | [PHONE / URL]
□ Water: [Note if included or tenant responsibility]
□ Internet: [RECOMMENDED PROVIDER] | [URL]

WHAT'S INCLUDED IN RENT:
[List any utilities already covered — water, trash, etc.]

HOA INFO: [If applicable — name, portal, rules doc attached]

Set these up now to avoid any lapse in service on move-in day.

[PM NAME]
```

### Email 3 — Move-In Day Briefing (Sent: 2 Days Before Move-In)
```
Subject: Your Move-In Briefing — Keys, Parking, and What to Expect

Hi [TENANT NAME],

Two days out. Here's what to know for move-in day:

KEY PICKUP: [Instructions — lockbox code, meeting time, office pickup, etc.]

PARKING: [Assigned spot number, guest parking rules]

TRASH: [Pickup day and location]

COMMUNITY RULES: [Brief HOA/building rules — noise, pets, common areas]

MOVE-IN INSPECTION: Please walk through the property using the attached checklist 
within 72 hours and return it. This protects your deposit.

MAINTENANCE REQUESTS: Submit all requests via [PORTAL/EMAIL/APP].
Emergency issues (no heat, flooding, security): Call [EMERGENCY LINE] 24/7.

Excited to have you. See you [DATE].

[PM NAME]
```

### Email 4 — First Week Check-In (Sent: 7 Days After Move-In)
```
Subject: How's Everything Going at [ADDRESS]?

Hi [TENANT NAME],

You've been in the property for a week — just checking in.

A few things:

1. INSPECTION FORM: If you haven't returned the move-in condition checklist, please do 
   so at your earliest convenience. Reply to this email or drop it off at [LOCATION].

2. PORTAL ACCESS: Make sure you can log in to [PAYMENT PORTAL]. Your first payment 
   of $[AMOUNT] is due on [DATE].

3. ANY ISSUES? If anything needs attention — a dripping faucet, a door that sticks, 
   anything at all — submit a maintenance request via [PORTAL] now. Small things are 
   easy to fix early.

4. EMERGENCY CONTACTS (save these):
   - Property Manager: [NAME] | [PHONE]
   - Emergency Line: [PHONE] (24/7 for urgent issues)

We want your experience here to be great. Don't hesitate to reach out.

[PM NAME]
```

## Move-In Checklist Template

```
MOVE-IN CONDITION CHECKLIST
Property: [ADDRESS] | Tenant: [NAME] | Date: [DATE]

Rate each item: Excellent / Good / Fair / Damaged / Missing

ENTRY/FOYER
□ Front door and lock: ___
□ Flooring: ___
□ Walls/paint: ___
□ Light fixtures: ___

LIVING ROOM
□ Flooring: ___ | Walls: ___ | Windows/blinds: ___ | Light fixtures: ___

KITCHEN
□ Flooring: ___ | Walls: ___ | Countertops: ___
□ Cabinets: ___ | Sink and faucet: ___ | Dishwasher: ___
□ Stove/range: ___ | Refrigerator: ___ | Microwave: ___

BATHROOM(S)
□ Toilet: ___ | Sink: ___ | Tub/shower: ___
□ Flooring: ___ | Walls/tile: ___ | Exhaust fan: ___

BEDROOM(S) — Repeat per bedroom
□ Flooring: ___ | Walls: ___ | Windows/blinds: ___
□ Closet: ___ | Light fixtures: ___

GENERAL
□ HVAC / thermostat: ___ | Smoke detectors: ___ | CO detectors: ___
□ Garage door: ___ | Exterior/yard: ___

NOTES / DAMAGE DESCRIPTIONS:
_________________________________________________
_________________________________________________

Tenant Signature: _________________ Date: _________
PM Signature: _____________________ Date: _________
```

## Customization Notes
- For single-family vs. multifamily: adjust Email 3 for parking, HOA, and key pickup
- For Section 8 / HCV tenants: include inspection schedule and HAP payment notes
- For furnished units: add appliance inventory to move-in checklist
- Email cadence can be condensed to 2-3 emails for shorter lead times
- GHL/CRM users: load this as a drip campaign triggered on "Lease Signed" tag

## Integration Notes
- Can be loaded into GHL as an email automation workflow
- Payment portal links: Buildium, AppFolio, PayRent, Venmo, Zelle — swap per setup
- Move-in checklist: send as PDF attachment or Google Form link
- Track checklist return status in CRM / property management software

## Related Skills
- #84 Lease Renewal Automation
- #142 Move-In / Move-Out Documentation AI
- #140 Tenant Communication Hub
- #145 Rent Late Reminder Escalation System
- `skills/lease-renewal/SKILL.md`
- `skills/move-in-out-inspection/SKILL.md`
- `skills/tenant-communication-bot/SKILL.md`
