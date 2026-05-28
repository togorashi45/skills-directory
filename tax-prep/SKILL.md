# Skill: Tax Prep Assistant (#97)

## Description
Real estate investor-specific tax preparation support. Generates Schedule E deduction checklists, depreciation schedules, 1031 exchange trackers, cost segregation guidance, and document organizers. Does NOT replace a CPA — augments the process and reduces prep time.

## When to Use
- January–April: prep for CPA meeting
- Quarterly: estimated tax planning
- After a disposition: 1031 exchange eligibility check
- When buying a new property: depreciation and cost seg planning
- Year-end: maximize deductions before December 31

## Inputs Required
- Tax year
- List of properties (type: rental, flip, primary, STR)
- Gross rental income per property
- Expense categories (mortgage interest, taxes, insurance, repairs, management, utilities, HOA, depreciation)
- Purchase price allocation (land vs. improvement) for depreciation
- Dispositions during the year (sale price, basis, holding period)
- Passive activity status (active, passive, real estate professional)

## Outputs
- Schedule E deduction checklist by property
- Depreciation schedule (residential: 27.5yr, commercial: 39yr)
- Document collection list for CPA
- 1031 exchange qualification checklist (if applicable)
- Cost segregation opportunity flag (if property >$500K)
- Estimated tax liability range
- Year-end action items

## Steps

### Step 1 — Property Classification
Classify each property:
- Long-term rental (Schedule E)
- Short-term rental (<7 day avg stay — Schedule C or E depending on services)
- Flip/dealer property (Schedule C, ordinary income)
- Primary residence (Schedule D)

### Step 2 — Deduction Checklist (per rental property)
```
Deductible expenses:
✓ Mortgage interest (Form 1098)
✓ Property taxes
✓ Insurance premiums
✓ Repairs and maintenance (NOT capital improvements)
✓ Property management fees
✓ Professional services (CPA, attorney, bookkeeper)
✓ Utilities paid by landlord
✓ HOA dues
✓ Advertising/marketing
✓ Travel to property (mileage log required)
✓ Depreciation (calculated below)
✓ Depreciation recapture offset (if applicable)
✓ Home office (if applicable)
```

### Step 3 — Depreciation Calculation
```
Residential rental:
  Depreciable Basis = Purchase Price - Land Value
  Annual Depreciation = Depreciable Basis / 27.5 years

Commercial/mixed:
  Annual Depreciation = Depreciable Basis / 39 years

Cost Segregation (flag if property > $500K):
  Can accelerate depreciation on personal property components
  (appliances, flooring, landscaping, etc.) to 5, 7, or 15 years
  Typically generates $40K-$100K+ in Year 1 deductions per $1M property
```

### Step 4 — Disposition Analysis
```
For each property sold:
  Realized Gain = Sale Price - Adjusted Basis
  Adjusted Basis = Purchase Price + Improvements - Accumulated Depreciation
  
  If held >1 year: Long-term capital gains rate (0/15/20%)
  Plus: Depreciation Recapture at 25% (up to accumulated depreciation)
  
  1031 Exchange check:
  - Like-kind property? ✓
  - 45-day identification window met? ✓
  - 180-day close window met? ✓
  - Qualified intermediary used? ✓
  - Boot received? (taxable)
```

### Step 5 — Real Estate Professional Status
```
Qualifications (if applicable):
  - 750+ hours in real estate activities
  - More hours in RE than any other profession
  - Materially participates in each rental activity (or groups)
  
  Benefit: Rental losses become ACTIVE (can offset W-2 income)
  Without RPT: losses are passive (limited to $25K if AGI <$100K, phaseout by $150K)
```

### Step 6 — Document Collection List
Generate checklist of documents needed for CPA.

## Example Prompts

**Full year prep:**
"Prep my Schedule E for 2025. I have 4 rentals. [property list with income/expense data]. Give me a deduction checklist and depreciation schedule."

**Depreciation calculation:**
"Calculate depreciation for a rental I bought for $245K (land value $35K). It's residential, purchased March 2023. How much can I deduct in 2025 and what's my accumulated depreciation?"

**1031 exchange check:**
"I'm selling a rental for $380K. Bought for $195K in 2018, $40K in improvements. What's my tax liability if I don't 1031? What are my 1031 rules?"

**Year-end planning:**
"It's November. I have $85K in rental income, $62K in deductible expenses across 3 properties. What should I do before December 31 to minimize my tax bill?"

## Output Format

```
TAX PREP — [Year] | [Your Name]
================================

PROPERTY SUMMARY
Property          Type      Gross Income   Expenses    Net
[Address 1]       LT Rental $XX,XXX        $XX,XXX     $X,XXX
...

DEPRECIATION SCHEDULE
Property          Basis     Method    Annual Depr   YTD Accum
[Address 1]       $XXX,XXX  27.5yr    $X,XXX        $XX,XXX

DOCUMENTS NEEDED FOR CPA
[ ] Form 1098 (mortgage interest) — [Lender]
[ ] Property tax statements — [County]
[ ] Insurance declarations — [Insurer]
[ ] Repair receipts >$500
[ ] Property management statements
[ ] Mileage log

YEAR-END ACTION ITEMS
□ Prepay Q4 property taxes before Dec 31
□ Make any planned repairs before year-end
□ Review depreciation — cost seg opportunity at [Address]?
□ Estimated Q4 tax payment due Jan 15

⚠️  IMPORTANT: This is prep support only. Review all figures with your CPA.
```

## Notes
- Never give definitive tax advice — always flag "verify with CPA"
- Short-term rentals (Airbnb, VRBO) have different rules — flag if <7 day avg stay
- Real Estate Professional status is complex and frequently audited — document hours meticulously
- Cost segregation study typically costs $3K-$8K but can save 10-20x in Year 1 deductions
