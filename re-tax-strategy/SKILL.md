# tax-strategy-optimizer

**Skill #52 — Tax Strategy Optimizer**

Maximize real estate tax advantages through cost segregation studies, 1031 exchange tracking, depreciation scheduling, and bonus depreciation strategies. Helps investors legally minimize tax liability across their portfolio. Includes calculators for common tax-saving strategies.

## Trigger Phrases
- "How do I reduce taxes on my rental income?"
- "Should I do a 1031 exchange on this sale?"
- "Cost segregation study for this property"
- "How much can I depreciate on [property]?"
- "Tax strategy for real estate investors"
- "Bonus depreciation on my rehab costs"
- "Am I taking all my real estate deductions?"
- "REPS status — do I qualify?"

## Inputs
- Property details (purchase price, land value %, improvements)
- Purchase date and property type
- Investor tax status (active vs. passive, REPS status)
- Planned hold period
- Sale price / equity position (for 1031 analysis)
- Annual gross rents and expenses
- Entity structure (personal, LLC, S-Corp)

## Core Tax Strategies Covered

### 1. Depreciation Scheduling
- **Residential rental**: 27.5-year straight-line depreciation
- **Commercial**: 39-year straight-line
- **Land**: NOT depreciable — must separate land value
- **Formula**: (Purchase Price - Land Value) ÷ 27.5 = Annual Depreciation

**Example Calculator:**
```
Purchase price: $200,000
Land value (estimate 20%): $40,000
Depreciable basis: $160,000
Annual depreciation: $160,000 ÷ 27.5 = $5,818/year
Monthly depreciation shelter: $485/month
```

### 2. Cost Segregation
Accelerates depreciation by reclassifying components:
- **5-year property**: Appliances, carpet, certain fixtures → 100% bonus depreciation (2022-2026, phasing out)
- **7-year property**: Office furniture, certain equipment
- **15-year property**: Land improvements (parking, landscaping, fencing)
- **Best for**: Properties >$500k value or significant improvements

**When to do a cost seg study:**
- Property purchased >$500k
- Significant renovation ($100k+)
- Need immediate tax losses to offset income

### 3. 1031 Exchange Tracker
Requirements:
- [ ] Like-kind property (any investment real estate)
- [ ] 45-day identification window from sale closing
- [ ] 180-day closing window
- [ ] Must use Qualified Intermediary (QI)
- [ ] Boot (cash received) is taxable
- [ ] Cannot be personal-use property

**1031 Math:**
```
Sale price: $400,000
Adjusted basis: $150,000
Capital gain: $250,000
Tax owed (without 1031): ~$37,500 federal (15% LTCG) + depreciation recapture
Replacement property needed: $400,000+ (to defer all gain)
```

### 4. Real Estate Professional Status (REPS)
Qualify to deduct unlimited rental losses against ordinary income:
- **Requirements**: 750+ hours/year in real estate activity AND more hours in RE than any other profession
- **Documentation**: Time log with dates, activities, hours (audit-critical)
- **Benefit**: Losses from depreciation become unlimited deductions vs. ordinary income

### 5. Short-Term Rental Loophole
For STRs with average stay ≤7 days:
- Not subject to passive activity rules even without REPS
- Losses can offset ordinary income if materially participating
- Material participation: >500 hrs, >100 hrs + most of anyone else's, or "all the facts and circumstances"

### 6. Opportunity Zone (OZ) Investments
- Defer capital gains by investing in QOZ property
- 10-year hold → gains from OZ investment may be tax-free
- Track: Original gain deferral date, OZ fund investment date, hold period

## Key Deductions Checklist
- [ ] Mortgage interest (Schedule E)
- [ ] Property taxes
- [ ] Insurance premiums
- [ ] Repairs and maintenance (vs. improvements — know the difference)
- [ ] Property management fees
- [ ] Legal and professional fees
- [ ] Mileage and travel (IRS rate per mile)
- [ ] Home office (if qualifying)
- [ ] Depreciation (built-in automatically)
- [ ] Advertising and listing fees
- [ ] Utilities (if landlord-paid)
- [ ] HOA fees

## Improvements vs. Repairs (Critical Distinction)
| Repairs (Deduct now) | Improvements (Capitalize + depreciate) |
|---|---|
| Fixing broken window | Adding new windows |
| Patching roof | New roof |
| Repainting same color | New paint + renovation |
| Replacing broken appliance | Adding new appliance |
| Fixing HVAC | New HVAC system |

## Outputs
- Annual depreciation schedule for each property
- Cost segregation opportunity assessment
- 1031 exchange timeline and math
- Tax savings estimate for each strategy
- Deduction checklist per property
- REPS qualification assessment
- Recommended CPA questions list

## Important Disclaimers
- This is educational guidance, not tax advice
- Always work with a real estate-specialized CPA
- Tax laws change — verify current rules each year
- Cost segregation studies should be performed by a qualified engineer

## Notes
- Skill #52 in RE Reset Skills Directory
- Works best when given actual property financials (rent rolls, expense statements)
- Integration target: Notion "Tax Strategy" database per property
