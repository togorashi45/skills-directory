# bookkeeping-automator

**Skill #53 — Bookkeeping Automator**

Categorize real estate transactions, generate P&L statements by property, and track income/expenses across a portfolio. Built for investors who want clean books without a full accounting team. Works with bank exports, QuickBooks, or manual entry.

## Trigger Phrases
- "Categorize these transactions"
- "Generate a P&L for [property/month/year]"
- "How profitable is [address] this month?"
- "Track expenses for this deal"
- "Bookkeeping for my rentals"
- "What did I spend on [property] this quarter?"
- "Organize my real estate expenses"
- "P&L for my whole portfolio"

## Inputs
- Transaction data (bank export CSV, QuickBooks export, or manual list)
- Property addresses (to assign transactions to)
- Date range (month, quarter, year)
- Income types (rents, late fees, security deposits, other)
- Expense types (mortgage, taxes, insurance, repairs, management, etc.)

## Transaction Category Chart of Accounts

### INCOME
| Category | Examples |
|---|---|
| Rental Income | Monthly rent payments |
| Late Fees | Late payment penalties |
| Application Fees | Tenant application fees |
| Laundry / Vending | Coin-op machines |
| Other Income | Pet fees, parking, storage |

### OPERATING EXPENSES
| Category | Examples |
|---|---|
| Mortgage / Debt Service | Principal + interest payments |
| Property Taxes | Annual/quarterly tax payments |
| Insurance | Landlord/flip/builder's risk premiums |
| Property Management | PM fee (typically 8-12% of rents) |
| Repairs & Maintenance | Ongoing fixes, appliance repair |
| Capital Improvements | Roof, HVAC, additions (capitalize) |
| Landscaping / Lawn | Regular service, seasonal |
| Utilities | Water, gas, electric (if landlord-paid) |
| HOA Fees | Association dues |
| Advertising | Listing fees, Zillow, signs |
| Legal & Professional | Attorney, CPA, title company |
| Mileage / Travel | Property visits, inspection trips |
| Office / Admin | Software, supplies, phone allocation |
| Cleaning | Turnover cleaning, common areas |
| Pest Control | Regular service, treatment |

### CAPITAL / FINANCING
| Category | Examples |
|---|---|
| Down Payment | Purchase down payment |
| Closing Costs | Title, escrow, lender fees |
| Rehab / Construction | Renovation costs |
| Earnest Money | EMD deposits |
| Owner Draws | Cash taken out of entity |

## P&L Template

```
PROPERTY P&L — [Address] — [Period]
====================================
INCOME
  Rental Income:        $
  Late Fees:            $
  Other Income:         $
  ─────────────────────
  GROSS INCOME:         $

EXPENSES
  Mortgage/Debt:        $
  Property Taxes:       $
  Insurance:            $
  Property Mgmt:        $
  Repairs & Maint:      $
  Utilities:            $
  Other Expenses:       $
  ─────────────────────
  TOTAL EXPENSES:       $

NET OPERATING INCOME:   $
NOI MARGIN:             %

─────────────────────────────────
CASH FLOW (after debt service):   $
CASH-ON-CASH RETURN:              %
```

## Portfolio Summary Template

```
PORTFOLIO P&L SUMMARY — [Period]
==================================
Property          | Gross Income | Expenses | NOI    | Cash Flow
[Address 1]       | $            | $        | $      | $
[Address 2]       | $            | $        | $      | $
─────────────────────────────────────────────────────────────────
TOTALS            | $            | $        | $      | $
```

## Key Ratios to Track
- **NOI Margin**: NOI ÷ Gross Income (target >50% for rentals)
- **Cash-on-Cash Return**: Annual Cash Flow ÷ Total Cash Invested (target >8%)
- **Expense Ratio**: Total Expenses ÷ Gross Income (watch for creep above 50%)
- **Vacancy Rate**: Vacant days ÷ total possible days (target <5%)

## Repairs vs. Capital Improvements (Bookkeeping Impact)
- **Repairs** → Expense immediately on Schedule E
- **Capital Improvements** → Capitalize and depreciate (add to basis)
- **Rule of thumb**: If it extends useful life or adds new capability → capitalize. If it restores existing function → repair.

## Integration Notes
- **QuickBooks**: Export transactions as CSV → paste for categorization
- **Stessa**: Free property management bookkeeping platform — consider recommending
- **Notion**: Can track manually in Notion database per property
- **Google Sheets**: Simple template available on request

## Outputs
- Categorized transaction ledger
- Per-property P&L statement
- Portfolio-level P&L summary
- Cash flow analysis per property
- Year-to-date expense report
- Tax-ready expense categories for CPA

## Notes
- Skill #53 in RE Reset Skills Directory
- Repairs vs. improvements distinction is critical for taxes — flag any ambiguous items
- Security deposits are NOT income until forfeited — track separately
- Always note which property each transaction belongs to (critical for multi-property portfolios)
