# Contractor Bid Analyzer — Skill #49

**Skill ID:** contractor-bid-analyzer  
**Category:** Rehab & Project Management  
**Status:** Built  
**Target Users:** RE investors, flippers, rehabbers

## Description

Compare multiple contractor bids against a Scope of Work and each other. Flags outliers (too high, too low), identifies missing line items, and surfaces vague language or red flags. Helps investors choose the right contractor — not just the cheapest one.

## When to Use

- After receiving 3+ bids on a rehab project
- When a single bid comes in and you want to pressure-test it against market rates
- Before signing a contract to verify all SOW items are covered

## Inputs

1. **Scope of Work** — the SOW you sent to all bidders (use `scope-of-work` skill output)
2. **Bid #1** — contractor name, total price, line-item breakdown (if provided)
3. **Bid #2, #3...** — additional bids in same format
4. **Property address** — for reference
5. **Budget target** (optional) — your max rehab budget

## Outputs

- **Side-by-side bid comparison table** — all contractors vs. all line items
- **Outlier flags** — bids significantly above or below median
- **Missing items** — line items in SOW not covered by a given bid
- **Red flag report** — vague language, missing permits, payment terms concerns
- **Recommended contractor** — with reasoning
- **Negotiation notes** — suggested items to push back on

## Steps

1. **Collect all bids** — request itemized breakdowns from all contractors
2. **Run Comparison Prompt** — paste SOW + all bids into prompt below
3. **Review flags** — assess outliers and missing items
4. **Follow up** — ask flagged contractors to clarify or re-bid missing items
5. **Decide** — use recommendation + gut check on relationship/references
6. **Log to `rehab-budget-tracker`** — enter winning bid as baseline

## Example Prompts

### Full Bid Comparison
```
You are a real estate rehab analyst. Compare these contractor bids against the Scope of Work.

SCOPE OF WORK:
[PASTE SOW]

BID #1 — [CONTRACTOR NAME]:
[PASTE BID DETAILS]

BID #2 — [CONTRACTOR NAME]:
[PASTE BID DETAILS]

BID #3 — [CONTRACTOR NAME]:
[PASTE BID DETAILS]

Please:
1. Create a side-by-side comparison table (contractor vs. line item vs. price)
2. Flag any bids that are >20% above or below the median for each line item
3. Identify any SOW items missing from each bid
4. Flag red flags: vague scopes, missing permits, front-loaded payment terms, no warranty
5. Calculate total for each bid and rank lowest to highest
6. Recommend the best value contractor with reasoning
7. Suggest 3 negotiation points for the winning bid
```

### Single Bid Pressure Test
```
I received one contractor bid. Evaluate it against market rates and flag any concerns.

Property: [ADDRESS]
Deal Type: [Flip/BRRRR/Rental]
Market: [CITY, STATE]

SOW:
[PASTE SOW]

Bid Received:
[PASTE BID]

Please:
1. Compare each line item to national/regional average ranges
2. Flag items that seem high (>20% over avg) or suspiciously low (<30% under avg)
3. Identify missing SOW items
4. Note any vague language that could lead to disputes
5. Recommend: proceed, negotiate, or get more bids
```

### Red Flag Scan Only
```
Scan this contractor bid for red flags before I sign a contract.

Bid:
[PASTE BID OR CONTRACT]

Check for:
- Missing line items compared to SOW
- Vague scope language ("as needed", "misc labor")
- Front-loaded payment schedule (>30% upfront)
- No permit pull acknowledgment
- No warranty language
- Unusual exclusions or disclaimers
- Missing insurance/license references

Output: Red flags list with severity (High/Medium/Low) and suggested fix for each.
```

## Scripts

### Red Flag Checklist

**Payment Terms**
- [ ] Upfront payment >30% — red flag (standard is 10-15% deposit)
- [ ] No milestone-based payment schedule
- [ ] Payment due "upon completion" with no milestones defined

**Scope Language**
- [ ] "As needed" without quantification
- [ ] "Misc labor" line items >$500 without detail
- [ ] "Allowances" without specified amounts
- [ ] Exclusions that carve out major SOW items

**Permits & Compliance**
- [ ] No mention of who pulls permits
- [ ] No mention of inspections or sign-offs
- [ ] Working in jurisdiction that requires permits without noting them

**Protection**
- [ ] No warranty period stated (standard: 1 year labor)
- [ ] No insurance certificate reference
- [ ] No license number on bid

### Bid Comparison Template

```
CONTRACTOR BID COMPARISON — [ADDRESS]
Date: [DATE]

| Line Item           | SOW Est  | [Contractor A] | [Contractor B] | [Contractor C] | Median  | Flag |
|---------------------|----------|----------------|----------------|----------------|---------|------|
| Kitchen remodel     | $12,000  | $11,500        | $9,800         | $18,000        | $11,500 | C↑   |
| Bathroom (1)        | $5,000   | $4,800         | $4,500         | $5,200         | $4,800  |      |
| Roofing             | $9,000   | MISSING        | $8,500         | $9,200         | $8,850  | A⚠   |
| ...                 |          |                |                |                |         |      |
| **TOTAL**           | $XX,XXX  | $XX,XXX        | $XX,XXX        | $XX,XXX        |         |      |

Flags: ↑ = High outlier | ↓ = Low outlier | ⚠ = Missing item
```

## Tips

- Never choose purely on price — a low bid that misses items will balloon
- Check references: call 2-3 past clients, ask about budget adherence and communication
- License + insurance: verify independently (don't just take their word)
- Payment structure: tie to milestones, not calendar dates
- Lien waivers: require upon each payment to protect from sub-contractor claims

## Related Skills

- `scope-of-work` — generate the SOW you'll send to bidders
- `rehab-budget-tracker` — enter winning bid as the baseline budget
- `draw-schedule` — build payment schedule tied to contractor milestones
