---
name: tenant-screening-automator
description: Run full-funnel rental applicant screening with credit, background, income, landlord/employer references, fraud checks, scoring, and adverse action logging. Use when evaluating a new applicant, refreshing an expiring screening, or documenting approval/denial rationale.
---

## Purpose
Arm the property team with a repeatable, FCRA-compliant workflow for vetting rental applicants. The skill aggregates all third-party data (credit, eviction, criminal, income, bank history) and converts it into a decision package with clear go/no-go guidance and ready-to-send adverse action letters.

## Prerequisites
- Applicant intake form submitted (full name, DOB, SSN/ITIN, contact info, consent checkbox)
- Property record with target rent, deposit, HOA or community rules
- Access to screening vendors (e.g., TransUnion SmartMove, Rentscreener, Checkr Housing, Plaid Income, Argyle, Pinwheel, Truework)
- Templates folder: `references/tenant-screening/templates/` containing intake form, landlord reference script, employer verification script, adverse action letter (HTML + docx)
- Data store (Notion DB `Applicant Screenings` or Supabase table) with fields: applicant_id, property_id, status, rent_to_income, dti, credit_score, red_flags, documents[]

## Required Inputs
```
Applicant
  - Legal name, DOB, SSN/ITIN, phone, email
  - Current address + residency duration
  - Employment details (employer, title, start date, income cadence)
  - Consent + signature timestamp

Property
  - Unit address, monthly rent, security deposit, lease start target
  - Occupancy limits, pet policy, income multiple (default 3x rent), minimum credit score

Documents
  - Government ID front/back
  - Last 2 pay stubs or bank statements
  - W-2 / 1099 / offer letter (if applicable)
  - Landlord contact info for reference check
```

## Workflow
1. **Intake & Identity**
   - Validate all required fields are present. Reject submission if ID or consent missing.
   - Run ID verification (Stripe Identity / Persona). Store pass/fail + report.
   - Flag mismatches (name vs ID, DOB variance >1 year, SSN length != 9).

2. **Credit + Background Pull**
   - Submit applicant to credit vendor. Request: credit score, tradeline summary, eviction records, criminal records, OFAC.
   - Normalize output into `references/tenant-screening/schema.json` field order.
   - Capture adverse items: score < threshold, open bankruptcies, evictions <3 yrs, violent felonies.

3. **Income Verification**
   - Preferred: connect payroll/bank via Plaid/Argyle. Alternate: upload docs.
   - Compute Gross Monthly Income (GMI) = average of last 2 verified pay periods * cadence multiplier.
   - Calculate Rent-to-Income = Rent / GMI. Flag if > target multiplier.
   - Calculate Debt-to-Income (if tradelines available) = (monthly debt + rent) / GMI.

4. **Reference Checks**
   - Use `references/.../landlord-reference-script.md` and log answers.
   - Verify no balances owed, property condition, notice compliance.
   - Employer verification: confirm job title, start date, salary, employment status.

5. **Fraud & Consistency Review**
   - Compare stated address/employer vs credit file.
   - Run email/phone fraud check (e.g., Ekata, Experian Precise ID) if available.
   - Ensure documents are untampered (PDF metadata, image EXIF).

6. **Scoring + Recommendation**
   - Base score (0–100) formula:
     - Credit score bucket (max 35 pts)
     - Rent-to-income (max 25)
     - DTI (max 10)
     - Housing history (max 15)
     - Employment stability (max 10)
     - Fraud risk (max 5)
   - Define bands: ≥80 Approve, 65–79 Conditional (higher deposit/co-signer), <65 Decline.
   - Document conditions (pet deposit, prepaid rent, guarantor) when applicable.

7. **Package Output**
   - Generate summary markdown or docx with sections: Applicant Snapshot, Scorecard, Income Math, References, Red Flags, Recommendation.
   - Store vendor PDFs under `artifacts/tenant-screening/<applicant-id>/`.
   - Update Notion/Supabase record with status, score, reviewer initials, date.

8. **Compliance**
   - If denying or adding conditions, populate adverse action letter template. Include specific reasons (e.g., “Credit score below 600”, “Rent-to-income exceeds 40%”).
   - Log delivery method + timestamp (email with read receipt or USPS).
   - Retain screening files for 5 years; restrict access to leasing staff.

## Outputs
- `reports/tenant-screening/{last-name}-{property}-{yyyymmdd}.md` (or docx) with full decision audit trail
- Zip bundle of supporting docs + vendor PDFs
- Updated Applicant Screenings DB entry with structured metrics
- Optional: JSON payload for CRM automation (approved, conditional, denied)

## Quality Checklist
- All required documents present and legible
- Calculations checked (rent/income, DTI)
- Reference call notes stored with timestamp
- Adverse action letter generated when applicable
- PII stored only in encrypted repos (no Slack/Telegram uploads)

## Extensions
- Hook to GoHighLevel or HubSpot sequences for automated approval/denial emails
- Push approved applicant data directly into lease generator skill inputs
- Schedule re-screenings for renewals 60 days before lease expiration
