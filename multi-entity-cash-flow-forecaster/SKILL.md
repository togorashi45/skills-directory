# multi-entity-cash-flow-forecaster

**Skill #154 — Multi-Entity Cash Flow Forecaster**

Projects 90-day cash position for each business entity individually and consolidated. Flags cash crunches before they happen. Designed for investors running multiple LLCs with different income streams, debt loads, and expense calendars.

## Trigger Phrases
- "Project my cash flow for the next 90 days"
- "Which entity is going to be tight on cash in May?"
- "Multi-entity cash flow forecast"
- "Show me consolidated cash position"
- "Will Allocating Assets LLC have enough to cover the June loan payment?"
- "Run my 90-day forecast"
- "Cash crunch alert"
- "Cash flow by entity"

## Inputs
- Entity list (LLC names, business accounts)
- For each entity:
  - Current cash balance (or bank export)
  - Known income: rent roll, expected closings, draws
  - Known expenses: debt service dates/amounts, insurance renewals, tax bills, management fees, recurring OpEx
  - One-time expected items: rehab draws, contractor invoices, earnest money
- Forecast period (default: 90 days; 30/60/90/180 supported)
- Risk level preference (conservative = reduce income 10%, inflate expenses 15%)

## Entity Setup (Jake's Entities — Pre-configured)
Update as needed:
- **Allocating Assets LLC** — Chase 2869
- **CQBSales LLC** — Chase 0552
- **Rayday RE LLC** — Chase 1153
- **HYHData LLC** — Chase 7375
- **Napa Holdings** — 0039

## How It Works

### Step 1 — Load Starting Positions
Pull current balances from:
- QBO (if connected) → balance sheet per entity
- Bank export (CSV paste)
- Manual input

### Step 2 — Build Cash Flow Calendar
For each entity, build a day-by-day calendar of:
- **Inflows**: Rent due dates (1st, 3rd, 5th of month patterns), closings, lender draws
- **Outflows**: Mortgage payments (note exact dates), insurance premiums, property tax due dates, payroll, management fees, utility bills
- **Variable items**: Maintenance estimates (use trailing 90-day average per property)

### Step 3 — Project Forward
| Date       | Entity              | Item                    | Amount    | Balance |
|------------|---------------------|-------------------------|-----------|---------|
| Apr 1      | Allocating Assets   | Rent — 4 units          | +$7,200   | $18,400 |
| Apr 5      | Allocating Assets   | Mortgage — 123 Main St  | -$1,847   | $16,553 |
| Apr 10     | CQBSales            | Insurance renewal       | -$2,100   | $8,200  |

### Step 4 — Consolidated View
Roll up all entities into one consolidated forecast showing:
- Combined daily balance
- Entity-by-entity breakout
- Minimum cash point (lowest balance over period)
- Cushion vs. operating reserve target

### Step 5 — Flag Cash Crunches
Triggers alert when:
- Any entity projected below $5,000 within 30 days
- Consolidated balance drops below $25,000
- Two major outflows land same week with no matching inflow

## Output Format

**Summary (always first):**
> "Consolidated 90-day forecast: Current balance $47,200 → Low point $31,100 on May 15 (HYH Data loan + insurance collision). No entities go below $5K floor. One flag: CQBSales tight in late May."

**Per-Entity Forecast Table** (30/60/90 snapshots)
**Consolidated Graph** (described in text if no canvas)
**Cash Crunch Flags** (date, entity, issue, suggested action)

## Suggested Actions Output
For each flag, recommend:
- Timing shift (move transfer between entities)
- Line of credit draw
- Accelerate receivable (call tenant early)
- Defer expense (if discretionary)

## Notes
- Skill #154 in the AI Skills Directory
- Works in manual mode before QBO/AppFolio integration
- Related: #153 AI Financial Q&A, #38 Cash Flow Forecaster (90-Day), #156 Tax Prep Package Generator
- See existing `cash-flow-projector` skill for single-property version
