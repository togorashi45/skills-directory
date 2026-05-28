# ai-financial-qa

**Skill #153 — AI Financial Q&A (Natural Language)**

Answer plain-English financial questions about a real estate portfolio by querying connected data sources (AppFolio, QuickBooks, Google Sheets, bank exports). No pivot tables, no manual lookups. Ask it like a question, get an answer with numbers.

## Trigger Phrases
- "What's my NOI on Avondale this year?"
- "How much cash did I collect in March?"
- "Which property had the highest vacancy cost last quarter?"
- "What's my total debt service across all entities?"
- "Show me cash flow by property for Q1"
- "What did I spend on maintenance in February?"
- "How much do I owe on [property]?"
- "Which entity is most profitable right now?"
- "Run my numbers"
- "Financial Q&A"

## Inputs
- Natural language financial question
- Connected data source (any of the below):
  - AppFolio export (CSV or API — requires AppFolio credentials in TOOLS.md)
  - QuickBooks Online (requires QBO OAuth — see TOOLS.md)
  - Google Sheets ledger (provide sheet ID)
  - Pasted bank/rent statements
- Date range (defaults to current month or YTD if not specified)
- Entity filter (optional — defaults to all entities)

## Required Integrations
> **AppFolio**: Subdomain + API Client ID + Secret (see TOOLS.md — PENDING as of 2026-04-01)
> **QuickBooks**: OAuth2 credentials + Realm ID (see TOOLS.md — PENDING as of 2026-04-01)
> Until connected, operate in manual mode — user pastes data, Marcus parses it.

## How It Works

### Step 1 — Parse the Question
Identify: metric requested, time period, entity/property filter, comparison (vs. prior period, vs. budget)

### Step 2 — Query Data Source
- AppFolio: Use REST API → `/reports/cash_flow`, `/leases`, `/properties`
- QBO: Use Reports API → `ProfitAndLoss`, `BalanceSheet`, `GeneralLedger`
- Sheets: Use gog CLI → pull range, parse rows
- Manual: Parse pasted text

### Step 3 — Calculate & Answer
Return:
- Direct answer (plain English)
- Supporting numbers (table format where helpful)
- Variance flag if metric is outside normal range
- Follow-up questions suggested

## Question Templates Supported

### Income Questions
- Total collected rent (by property, entity, period)
- Vacancy / lost rent (units vacant × market rent)
- Other income (late fees, pet fees, laundry)
- NOI = Gross Income - Operating Expenses (excl. debt service)

### Expense Questions
- Maintenance & repairs (total, by property, by vendor)
- Management fees
- Insurance, taxes, utilities
- CapEx vs. OpEx breakdown

### Cash Flow Questions
- Net cash flow = NOI - Debt Service
- Cash-on-cash return = Annual CF / Total Cash Invested
- Cash position forecast (90 days)

### Debt Questions
- Total monthly debt service
- Loan balances by property
- Interest vs. principal breakdown
- Maturity alerts (next 90/180 days)

## Output Format

**Short answer** (always first):
> "Your NOI on Avondale YTD is $14,320. That's $1,193/month average."

**Supporting detail** (when numbers warrant it):
| Month | Rent Collected | Expenses | NOI |
|-------|---------------|----------|-----|
| Jan   | $2,400        | $380     | $2,020 |
| Feb   | $2,400        | $210     | $2,190 |

**Flags** (if applicable):
- "Maintenance spend in March was 2.3x your monthly average — possible one-time repair."
- "Q1 vacancy rate was 8.3% vs. your 5% target."

## Manual Mode (No Integration)
If data sources aren't connected, prompt:
> "Paste your rent ledger, bank statement, or expense report and I'll calculate from that."
Parse pasted data and answer the same way.

## Notes
- Skill #153 in the AI Skills Directory
- Depends on AppFolio (#192) and QBO integrations being live for full automation
- Works in manual mode with pasted data until integrations are connected
- Related skills: #154 Multi-Entity Cash Flow Forecaster, #156 Tax Prep Package Generator
