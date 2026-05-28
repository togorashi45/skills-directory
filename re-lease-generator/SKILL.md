# Lease Generator — Skill #38

Draft residential or commercial leases using state-specific templates, property details, and tenant information.

## Description
Generate complete, legally structured lease agreements for residential rentals, commercial properties, and lease-option arrangements. Handles single-family, small multifamily, and commercial leases. Outputs a formatted `.docx` ready for landlord signature and tenant execution.

## Trigger Phrases
- "generate a lease"
- "write a lease agreement"
- "draft a rental agreement for [address]"
- "lease for [tenant name]"
- "residential lease, [state]"
- "commercial lease agreement"
- "lease-option agreement"
- "lease renewal"

## Lease Types

### Type 1 — Residential Lease Agreement
Standard 12-month (or month-to-month) lease for single-family or small multifamily. Covers all standard landlord-tenant provisions.

### Type 2 — Commercial Lease Agreement
For retail, office, industrial, or mixed-use. Includes NNN provisions, CAM charges, rent escalations, and permitted use language.

### Type 3 — Lease-Option Agreement (Rent-to-Own)
Combined lease + option to purchase. Tenant has the right (not obligation) to buy. Option consideration, rent credits, and option price locked in.

### Type 4 — Month-to-Month Lease
Short-term flexible lease. 30-day notice to terminate. Higher rent than annual lease typical.

### Type 5 — Lease Renewal / Addendum
Extend an existing lease with updated terms. New term, rent adjustment, any other changes.

## Required Inputs

```
— Property —
Property Address:
Property Type: SFR / duplex / MFR unit / commercial
State: [required — affects legal provisions]

— Parties —
Landlord Name / Entity:
Tenant Name(s): [all adults on lease]
Property Manager (if different from landlord):

— Lease Terms —
Lease Type: annual / month-to-month / commercial / lease-option
Start Date:
End Date / Term: [12 months / month-to-month / X years]
Monthly Rent: $
Rent Due Date: [1st of month]
Grace Period: [5 days typical]
Late Fee: $[amount] after [X] day grace period

— Move-In —
Security Deposit: $[amount — check state max, usually 1–2 months]
Pet Deposit / Fee: $[amount or N/A]
First Month Rent Due: [at signing / move-in date]
Last Month Rent: [collected upfront / not required]

— Occupants & Pets —
Authorized Occupants: [list names]
Pets Allowed: yes / no
Pet Details (if yes): [type, breed, weight limit]

— Utilities (who pays) —
Electric: tenant / landlord
Water/Sewer: tenant / landlord
Gas: tenant / landlord
Trash: tenant / landlord
Internet/Cable: tenant / landlord

— Maintenance & Access —
Tenant maintenance responsibilities: [lawns, minor repairs under $X, etc.]
Landlord access notice required: [24 hours / 48 hours]
HVAC filter change: tenant responsibility [monthly / quarterly]
Appliances included: [list]

— Special Provisions —
Smoking: allowed / not allowed / outdoor only
Subletting: allowed / not allowed
Early termination: [X months rent penalty / not allowed]
Renter's insurance required: yes / no / minimum $[amount]
HOA rules: [attach / N/A]

— For Lease-Option Only —
Option Purchase Price: $
Option Period: [X months]
Option Consideration: $[amount, credited to purchase]
Monthly Rent Credit toward purchase: $[amount per month]
Option Exercise Method: written notice [X] days before expiration
Financing contingency: buyer must qualify for financing to close
```

## Core Residential Lease Sections

Every residential lease includes:

1. **Parties & Property** — Landlord, tenant, property address
2. **Term** — Start/end date, auto-renewal provisions
3. **Rent** — Amount, due date, grace period, late fee, where to pay
4. **Deposits** — Security deposit amount, return timeline (state-specific: 14–45 days), deduction rules
5. **Occupants & Guests** — Authorized occupants, guest policy (no guest longer than [X] consecutive days)
6. **Utilities** — Who pays what
7. **Pets** — Policy, deposit, breed restrictions
8. **Maintenance** — Tenant obligations (keep clean, no damage, report issues promptly), landlord obligations (habitable, repairs)
9. **Entry Rights** — Landlord notice requirement (state-specific, typically 24–48h), emergency access
10. **Prohibited Activities** — Smoking, illegal activity, subletting, alterations
11. **Insurance** — Renter's insurance requirement
12. **Default & Remedies** — What happens on non-payment, cure periods, eviction rights
13. **Early Termination** — Penalty, military clause, domestic violence provisions (required in many states)
14. **Move-Out** — Condition return, inspection process, deposit return timeline
15. **Disclosures** — Lead paint (pre-1978), mold disclosure, sex offender registry notice (state-specific)
16. **Governing Law** — State law, jurisdiction for disputes
17. **Entire Agreement** — Merger clause, addendum reference
18. **Signatures** — All parties + date

## Commercial Lease Additional Sections
- **Permitted Use** — Exact business use allowed, restricted uses
- **Base Rent + Escalations** — Annual escalation (CPI or fixed %)
- **NNN Provisions** — Tenant's pro-rata share of taxes, insurance, CAM
- **Improvements (TI)** — Tenant improvement allowance, approval process
- **Signage** — Rights and restrictions
- **Assignment & Subletting** — Landlord approval required
- **Personal Guarantee** — Required for new/small businesses
- **Holdover** — Month-to-month at [150%] of base rent if tenant stays past expiration

## State-Specific Flags

Always note which state the property is in and apply the following awareness:
- **Security deposit limits:** Most states cap at 1–2x monthly rent. CA: 2x (unfurnished), NY: 1x. Check state law.
- **Return timeline:** Ranges from 14 days (MA) to 45 days (GA). Default to 30 days if unknown.
- **Required disclosures:** Lead paint (federal, pre-1978). Mold, radon, bedbug history vary by state.
- **Entry notice:** 24 hours (most states), 48 hours (some), immediate for emergencies (all).
- **Early termination:** Military clause required federally (SCRA). Domestic violence clause required in many states.

> ⚠️ **Legal Note:** State landlord-tenant laws vary significantly. This generator provides a professional starting template. For high-stakes or complex leases, recommend RE attorney review.

## Steps

1. Confirm lease type and state
2. Collect all required inputs
3. Select appropriate base template
4. Fill all sections with provided data
5. Apply state-specific flags (deposit limits, disclosures, notice periods)
6. Flag any required addenda (lead paint, mold disclosure, HOA rules)
7. Generate complete lease document as `.docx`
8. Upload to Drive → Rspur Team → Clawd Output
9. Return Drive link + summary of key terms

## Output
- Complete lease agreement: `Lease-[Address]-[TenantLastName]-[Date].docx`
- Key terms summary (rent, deposit, term, special provisions)
- List of any addenda that should be attached
- Note any state-specific items that need attorney review

## Related Skills
- `offer-letter-automator` — Skill #37 (for lease-option offer stage)
- `eviction-notice-generator` — Skill #39 (if tenancy goes south)
- `tenant-screener` — Screen applicants before generating lease
- `closing-checklist` — Skill #28 (for lease-option exercise/closing)
- `addendum-builder` — Add custom addenda to any lease
