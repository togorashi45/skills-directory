# tax-prep-package-multi-entity

**Skill #156 — Tax Prep Package Generator (Multi-Entity)**

Runs January 1 (or on demand). Pulls all income and expenses by entity, property, and category. Produces a CPA-ready organized package — so tax season takes hours instead of weeks. Multi-entity version of Skill #39.

## Trigger Phrases
- "Generate tax prep package"
- "Run my year-end tax package"
- "Pull all income and expenses for [year] by entity"
- "Build CPA package for tax season"
- "Organize my financials for taxes"
- "Tax prep for [year]"
- "Year-end financial summary"
- "CPA-ready package"

## Inputs
- Tax year (defaults to prior year)
- Entity list with legal names and EINs
- Data sources (any combination):
  - QBO P&L export per entity (CSV or API)
  - Bank statements (CSV — all accounts)
  - AppFolio income/expense report
  - Google Sheets expense log
  - Receipt/expense emails (forward/paste)
- Property list (address, entity ownership, acquisition date, property type)
- Depreciation schedule (prior year package or input purchase price/land value)
- Loan statements (for interest deduction)
- Vehicle mileage log (for business use deduction)

## Entity Configuration (Jake's Structure)
Update as needed:
- **Allocating Assets LLC** — primary rental entity
- **CQBSales LLC** — sales/wholesale entity
- **Rayday RE LLC** — rental/flip entity
- **HYHData LLC** — data/tech entity
- **Napa Holdings** — acquisition entity
- **Personal (Marcus Aurelius Molt/Jake McKinney)** — Schedule E items

## Package Structure

### Section 1: Entity Summary Sheet
Per entity:
| Category | Amount |
|----------|--------|
| Gross Rental Income | $XX,XXX |
| Other Income | $X,XXX |
| Total Income | $XX,XXX |
| Operating Expenses | -$X,XXX |
| Depreciation | -$X,XXX |
| Mortgage Interest | -$X,XXX |
| Net Income (Loss) | $X,XXX |

### Section 2: Property-Level P&L
For each property, per entity:
- Rent collected (by month)
- Vacancy (lost rent)
- Repairs & maintenance (with vendor breakdown)
- Insurance
- Property taxes paid
- HOA fees
- Management fees
- Utilities (if owner-paid)
- Depreciation (calculated from basis)

### Section 3: Expense Categories (IRS-Aligned)
Organized by Schedule E / C categories:
1. Advertising
2. Auto & Travel (mileage log attached)
3. Cleaning & Maintenance
4. Commissions
5. Insurance
6. Legal & Professional
7. Management Fees
8. Mortgage Interest
9. Other Interest
10. Repairs
11. Supplies
12. Taxes (property tax)
13. Utilities
14. Depreciation (from schedule)

### Section 4: Depreciation Schedule
For each property:
- Purchase date + price
- Land value (estimated or assessed)
- Depreciable basis
- Prior depreciation taken
- Current year depreciation
- Accumulated depreciation
- Remaining life

### Section 5: 1099 Prep
- Contractors paid $600+ (extract from expense records)
- List: name, address, EIN/SSN (if on file), total paid
- Flag any missing contractor info

### Section 6: Loan Interest Summary
Per loan/lender:
- Lender name
- Property/entity
- Year-start balance
- Interest paid (YTD)
- Principal paid (YTD)
- Year-end balance
- Source: 1098 or lender statement

### Section 7: Vehicle & Mileage
- Business miles driven
- Total miles driven
- Business use %
- Standard mileage deduction (or actual expenses)
- Vehicles used: make, model, in-service date

## Output Deliverables
1. **Cover sheet** — entity list, tax year, CPA contact
2. **Per-entity P&L summary** (one page each)
3. **Property-level income/expense spreadsheet** (Google Sheets)
4. **Depreciation schedule** (updated for current year)
5. **Contractor 1099 prep list** (with flags for missing TINs)
6. **Loan interest summary** (all debt positions)
7. **Mileage log summary**
8. **Open questions list** (items Marcus couldn't auto-categorize)

## Cron Setup (Year-End Automation)
Schedule to run January 1:
- Pull all QBO data for prior year (Dec 31 cutoff)
- Pull AppFolio year-end reports
- Generate full package
- Upload to Google Drive → Tax Prep → [Year]
- Notify Jake with Drive link

## Notes
- Skill #156 in the AI Skills Directory
- Extends Skill #39 (Tax Document Prep Package) to multi-entity structure
- Requires QBO + AppFolio connections for full automation
- Works in manual mode — Jake pastes exports, Marcus organizes and builds package
- Related: #153 AI Financial Q&A, #154 Multi-Entity Cash Flow Forecaster
