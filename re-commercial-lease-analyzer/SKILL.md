---
name: re-commercial-lease-analyzer
description: "Commercial lease analyzer (#86). Parse PDF/Word leases, extract economic terms, options, pass-throughs, exclusives, and risk items for retail/office/industrial assets. Use when reviewing tenant leases or drafting LOI negotiation notes."
---

# Skill: Commercial Lease Analyzer (#86)

## Purpose
Turn raw retail/office/industrial leases into structured data and commentary. Surface base rent schedules, escalations, NNN obligations, option periods, co-tenancy clauses, assignment language, default remedies, and landlord/tenant responsibilities.

## Inputs
- Lease document (PDF, DOCX, or text). If scanned, OCR with `int-nano-pdf` first.
- Tenant info: suite, square footage, asset type, execution date.
- Questions or focus areas (e.g., "flag termination rights" or "summarize go-dark clause").

## Workflow
1. **Document prep**
   - Convert PDF to text via `nano-pdf` or `pdf-co` skill. Preserve headings.
   - Split into logical sections (Definitions, Rent, Common Area, Insurance, Default, Options, Exhibits).

2. **Metadata capture**
   - Tenant name / guarantor
   - Premises (suite, RSF/USF, floor)
   - Lease dates: execution, commencement, rent commencement, lease expiration.
   - Use clause + exclusive/excluded uses.

3. **Economics**
   - Base rent schedule (annual $/SF + monthly rent). Build table with period, start/end, rent, escalation %.
   - CAM/NNN: who pays, cap on controllables, audit rights.
   - Percentage rent? Document breakpoint formula.
   - TI allowance + delivery condition (white box, turnkey, as-is).

4. **Operating covenants**
   - Co-tenancy and go-dark rights (anchor definitions, remedies like reduced rent or termination).
   - Operating hours, continuous operation requirements.
   - Assignment/sublet: consent standard (reasonable / sole discretion) and recapture provisions.
   - Exclusives granted to tenant; conflicts with other tenants.

5. **Maintenance & capital**
   - Landlord vs tenant responsibility for roof, structure, MEP, storefront, parking.
   - CapEx pass-through allowances (e.g., amortized over remaining term).

6. **Risk / legal**
   - Default & cure periods (monetary vs non-monetary).
   - Remedies (lockout, termination, damages).
   - Termination rights (casualty, condemnation, kick-out, co-tenancy failure).
   - Personal guaranty terms (good-guy, burn-off milestones).

7. **Options**
   - Renewal options (term, notice window, rent (FMV / CPI / fixed bump)).
   - Expansion / ROFO / ROFR rights.
   - Termination / contraction rights.

8. **Output package**
   - Lease abstract summary page (see template below).
   - Detailed commentary with red/yellow/green risk coding.
   - Action items for negotiations (e.g., "Negotiate management fee cap at 5% of gross"), referencing section numbers.

## Lease Abstract Template
```
LEASE ABSTRACT — [Tenant @ Property]
Suite / RSF: ____ / ____    Asset Type: Retail / Office / Industrial
Commencement: __ / __ / ____   Expiration: __ / __ / ____   Term: __ years
Guarantor: __________

ECONOMICS
- Base Rent Schedule:
  Year 1-5  $__/SF ($__/mo)
  Year 6-10 ...
- Escalations: ___% annual / CPI (cap ___%)
- NNN/CAM: Tenant pays 100% of pro rata share; controllable cap 5%/yr
- TI / LL Work: $__/SF allowance, delivery condition ______

COVENANTS & RIGHTS
- Use: ______
- Exclusive: ______
- Co-tenancy: ______ (remedy ______)
- Go-Dark: Allowed? Y/N (describe)
- Assignment / Sublet: ______
- Options: Renewal (2 × 5 yrs) @ FMV (floor 103% of last rent)

RISKS / NOTES
1. ______
2. ______
ACTION ITEMS
- ______
```

## Tools & Tips
- Use regex/LLM extraction for rent tables; verify math manually.
- When multiple exhibits exist, prioritize Lease Summary > Exhibit B (Work Letter) > Exhibit C (Rules) unless focus requests say otherwise.
- If the lease references an estoppel template, list required representations.

## Integrations
- Feed summarized economics into **re-multifamily-underwriting** or **re-cash-flow-projection** when analyzing mixed-use assets.
- Send risk flags to ClickUp/Notion deal tasks for attorney follow-up.
- Attach abstract to CRM record for the tenant.

## QA Checklist
- Rent schedule totals equal stated annual base rent.
- Notice windows captured with calendar reminders (renewal, kick-out, ROFR).
- Confirm whether percentage rent or radius restrictions exist; flag if missing.
- Spell out any uncapped operating cost categories or unusual indemnities.
