# lender-package-on-demand

**Skill #158 — Lender Package Generator (On-Demand)**

Pull current rent roll, REO schedule, personal financial statement (PFS), NOI, and DSCR — then assemble a lender-ready PDF package in 5 minutes. No manual compilation. For refinances, new acquisitions, portfolio loans, or private money raises.

## Trigger Phrases
- "Build me a lender package"
- "Generate lender package for [address]"
- "I need to refinance — pull together my package"
- "Lender package on demand"
- "Put together my PFS and rent roll for [lender]"
- "Assemble my REO schedule"
- "DSCR package for [property]"
- "Portfolio loan package"
- "Private money package"

## Inputs
- **Package type**: Single-property, portfolio, or private money (select one)
- **Loan purpose**: Purchase, refinance, cash-out, portfolio blanket, private money
- **Lender type**: Bank/credit union, hard money, DSCR lender, private individual
- Property data (from AppFolio export, Google Sheets, or manual entry):
  - Address, entity ownership, purchase date, purchase price
  - Current market value (estimate or appraisal)
  - Outstanding loan balance + lender
  - Monthly rent (actual + market)
  - Monthly PITI
  - Occupancy status
- Financial data:
  - Personal assets + liabilities (for PFS)
  - Credit score range (approximate, no hard pull needed)
  - 2 years income (W-2 or business profit)
  - Liquidity / reserves

## Package Components

### 1. Executive Summary (1 page)
- Borrower name + entity
- Loan request (amount, LTV/LTC, purpose)
- Property summary (if single) or portfolio overview
- Experience summary (deals closed, years in RE)
- Exit strategy

### 2. Real Estate Owned (REO) Schedule
Standard Fannie Mae 1003-style schedule:
| Property | Type | Market Value | Gross Rent | Mortgage Pmt | Entity | Equity |
|----------|------|-------------|-----------|-------------|--------|--------|
| 123 Main | SFR | $285,000 | $1,800/mo | $1,100/mo | Alloc Assets | $95K |
| 456 Oak | Duplex | $410,000 | $3,200/mo | $1,840/mo | CQBSales | $82K |

Totals row: total market value, gross rents, debt service, net equity

### 3. Current Rent Roll
For each unit in portfolio:
| Property | Unit | Tenant | Lease Start | Lease End | Monthly Rent | Status |
|----------|------|--------|------------|-----------|-------------|--------|
| 123 Main | Main | Jane Doe | 1/1/2025 | 12/31/2025 | $1,800 | Current |

### 4. NOI & DSCR Calculations
Per property and portfolio:
```
Gross Rents: $XX,XXX/year
Vacancy (5% estimate): -$X,XXX
Gross Operating Income: $XX,XXX
Operating Expenses: -$X,XXX
Net Operating Income (NOI): $XX,XXX
Annual Debt Service: -$XX,XXX
DSCR: NOI / Debt Service = X.XX
```
Target DSCR: ≥1.25 for most lenders (note if below)

### 5. Personal Financial Statement (PFS)
Assets:
- Cash & liquid accounts (with institution)
- Retirement accounts
- Real estate equity (from REO schedule)
- Business value (if applicable)
- Other assets

Liabilities:
- Mortgages (from REO schedule)
- Auto loans
- Personal lines/credit
- Other debt

Net Worth = Total Assets - Total Liabilities

### 6. Experience Resume (1 page)
- Years in real estate investing
- Transaction history: deals purchased/closed, total volume
- Strategies used (wholesale, fix/flip, BRRRR, sub-to, creative finance, STR)
- Current portfolio size
- Notable wins / largest deals
- Professional relationships (title company, attorney, CPA, PM)

### 7. Subject Property Analysis (Single-Property Packages)
- Property details (beds/baths, sq ft, year built, condition)
- Purchase price + rehab budget (if applicable)
- ARV + comp support
- Loan amount + LTV
- Exit strategy with timeline
- Projected returns (flip) or cash flow/DSCR (rental/refi)

## Output Deliverables
1. **PDF package** (assembled from all sections above)
2. **Google Sheets version** (for lender who wants editable format)
3. **Cover letter** (1 paragraph intro, what you're asking for, why you're a strong borrower)
4. **Document checklist** (what the lender will likely ask for next)

Upload to Google Drive → Lender Packages → [Lender Name] → [Date]

## Lender-Type Customization

**Hard Money / Private Lender:**
- Lead with deal economics and ARV
- Include rehab scope overview
- De-emphasize credit/income (asset-based)
- Strong exit strategy section

**DSCR Lender:**
- Lead with rent roll and DSCR calculation
- Include lease copies or summary
- Borrower experience matters less
- Property cash flow is the story

**Bank / Portfolio Lender:**
- Full PFS with documentation list
- 2 years tax returns needed
- Entity structure explanation
- Relationship narrative (existing client, referral)

**Private Individual:**
- Simple one-pager version
- Lead with trust/experience/track record
- Show security (LTV, equity position)
- Include promissory note template if needed

## Notes
- Skill #158 in the AI Skills Directory
- On-demand version of the lender package process
- Companion to Skill #100: `lender-package` (deal-specific) and Skill #94: Lender & Capital Tracker
- AppFolio + QBO connections accelerate data pull but manual entry works fine
- Related: #153 AI Financial Q&A, #154 Multi-Entity Cash Flow Forecaster
