# Skill: JV Split Tracker (#81)

## Description
Track joint venture (JV) partnerships, deal-by-deal profit splits, payments made and owed, and generate a clean paper trail for investor reporting. Manages equity splits, preferred returns, promotes, and outstanding balances across multiple JV partners and deals. Outputs deal summaries and partner statements.

## Category
Operations & Compliance

## Trigger Phrases
- "track JV split"
- "JV partner owed"
- "how much do I owe [partner]"
- "partner distribution"
- "JV deal summary"
- "profit split for this deal"
- "investor statement"
- "LP returns"
- "log JV payment"

## Inputs Required
- Deal/project name or address
- JV partner name(s)
- Split percentage(s) (e.g., 50/50, 70/30, 80/20 with preferred return)
- Total deal profit
- Preferred return (if any): percentage + amount
- Payments already made to each partner
- Date of payment(s)
- Deal status: active / closed / distributing

## Outputs
- Deal P&L summary with split calculations
- Partner distribution statement (per partner)
- Payments made vs. owed table
- Outstanding balance per partner
- Lifetime JV partner summary (across all deals)

## Steps
1. Collect deal details and partner split terms
2. Calculate gross profit (net sale proceeds - all costs - purchase price)
3. Apply split structure:
   - Simple split: multiply profit by each partner's percentage
   - Preferred return: calculate pref first, then split remaining profit
   - Promote: calculate GP promote tier if applicable
4. Subtract payments already made
5. Show outstanding balance per partner
6. Generate partner distribution statement (PDF-style summary)
7. Log to Notion or Drive for record-keeping

## Split Structure Examples

### Simple 50/50
```
Gross Profit: $50,000
Jake (50%): $25,000
Partner (50%): $25,000
```

### 80/20 with 8% Preferred Return
```
Total Capital Contributed: $200,000 (100% Partner)
8% Preferred Return: $16,000 (to Partner first)
Remaining Profit: $34,000
  Jake (80%): $27,200
  Partner (20%): $6,800

Partner Total: $16,000 + $6,800 = $22,800
Jake Total: $27,200
```

### GP/LP Promote (70/30 with 15% promote above hurdle)
```
LP Capital: $150,000
8% Preferred Return to LP: $12,000
Remaining $38,000 profit:
  Below hurdle (to 12% IRR):
    LP (70%): $26,600
    GP (30%): $11,400
  Above hurdle (promote kicks in):
    LP (70% → 55%): adjusted
    GP (30% → 45%): promote
```

## Deal Ledger Format
```
Deal: 4521 Oak St, Dallas TX 75201
Status: Closed — March 2025
Total Profit: $42,000

SPLITS:
  Jake McKinney / Rspur LLC: 60% = $25,200
  John Partner: 40% = $16,800

PAYMENTS:
  [2025-03-25] John Partner: $10,000 (wire)
  BALANCE OWED to John Partner: $6,800

NOTES: Final distribution pending title company disbursement
```

## Partner Ledger (All Deals)
| Partner | Deals | Total Earned | Paid | Outstanding |
|---------|-------|-------------|------|-------------|
| John Partner | 3 | $42,500 | $35,000 | $7,500 |
| Jane Investor | 1 | $18,000 | $18,000 | $0 |

## Example Prompt
"Log a JV deal. 4521 Oak St, Dallas. John Smith is my partner, 50/50 split. We made $44,000 profit. I paid John $15,000 so far. What does he still have coming?"

## Notes
- This skill tracks numbers only — consult Jake's attorney for JV agreement templates
- All JV agreements should be documented in writing BEFORE the deal closes
- For deals with multiple investors/LPs, pair with skill #98 (Capital Stack Builder)
- Outstanding balances should be reconciled with Gelian (bookkeeper) monthly
- Never make partner distributions until deal is fully closed and all expenses confirmed
- For tax purposes, JV splits may require K-1 issuance — flag for Ren (bookkeeper)
