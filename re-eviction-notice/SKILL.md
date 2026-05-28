# Eviction Notice Generator — Skill #39

Create state-compliant eviction notices (pay or quit, cure or quit, unconditional quit) with proper legal language and timelines.

## Description
Generate legally structured eviction notices for landlords dealing with non-paying or non-compliant tenants. Produces the correct notice type for the situation, with accurate state-specific cure periods, service requirements, and language that holds up in court.

> ⚠️ **Important:** Eviction law is highly state-specific and procedurally strict. Errors in notice language or service can restart the eviction clock. This generator produces a professional starting document — confirm state-specific requirements or use an RE attorney for contested evictions.

## Trigger Phrases
- "eviction notice for [tenant]"
- "3-day notice to pay or quit"
- "pay or quit notice"
- "notice to cure"
- "notice to vacate"
- "evict my tenant"
- "30-day notice"
- "generate eviction notice"

## Notice Types

### Type 1 — Pay or Quit Notice
**When to use:** Tenant has not paid rent. This is the first step in the eviction process for non-payment.
**What it says:** Pay the full amount owed within [X] days OR vacate the property.
**Cure period:** Varies by state (3 days CA, TX, FL; 5 days IL; 10 days WA; 14 days NY).

### Type 2 — Cure or Quit Notice
**When to use:** Tenant violated a lease term (unauthorized pet, unauthorized occupant, smoking, property damage, etc.) but the violation is "curable."
**What it says:** Fix the violation within [X] days OR vacate.
**Cure period:** Varies by state, typically 3–30 days depending on violation type.

### Type 3 — Unconditional Quit Notice
**When to use:** Serious or repeated violations where no cure is offered. Tenant must leave, period.
**Common triggers:**
- Repeated non-payment (2+ times in 12 months in most states)
- Illegal activity on the premises (drug manufacturing, violent crime)
- Serious property damage
- Second same violation after first cure
**Timeline:** Typically 3–30 days. Some states require 30-day notice minimum even for egregious violations.

### Type 4 — 30/60-Day Notice to Vacate (No-Cause)
**When to use:** Landlord wants to end a month-to-month tenancy for any reason (selling property, moving in, unit renovation).
**What it says:** Your tenancy ends in [30/60] days. No cause required.
**Timeline:** 30 days for tenants <1 year; 60 days for tenants >1 year (California, Oregon). Other states vary.
**Note:** Cannot use during fixed-term lease. Just cause eviction required in many rent-control jurisdictions.

### Type 5 — Notice to Vacate After Lease Expiration (Holdover)
**When to use:** Lease ended but tenant refuses to leave.
**What it says:** Your lease has expired. You are now a holdover tenant. Vacate within [X] days.
**Timeline:** Typically 3–30 days depending on state.

## Required Inputs

```
State: [required — determines all timelines and legal language]
Notice Type: pay-or-quit / cure-or-quit / unconditional-quit / no-cause / holdover

— Property —
Property Address (full):
Unit # (if applicable):

— Parties —
Landlord Name / Entity:
Landlord Address (for service return):
Tenant Name(s): [all tenants on lease]
Co-Signers (if applicable):

— For Pay or Quit —
Rent Amount Owed: $[total past due]
Months Unpaid: [list months]
Late Fees Owed: $[amount, if applicable and allowed in state]
Total Amount to Pay: $
Where to Pay: [address or instructions]
Pay-By Deadline: [automatically calculated from state cure period]

— For Cure or Quit —
Lease Violation Description: [specific violation, date first observed]
Required Corrective Action: [what tenant must do to cure]
Cure Deadline: [automatically calculated from state cure period]

— For Unconditional Quit —
Reason for Unconditional Quit: [specific reason — must be legally valid]
Prior Notices Served (if repeat violation): [date of prior notice]
Vacate Deadline: [date]

— For No-Cause / Holdover —
Tenancy End Date: [when they must be out]
Original Lease Expiration: [date]
Reason (optional): [selling / owner move-in / renovation / none required]

— Service Method —
How will you serve this notice? in-person / certified-mail / posted-on-door / all-of-the-above
```

## State-Specific Cure Periods Reference

