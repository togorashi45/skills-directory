# Tenant Screener — Skill #79

## Description
Screen rental applicants against consistent criteria. Review applications, flag risks, generate adverse action letters, and produce a clear pass/fail recommendation. Protects against fair housing violations by applying the same criteria to every applicant.

## When to Use
- Evaluating a rental application before approving a lease
- Comparing multiple applicants for one unit
- Generating adverse action letters for declined applicants
- Setting or documenting screening criteria for a property

## Inputs
- Applicant name, income (monthly gross), employer
- Credit score (or full credit report)
- Rental history (previous landlords, length of tenancy, any evictions)
- Background check results
- Number of occupants
- Property monthly rent
- State / jurisdiction (affects adverse action requirements)

## Outputs
- Pass / Conditional / Fail recommendation with rationale
- Line-by-line criteria scorecard
- Adverse action letter (if declined) — FCRA-compliant
- Notes for the file

## Screening Criteria (Defaults — adjust per property)
| Criterion | Minimum Standard |
|---|---|
| Income | 3x monthly rent (gross) |
| Credit Score | 620+ preferred; 580–619 conditional |
| Eviction History | None in past 5 years |
| Criminal Background | Case-by-case (follow local fair housing law) |
| Rental History | 2+ positive landlord references preferred |
| Employment | Verified 6+ months at current job (or equivalent income documentation) |

## Steps

1. **Collect application.** Confirm all fields are complete (name, income, employer, SSN/DOB for credit pull, rental history).

2. **Run income check.**
   - Calculate: Monthly gross income ÷ monthly rent = income ratio
   - Must be ≥ 3.0 to pass
   - Self-employed: use 2 years of tax returns or bank statements

3. **Run credit check.**
   - Pull full credit report (TransUnion, Equifax, or Experian via screening service)
   - Note: score, open collections, recent lates, debt-to-income indicators

4. **Run background check.**
   - Evictions: HireRight, RentSpree, or NRSS
   - Criminal: follow local fair housing rules — blanket criminal bans are illegal in many jurisdictions

5. **Verify rental history.**
   - Call previous 2 landlords
   - Ask: Did they pay on time? Give proper notice? Any damage beyond normal wear? Would you rent to them again?

6. **Score applicant** using the criteria table above.

7. **Make recommendation.**
   - PASS: all criteria met
   - CONDITIONAL: one minor flag (low credit but strong income; short rental history for young applicant). Offer with conditions (larger deposit, co-signer).
   - FAIL: income below 3x, eviction in past 5 years, significant derogatory items

8. **Generate adverse action letter** if declined (required by FCRA within 3 days of decision when credit report used).

## Example Prompts

**Quick screen:**
> "Screen this applicant: Jane Smith, $4,500/mo gross income, 685 credit score, no evictions, 3 years with previous landlord. Rent is $1,400/mo."

**Full review with concerns:**
> "Applicant: Tom Garcia, $3,800/mo income, 591 credit score, one eviction from 2019, currently employed 4 months. Rent is $1,200/mo. Should I approve, conditionally approve, or decline?"

**Adverse action letter:**
> "Generate an FCRA-compliant adverse action letter for Mark Thompson, declined based on credit report showing eviction and collections. Property: 4521 Oak St, Dallas TX. Screening agency: TransUnion SmartMove."

## Scripts

### Screening Checklist (Reference)

**Application Review:**
- [ ] Full legal name and date of birth
- [ ] Social Security Number (for credit/background)
- [ ] Current address and landlord contact
- [ ] Previous address (2 years minimum)
- [ ] Employer name, title, start date, income
- [ ] Signed authorization for credit/background check

**Landlord Reference Questions:**
1. How long did they rent from you?
2. Did they pay rent on time, every month?
3. Did they give proper written notice before moving out?
4. Were there any lease violations or complaints?
5. Did they leave the property in good condition?
6. Would you rent to them again?

**Income Verification — Self-Employed:**
- 2 most recent federal tax returns (Form 1040)
- 3 months of bank statements
- Profit/loss statement (if available)

### Adverse Action Letter Template

```
[Date]

[Applicant Full Name]
[Applicant Address]

Re: Rental Application — [Property Address]

Dear [Name],

Thank you for applying to rent the property at [Property Address].

After careful review, we are unable to approve your application. This decision was based in whole or in part on information obtained from a consumer reporting agency:

[Agency Name]
[Agency Address]
[Agency Phone]

The consumer reporting agency did not make this decision and cannot explain why it was made. You have the right to obtain a free copy of your consumer report from the agency within 60 days and to dispute inaccurate or incomplete information.

You may also contact the Consumer Financial Protection Bureau at www.consumerfinance.gov or 1-855-411-2372.

Sincerely,
[Landlord/Property Manager Name]
[Contact Information]
```

## Notes
- Never deviate from criteria based on protected class characteristics (race, color, religion, sex, national origin, familial status, disability — plus local additions like source of income, marital status)
- Document every decision with the criteria scorecard in the applicant's file
- Keep records for 3 years minimum
- Run the same criteria on every applicant for the same property — consistency is your fair housing defense
