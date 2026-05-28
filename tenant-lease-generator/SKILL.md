---
name: tenant-lease-generator
description: Produce state-compliant residential leases, renewals, lease-options, and addenda using structured property + tenant data. Use when drafting a new lease package, issuing a renewal, or updating terms after screening.
---

## Scope
This skill turns structured lease data into a polished `.docx` ready for signature. It covers:
- New residential leases (SFR, condo, small multifamily)
- Lease renewals or extensions
- Lease-option / rent-to-own riders
- Month-to-month conversions
- Custom addenda (pet, parking, utilities, HOA rules)

## Assets & References
- Template library: `references/lease-generator/templates/{state}/{lease_type}.docx`
- Clause bank: `references/lease-generator/clauses.md` (pets, smoking, maintenance, HOA)
- Disclosure pack: PDF bundle for lead paint, mold, radon, bedbug, flood, state-specific notices
- Branding kit: `assets/lease-generator/header.docx` with RE Reset colors + logo

## Required Inputs
```
Property
  Address, county, state, HOA info, legal description (if available)
  Rent amount, security deposit, pet deposit, other fees

Parties
  Landlord entity + signatory, property manager contact, tenant names + contact info

Lease Terms
  Start/end dates, renewal options, rent due date, grace period, late fee, payment portal
  Utilities assignments, maintenance responsibilities, access notice requirement
  Insurance requirement, smoking policy, guest limits

Special Cases
  Lease-option price, option consideration, rent credit, exercise deadline
  Furnished vs unfurnished inventory list
  Concession schedule (free rent, prepaid rent, improvement credits)
```

## Workflow
1. **Select Scenario**
   - Identify lease type (new annual, renewal, MTM, lease-option) + state.
   - Pull matching base template. If missing, duplicate the closest state and update legal references.

2. **Load Data**
   - Import JSON or CSV containing tenant + property fields.
   - Validate deposits vs state caps (CA 2x, NY 1x, etc.).
   - Auto-calc pro-rated rent when start date ≠ 1st.

3. **Assemble Document**
   - Replace placeholders inside template with data (use python-docx or docxtpl).
   - Insert clause snippets from clause bank based on flags (pets allowed, lawn care, HVAC filters, HOA fines, short-term rental prohibition, etc.).
   - Add disclosures appendix. Ensure each required notice references the proper statute.

4. **Add Addenda**
   - Pet addendum (animal info, pet rent, damages language).
   - Parking/storage addendum.
   - Move-in inspection acknowledgment (link to move-in/out inspection skill output).
   - Lease-option rider (option price, consideration, credit, default scenarios).

5. **QA Review**
   - Verify state-specific sections: notice period, security deposit return timeline, attorney fee clause.
   - Confirm rent + deposit figures in both numeric and written form.
   - Ensure every tenant and landlord signature block is present with date lines.

6. **Export + Delivery**
   - Save as `Lease-{property-short}-{tenant-last}-{yyyymmdd}.docx` in `content/leases/`.
   - Convert to PDF for DocuSign if needed.
   - Upload to Google Drive → Rspur Team → Clawd Output → `Leases/`.
   - Update CRM/Notion record with link, renewal date, automation reminders.

## Renewal Flow
1. Trigger 90 days before expiration.
2. Pull payment history to determine rent increase (default CPI or $X). Document rationale.
3. Duplicate prior lease data, update rent + term, attach renewal addendum instead of full lease if allowed.
4. Flag tenants for re-screening if required (use tenant-screening-automator skill).

## Lease-Option Notes
- Separate lease and option agreements to keep liabilities clear.
- Option consideration must be non-refundable but creditable at closing.
- Spell out maintenance responsibilities (tenant often covers repairs under $X).
- Add default clause specifying option forfeiture if rent late > X days.

## Compliance Checklist
- Security deposit within legal limit
- Lead-paint disclosure for pre-1978 units (signed by all parties)
- Notice clause matches state minimum (usually 24–48h)
- Domestic violence / military termination rights included where required
- Local ordinances (rent control, crime-free housing) addressed

## Outputs
- Finalized `.docx` + optional `.pdf`
- Summary note with rent, deposit, term, increases, special conditions
- CRM reminders: rent escalations, renewal decision date, option expiry
