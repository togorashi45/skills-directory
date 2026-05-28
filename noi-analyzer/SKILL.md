# NOI Analyzer — SKILL.md

## Description
Takes a raw T12 P&L (trailing 12-month income/expense statement) and normalizes it into a clean NOI. Identifies add-backs, one-time expenses, below-market rents, and management fee adjustments. Outputs a normalized NOI with a sensitivity table and expense ratio benchmarks vs. market.

## When to Use
- Analyzing a T12 from a seller or broker package
- Checking whether listed NOI is accurate or inflated
- Normalizing expenses before running full underwriting
- Flagging suspicious line items before LOI

## Inputs
| Field | Required | Notes |
|-------|----------|-------|
| T12 income/expense statement | Yes | Paste as text or table |
| Unit count | Yes | |
| Asset class (A/B/C) | Yes | Affects expense benchmarks |
| Management structure | Yes | Owner-managed or 3rd party |
| Market rents | No | To check income against market |

## Outputs
1. **Normalized EGI** — with vacancy adjustment and add-backs flagged
2. **Normalized Expenses** — line-by-line with variance vs. benchmarks
3. **Normalized NOI** — clean number ready for cap rate math
4. **Red Flags** — items that look understated, inflated, or one-time
5. **Management Fee Adjustment** — if owner-managed, add market management fee
6. **Expense Ratio** — actual vs. asset class benchmark
7. **NOI Sensitivity** — NOI at ±10% vacancy and ±5% expense variance

## Steps

### Step 1 — Parse Income
- Identify all rental income line items
- Separate recurring vs. one-time income (insurance proceeds, security deposit forfeitures)
- Note if rents are below market (flag upside)
- Calculate vacancy rate implied by the T12

### Step 2 — Normalize Income
- Remove one-time income items
- Adjust if rents are artificially high (deferred concessions, insider leases)
- Add back vacancy to get Gross Potential Rent if occupancy was abnormally high
- Add legitimate other income (laundry, parking, pet fees — verify these are recurring)

### Step 3 — Parse Expenses
Go line by line and classify each expense:
| Category | Benchmark (Class B) |
|----------|-------------------|
| Property taxes | 15-25% of EGI |
| Insurance | 3-5% of EGI |
| Management | 8-10% of EGI |
| Repairs & Maintenance | 8-12% of EGI |
| Utilities (owner-paid) | Varies |
| Landscaping | 1-3% of EGI |
| Admin / misc | 1-2% of EGI |
| Reserves | $200-400/unit/yr |

### Step 4 — Normalize Expenses
- Add 3rd-party management fee if owner-managed (use 8% of EGI)
- Remove or flag one-time capital items masquerading as OpEx
- Flag unusually low repair/maintenance (seller may be deferring)
- Flag unusually high items (confirm not one-time)

### Step 5 — Calculate Normalized NOI
```
Normalized EGI = GPR × (1 - market vacancy %) + other income
Normalized Expenses = all operating expenses after add-backs
Normalized NOI = Normalized EGI - Normalized Expenses
```

### Step 6 — Red Flag Report
List every item that needs verification:
- One-time income included in NOI
- Management fee missing or below market
- CapEx run through OpEx
- Vacancy rate suspiciously low vs. market
- Repairs below $500/unit/year (deferred maintenance risk)

### Step 7 — Sensitivity Table
| Scenario | Vacancy | Expenses | NOI |
|----------|---------|----------|-----|
| Bear | +5% | +5% | |
| Base | Market | Market | |
| Bull | -5% | -5% | |

## Example Prompt
"Analyze this T12 for me. The property is a 24-unit Class B apartment complex. The seller's T12 shows $312,000 gross income, 5% vacancy, and $98,000 in expenses. The owner manages it himself. Market vacancy in the submarket is 8%. Flag anything that looks off and give me the normalized NOI."

## Reference Benchmarks
| Expense | Class A | Class B | Class C |
|---------|---------|---------|---------|
| Total Expense Ratio | 30-35% | 35-45% | 45-55% |
| Mgmt Fee | 6-8% | 8-10% | 10-12% |
| R&M per unit/yr | $400-600 | $600-900 | $900-1,500 |
| CapEx per unit/yr | $200-300 | $300-500 | $500-800 |

## Scripts
See `scripts/` folder:
- `t12-normalizer.py` — Input raw T12 data, output normalized NOI with red flags
- `expense-benchmarker.py` — Compare each expense line to asset class benchmarks
- `noi-sensitivity.py` — Build 9-cell sensitivity table
