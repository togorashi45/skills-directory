# insurance-policy-tracker

**Skill #51 — Insurance Policy Tracker**

Track all insurance policies across a real estate portfolio. Monitors renewals, identifies coverage gaps, flags underinsured properties, and generates a consolidated policy dashboard. Works with any portfolio size from single rental to 50+ units.

## Trigger Phrases
- "Track my insurance policies"
- "When does my insurance renew on [property]?"
- "Do I have any coverage gaps in my portfolio?"
- "Insurance tracker for my rentals"
- "Pull up my insurance dashboard"
- "Which properties are coming up for renewal?"
- "Am I underinsured on [address]?"

## Inputs
- Policy details (carrier, policy number, coverage amounts, deductible, premium, renewal date)
- Property address and type
- Current insured value vs. estimated replacement cost
- Deal type (rental, flip, vacant, STR, commercial)
- Existing policy documents (paste or describe)

## Outputs
- Portfolio insurance dashboard (all policies in one view)
- Renewal calendar (60/30/15 day alerts)
- Coverage gap report by property
- Underinsurance flags (insured value < 80% replacement cost)
- Premium benchmarks by property type
- Recommended coverage additions
- Action items list

## Coverage Checklist by Property Type

### Single-Family Rental (SFR)
- [ ] Dwelling coverage (replacement cost, not ACV)
- [ ] Liability ($300k minimum, $500k+ recommended)
- [ ] Loss of rent / business income (12 months minimum)
- [ ] Vandalism and malicious mischief
- [ ] Water backup/sewer
- [ ] Umbrella policy ($1M+) if 3+ rentals

### Active Flip / Rehab
- [ ] Builder's risk or vacant property policy
- [ ] General liability ($1M minimum)
- [ ] Tools and equipment coverage
- [ ] Workers' comp if using direct labor
- [ ] Course of construction coverage

### Vacant Land / Lot
- [ ] Vacant land liability policy
- [ ] Environmental liability if contamination risk

### Short-Term Rental (STR/Airbnb)
- [ ] STR-specific policy (not standard landlord)
- [ ] Host liability endorsement
- [ ] Guest damage coverage
- [ ] Loss of income for STR bookings

### Multifamily (2-4 units)
- [ ] Landlord policy with all units
- [ ] Per-unit liability or blanket
- [ ] Loss of rent per unit
- [ ] Umbrella

## Dashboard Template (Text Format)

```
INSURANCE PORTFOLIO DASHBOARD — [Date]
======================================
Property          | Carrier     | Policy #    | Coverage    | Premium  | Renewal    | Status
[address]         | [company]   | [number]    | $[amount]   | $[mo/yr] | [date]     | ✅/⚠️/🔴
```

## Alert Thresholds
- 🔴 **Expired or lapsing**: Policy expiration within 15 days
- ⚠️ **Renewal soon**: Expiration within 60 days
- ⚠️ **Underinsured**: Dwelling coverage < 80% estimated replacement cost
- ⚠️ **Missing coverage**: Rental property without loss-of-rent rider
- 🔴 **No liability**: Any property with no liability coverage

## Notes
- Skill #51 in RE Reset Skills Directory
- Distinct from #70 (insurance-review) which reviews individual quotes; this skill tracks the full portfolio over time
- Recommend storing policy data in Notion database for persistent tracking
- Integration target: Notion "Insurance Tracker" database (to be built)
