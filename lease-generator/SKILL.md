# Lease Agreement Generator — Skill #80

## Description
Generate state-compliant residential lease agreements with standard and custom clauses. Covers month-to-month and fixed-term leases. Calculates rent, deposits, and late fees based on state law. Includes a clause library for common addenda.

## When to Use
- Creating a new lease for a residential tenant
- Adding custom clauses (pets, short-term rental rules, HOA addendum)
- Calculating legally compliant security deposit limits and late fees
- Generating lease addenda (lead paint disclosure, mold, utilities, etc.)

## Inputs
- Landlord name and entity (if LLC)
- Tenant name(s)
- Property address and unit number (if applicable)
- Lease start date and end date (or month-to-month)
- Monthly rent amount
- Security deposit amount
- Late fee amount and grace period
- Pet policy (yes/no, deposit, monthly fee)
- Utilities responsibility (landlord vs. tenant, which ones)
- State
- Any custom clauses or special terms

## Outputs
- Complete lease agreement draft (plain text or formatted)
- Deposit and late fee compliance check for the state
- List of required disclosures for the state
- Optional addenda

## Lease Structure (Standard)

1. **Parties** — Landlord and tenant full legal names
2. **Property** — Address, unit, parking
3. **Term** — Start/end date or month-to-month
4. **Rent** — Amount, due date, grace period, late fee, payment method
5. **Security Deposit** — Amount, return timeline, deduction rules
6. **Utilities** — Who pays what
7. **Occupants** — Listed tenants only; guests policy
8. **Pets** — Policy, deposit, monthly pet rent
9. **Maintenance** — Tenant responsibilities vs. landlord
10. **Entry** — Notice requirements (typically 24-48 hours)
11. **Default/Termination** — Notice to vacate, cure period, eviction
12. **Rules and Regulations** — Noise, trash, smoking, alterations
13. **Required Disclosures** — Lead paint, mold, bed bugs, etc. (state-specific)
14. **Signatures** — All adult tenants + landlord

## Key State Rules Reference

| State | Security Deposit Cap | Late Fee | Grace Period | Notice to Enter |
|---|---|---|---|---|
| Texas | None | $50 or 12% weekly | None required | Reasonable (24h custom) |
| California | 2 months (unfurnished) | 5–10% reasonable | 3 days | 24 hours |
| Florida | None | Set by lease | 3–5 days | 12 hours |
| Colorado | 2 months | $50 or 5% | 7 days | 24 hours |
| Arizona | 1.5 months | 5% or $10 | 5 days | 2 days |
| Georgia | None | Set by lease | None required | 24 hours |

> Note: Always verify current state statutes before using. Laws change.

## Example Prompts

**Standard lease:**
> "Generate a 12-month residential lease for 4521 Oak St, Dallas TX 75201. Landlord: Jake McKinney LLC. Tenant: Maria Gonzalez. Rent: $1,450/mo due on the 1st, $50 late fee after 5-day grace. Security deposit: $1,450. No pets. Tenant pays electricity and cable; landlord pays water and trash."

**Month-to-month with pets:**
> "Month-to-month lease for 8822 Pine Ave Unit 3, Denver CO 80203. Landlord: Spur Holdings LLC. Tenant: David and Sarah Kim. Rent $1,800/mo, $100 late fee after 7-day grace. $500 pet deposit, $50/mo pet rent, one dog under 50 lbs allowed."

**Clause only:**
> "Write a short-term rental prohibition clause for a Texas lease."

## Clause Library

### Standard Clauses

**Lease-to-Own Option:**
> Tenant shall have the option to purchase the Property at a price of $[PRICE] if exercised in writing no later than [DATE]. This option is personal to Tenant and may not be assigned. Option consideration of $[AMOUNT] shall be paid on the Effective Date and applied to the purchase price if option is exercised.

**HOA Rules Addendum:**
> Tenant acknowledges receipt of the HOA Rules and Regulations attached hereto as Exhibit A. Tenant agrees to comply with all current and future HOA rules. Landlord will provide written notice of rule changes within [X] days of receipt. Tenant is responsible for any fines levied by the HOA resulting from Tenant's violation of HOA rules.

**Utilities Cap:**
> If utility bills exceed $[AMOUNT] per month, Tenant agrees to pay the overage directly to Landlord within 5 days of written notice.

**Move-In Condition Acknowledgment:**
> Tenant has inspected the Property and acknowledges it is in satisfactory condition except as noted on the Move-In Inspection Checklist signed by both parties. Tenant accepts responsibility for any damage beyond normal wear and tear occurring during the tenancy.

**Early Termination:**
> Tenant may terminate this Lease early upon [60] days written notice to Landlord, provided: (a) Tenant has occupied the unit for at least [6] months, and (b) Tenant pays an early termination fee equal to [2] months' rent.

### Required Disclosures (Common)

**Lead Paint (Pre-1978 Homes — Federal Requirement):**
> "Housing built before 1978 may contain lead-based paint. Lead from paint, paint chips, and dust can pose health hazards if not managed properly..." [Attach EPA-approved disclosure form and pamphlet]

**Mold Disclosure (Required: CA, TX, others):**
> "Landlord discloses that [no mold / the following mold conditions exist: ____] at the property as of the commencement date. Tenant agrees to notify Landlord immediately of any moisture intrusion, leaks, or visible mold."

**Bed Bug Disclosure (Required: many states):**
> "Landlord discloses that, to the best of Landlord's knowledge, the Property [has/has not] had a bed bug infestation in the past [1] year. If any prior infestation: [describe treatment]."

## Scripts

### Rent and Deposit Calculator

```
Monthly Rent: $[RENT]
Security Deposit: $[DEPOSIT] (should be ≤ state cap)
Pet Deposit: $[PET_DEPOSIT] (one-time, refundable)
Monthly Pet Rent: $[PET_RENT]

Late Fee: $[LATE_FEE] (due after [X]-day grace period)

Move-In Total = First Month Rent + Security Deposit + Pet Deposit
= $[RENT] + $[DEPOSIT] + $[PET_DEPOSIT]
= $[TOTAL]
```

### Lease Checklist Before Signing
- [ ] All adult occupants (18+) named as tenants and signing
- [ ] Required state disclosures attached (lead paint, mold, bed bugs)
- [ ] Move-In Inspection Checklist signed before or at move-in
- [ ] Copy of lease delivered to tenant
- [ ] Landlord-tenant law pamphlet provided (required in some states)
- [ ] Keys and parking passes documented
- [ ] Contact info for maintenance emergencies

## Notes
- This skill produces drafts. Have a local real estate attorney review before use, especially for first-time landlords or unusual situations.
- LLC landlords should sign as "Jake McKinney, as Manager of [LLC Name], LLC"
- Security deposits must be held in a separate account in some states (CA, NY) — confirm locally
- Month-to-month leases in most states require 30-day notice to terminate (60 days in CA for tenancies over 1 year)