| State | Pay or Quit | Cure or Quit | No-Cause MTM |
|-------|------------|--------------|--------------|
| Texas | 3 days | 3 days | 30 days |
| California | 3 days | 3 days | 30/60 days |
| Florida | 3 days | 7 days | 15 days |
| New York | 14 days | 10 days | 30 days |
| Colorado | 10 days | 10 days | 21 days |
| Arizona | 5 days | 10 days | 30 days |
| Nevada | 7 days | 5 days | 30 days |
| Washington | 14 days | 10 days | 20 days |
| Illinois | 5 days | 10 days | 30 days |
| Ohio | 3 days | 3 days | 30 days |
| Georgia | immediate (3-day "demand") | — | 60 days |

> **Always verify current state law.** These figures are representative and may have changed. Rent control jurisdictions (LA, SF, NYC, Portland, etc.) often have additional requirements.

## Notice Language Templates

### Pay or Quit — Standard
```
NOTICE TO PAY RENT OR QUIT

Date: [Date]
To: [Tenant Name(s)]
Property: [Address, Unit, City, State, Zip]

You are hereby notified that you are in default under your rental agreement for failure to pay rent.

AMOUNT DUE:
  Rent: $[Amount] for [Month(s)]
  Late Fees: $[Amount]
  TOTAL DUE: $[Total]

You are required to PAY the full amount of $[Total] within [X] days of this notice, OR vacate and surrender the property.

Payment must be made to:
[Landlord Name / Management Company]
[Address or payment method]

If you fail to pay the full amount or vacate within the time required, your landlord will begin legal proceedings to recover possession of the property, which may result in a judgment against you for unpaid rent, costs, and attorney's fees.

[Landlord Signature]
[Landlord Name / Entity]
[Date]
```

### Cure or Quit — Standard
```
NOTICE TO CURE OR QUIT

Date: [Date]
To: [Tenant Name(s)]
Property: [Address]

You are in violation of your lease agreement dated [Lease Date] as follows:

VIOLATION: [Specific description of violation, with date first observed]

REQUIRED CORRECTIVE ACTION: [Specific action tenant must take]

You are required to CURE the above violation within [X] days of this notice, OR vacate the property.

If you fail to cure the violation or vacate within the time required, legal eviction proceedings will commence.

[Landlord Signature / Name / Date]
```

### Unconditional Quit — Standard
```
NOTICE TO QUIT

Date: [Date]
To: [Tenant Name(s)]
Property: [Address]

You are hereby notified to vacate and surrender the above property within [X] days of the date of this notice.

REASON: [Specific reason — repeated non-payment / illegal activity / serious property damage / second same violation after prior notice dated (date)]

No opportunity to cure is provided. You must vacate by [Date].

Failure to vacate will result in eviction proceedings and may result in a judgment for unpaid rent, damages, and costs.

[Landlord Signature / Name / Date]
```

## Service Instructions

Include with every notice:
```
SERVICE OF NOTICE

This notice should be served by one or more of the following methods:
1. Personal delivery to tenant (preferred — have witness present)
2. Leaving with person of suitable age at property + mailing copy
3. Posting on front door + mailing copy (if 1 & 2 not possible)
4. Certified mail return receipt

DOCUMENT YOUR SERVICE:
- Record date, time, method, and who served
- Photograph posted notice
- Keep certified mail receipt
- This proof is required in court
```

## Steps

1. Confirm state and notice type
2. Collect all required inputs
3. Calculate exact cure period deadline based on state law
4. Select and populate appropriate template
5. Include service instructions page
6. Flag any state-specific language requirements or additional disclosures
7. Generate `.docx` file: `Eviction-Notice-[TenantName]-[Address]-[Date].docx`
8. Upload to Drive → Rspur Team → Clawd Output
9. Return Drive link + reminder to document service

## Important Reminders (Always Include in Output)
- Serve notice immediately — eviction clock does not start until notice is served
- Document the exact date and method of service
- Keep a copy with proof of service for court
- Do NOT accept partial payment after notice is served (waives notice in many states — consult attorney)
- Do NOT change locks, remove doors, or cut utilities — illegal self-help eviction

## Related Skills
- `lease-generator` — Skill #38 (the lease being enforced)
- `compliance-audit` — Check lease for enforceability before proceeding
- `closing-checklist` — Skill #28 (if eviction leads to property disposition)
