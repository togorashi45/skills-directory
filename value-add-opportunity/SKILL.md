---
name: value-add-opportunity
description: Score multifamily deals for value-add potential by blending loss-to-lease, rent premiums, capex scope, and exit spreads. Use when prioritizing business plans or presenting upside to investors.
---

# Value-Add Opportunity Identifier (Skill #89)

This skill ingests underwriting outputs (rent roll analysis, NOI normalization, capex budget) and produces a ranked value-add score so you know which deals—and which units—deserve capital first.

## Inputs Needed
1. **Rent Roll Insights** — loss-to-lease per unit, lease expirations, vacancy/make-ready data (from Rent Roll Analyzer #88)
2. **Capex Plan** — per-unit renovation cost, scope type (turn, heavy, amenity), expected downtime
3. **Market Metrics** — achievable rents, exit cap assumptions, demand signals (absorption, supply pipeline)
4. **Financial Targets** — minimum yield-on-cost, DSCR post-renovation, hold period, exit timing

## Outputs
- **Value-Add Score (0–100)** with components: Rent Upside, Expense Savings, Operational Risk, Capital Intensity, Exit Liquidity
- **Unit-Level Priority List** (top 20% of units to touch first)
- **Phasing Plan** — recommended batches per quarter to avoid occupancy shocks
- **Investor Snapshot** — incremental NOI, equity multiple, IRR uplift vs. as-is
- **Risk Register** — key assumptions that could derail the plan (permits, supply, PM bandwidth)

## Scoring Framework
| Component | Weight | Example Inputs |
| --- | --- | --- |
| Rent Upside | 35% | Loss-to-lease $, comp spreads, renewal win rate |
| Expense Improvements | 15% | RUBS install, LED/low-flow savings, staffing efficiencies |
| Capital Intensity | 20% | $/unit, payback period, downtime days |
| Operational Risk | 15% | % of leases rolling simultaneously, PM capacity, city approvals |
| Exit / Liquidity | 15% | Exit cap spread to market, buyer demand, debt availability |

Score each component 0–5, multiply by weight, sum ×4 to get 0–100 scale.

## Workflow
1. **Assemble Data Pack**
   - Pull loss-to-lease + expiration ladder from Rent Roll Analyzer.
   - Import capex schedule (CSV) with cost, duration, rent premium for each scope.
   - Load market rent comps + exit cap from Cap Rate Tracker.

2. **Calculate Unit Economics**
   - For each unit type, compute: Rent Premium ($), Renovation Cost ($), Payback Months (Cost / Monthly Premium), Downtime Days.
   - Flag units where payback >36 months (likely de-prioritize unless strategic).

3. **Score Components**
   - **Rent Upside**: map $ premium + depth of under-market units to 0–5 scale.
   - **Expense Improvements**: include RUBS, smart thermostats, bulk internet, insurance rebids.
   - **Capital Intensity**: lower cost & downtime = higher score. Deduct points for heavy structural work.
   - **Operational Risk**: based on % of property offline simultaneously, contractor availability, permit risk.
   - **Exit/Liquidity**: check if renovated rents keep property within target rent-to-income ratios and if exit cap spread ≥75 bps over acquisition cap.

4. **Build Phasing Plan**
   - Recommend tackling 5–8% of units per month max to keep DSCR healthy.
   - Mix unit types to maintain diversified lease expirations.
   - Align capex draws with lender limits and cash flow.

5. **Generate Deliverables**
   - Table of top 20 units/buildings with premium, cost, payback, score.
   - Chart showing cumulative NOI gain vs. capital deployed.
   - Narrative summary: "Phase I (Q3–Q4): 48 classic B1 units, $9k/door, +$180 rent, 30-month payback." 
   - Risk & Mitigation bullets for IC decks.

6. **Hand Off**
   - Pass phased schedule to construction management / PM teams.
   - Feed scored units back into mf-underwriting model to update DSCR/cash flow.
   - Use as appendix in investor pitch decks to demonstrate upside clarity.

## Tips
- Always stress-test rent premium at −$50 and −$100 to ensure still accretive.
- Include contingency (10–15%) in capital intensity scoring—projects without buffer get penalized.
- Track realized premiums post-renovation and refresh score quarterly to keep accountability high.
