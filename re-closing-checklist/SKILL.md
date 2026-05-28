# Closing Checklist Generator — Skill #28

## Description
Generates a dynamic, deal-type-specific closing checklist based on transaction structure. Covers cash, hard money, subject-to, seller finance, and listed/MLS deals. Also flags missing items, surfaces critical deadlines, and formats output for Notion, ClickUp, or plain text.

Use when: a deal is under contract and you need a complete, accurate checklist of everything required to close — tailored to the actual deal structure.

## Inputs
- Property address
- Deal type: `cash` | `hard-money` | `subject-to` | `seller-finance` | `listed-mls` | `hybrid`
- Contract date
- Closing date
- Inspection contingency deadline (if applicable)
- Financing contingency deadline (if applicable)
- Buyer name/entity
- Seller name
- Title company name + contact
- Lender/servicer info (if applicable)
- Special terms (seller rent-back, possession date, repairs, etc.)

## Outputs
- Deal-type-specific closing checklist (numbered, with responsible party + due date for each item)
- Missing item alerts (items not yet addressed based on timeline)
- Critical path items (the 3-5 items that will kill the deal if missed)
- Formatted output for: plain text, Notion, or ClickUp

## Trigger Phrases
- "generate closing checklist for [address]"
- "closing checklist, [deal type]"
- "what do I need to close this deal?"
- "TC closing checklist"
- "what items are still open on [address]?"

---

## Steps

### Step 1 — Request the Checklist

> "Generate a closing checklist for [address]. Deal type: [cash/hard money/sub-to/seller finance/listed MLS]. Contract date: [date]. Closing date: [date]. Buyer: [name/entity]. Seller: [name]. Title: [company]. [Any special terms]."

Marcus outputs the full checklist with responsible party and due date for each item.

---

### Step 2 — Choose Your Deal Type Checklist

---

#### CASH DEAL CHECKLIST

| # | Item | Responsible | Due |
|---|------|-------------|-----|
| 1 | Execute purchase and sale agreement | Buyer + Seller | Contract date |
| 2 | Open escrow / order title | Buyer's TC | Within 24h of contract |
| 3 | Submit earnest money deposit | Buyer | Per contract terms |
| 4 | Order title search | Title co | Day 1-2 |
| 5 | Inspection scheduled | Buyer | Per contingency deadline |
| 6 | Inspection completed — review report | Buyer | Inspection deadline |
| 7 | Send repair request (if any) | Buyer | Within 3 days of report |
| 8 | Seller responds to repair request | Seller | Per contract |
| 9 | Title commitment received | Title co | 7-10 days before closing |
| 10 | Review title commitment — clear exceptions | Buyer's counsel | 5 days before closing |
| 11 | Confirm closing date/time with all parties | TC | 5-7 days before |
| 12 | Final walkthrough scheduled | Buyer | 1-2 days before closing |
| 13 | Wire instructions received from title | Title co | 3+ days before closing |
| 14 | Wire sent — confirm receipt with title | Buyer | Day before or morning of closing |
| 15 | Closing docs signed by all parties | All | Closing day |
| 16 | Deed recorded with county | Title co | Closing day (or next business day) |
| 17 | Recording confirmed | TC | Day of recording |
| 18 | Keys exchanged / possession confirmed | Both parties | Per contract |
| 19 | File closing docs in deal folder | TC | Within 48h of closing |

---

#### HARD MONEY DEAL CHECKLIST

All cash checklist items PLUS:

| # | Item | Responsible | Due |
|---|------|-------------|-----|
| 1 | Lender pre-approval / term sheet received | Buyer | Before offer submission |
| 2 | Submit draw schedule / project budget to lender | Buyer | Within 3 days of contract |
| 3 | Appraisal / BPO ordered by lender | Lender | Within 5 days of contract |
| 4 | Appraisal completed and reviewed | Lender | 7-10 days before closing |
| 5 | Lender clears conditions (insurance, title, etc.) | Buyer / Lender | 5 days before closing |
| 6 | Loan docs sent to title | Lender | 3 days before closing |
| 7 | Loan docs signed by buyer | Buyer | Closing day |
| 8 | Lender funds wired to title | Lender | Closing day |
| 9 | Confirm lender deed of trust is recorded | Title co | Closing day |

---

#### SUBJECT-TO CHECKLIST

All cash checklist items PLUS (see also: `skills/creative-finance-tc/SKILL.md`):

| # | Item | Responsible | Due |
|---|------|-------------|-----|
| 1 | Pull existing mortgage statement | Buyer | Within 24h of contract |
| 2 | Verify loan is current — no missed payments | Buyer | Before closing |
| 3 | Confirm title co is experienced with sub-to | TC | Day 1 |
| 4 | Seller signs Authorization to Release Loan Info | Seller | Before closing |
| 5 | Buyer takes over insurance OR gets new policy | Buyer | Before closing (never let lapse) |
| 6 | Execute sub-to purchase agreement + disclosure | Both | Contract date |
| 7 | Set up payment processing (servicer portal or 3rd party) | Buyer | Before first payment due |
| 8 | Send servicer notification letter | Buyer | Within 3 days of deed recording |
| 9 | Confirm online portal access | Buyer | Within 1 week of closing |
| 10 | Set 12-month check-in reminder (loan health) | TC | Day of closing |

---

#### SELLER FINANCE CHECKLIST

All cash checklist items PLUS (see also: `skills/creative-finance-tc/SKILL.md`):

| # | Item | Responsible | Due |
|---|------|-------------|-----|
| 1 | Confirm seller finance terms: price, down, rate, amort, balloon | Both | Before offer |
| 2 | Attorney prepares promissory note + deed of trust | Buyer's attorney | 7-10 days before closing |
| 3 | Both parties review note and sign — attorney present preferred | Both | Closing day |
| 4 | Seller receives original promissory note | Seller | Closing day |
| 5 | Deed of trust recorded (securing seller's note position) | Title co | Closing day |
| 6 | Title insurance: owner's + lender's (seller's) policy | Title co | Closing day |
| 7 | Buyer signs balloon date acknowledgment in writing | Buyer | Closing day |
| 8 | Set up payment processing — servicer or direct | Both | Before first payment |
| 9 | Set calendar reminders: first payment due + balloon date | TC | Day of closing |

---

#### LISTED / MLS DEAL CHECKLIST

All cash checklist items PLUS:

| # | Item | Responsible | Due |
|---|------|-------------|-----|
| 1 | Accepted offer confirmed — signed by all parties | Agents | Contract date |
| 2 | EMD submitted to listing brokerage's escrow | Buyer's agent | Per contract |
| 3 | Disclosure package reviewed by buyer | Buyer | Disclosure deadline |
| 4 | HOA docs ordered (if applicable) | Title / TC | Immediately |
| 5 | HOA review period complete | Buyer | Per contract |
| 6 | Seller disclosure statement reviewed + signed | Buyer | Before inspection deadline |
| 7 | Agent coordination for closing appointment | Both agents | 5 days before closing |
| 8 | Confirm commission split and wiring to both brokerages | Title co | 3 days before closing |
| 9 | MLS status updated to Pending | Listing agent | Within 3 days of contract |
| 10 | MLS status updated to Sold | Listing agent | Day of closing |

---

### Step 3 — Flag Missing Items

> "Check the closing checklist for [address]. Today is [date]. Closing is [date]. What items are overdue or at risk?"

Marcus will flag:
- Items past their due date
- Items with no confirmed completion
- Items within 48 hours of deadline

---

### Step 4 — Critical Path Items

Every closing checklist has 3-5 items that, if missed, kill the deal. Marcus will always surface these:

1. **EMD deposit** — missing or late EMD can void the contract
2. **Title commitment** — title issues can halt closing for weeks
3. **Financing contingency removal** — lender delays are the #1 reason deals fall apart
4. **Wire instructions** — confirm directly with title; wire fraud is real
5. **Insurance** — lender won't fund without proof of insurance; sub-to won't survive without it

---

### Step 5 — Output Format Options

Request your preferred format:

> "Give me the closing checklist for [address] formatted for Notion." 
> "Give me the closing checklist as a ClickUp task list."
> "Give me a plain-text version I can paste into an email."

---

## Example Prompts

```
"Generate a closing checklist for 4821 Elm St, Lubbock TX. 
Deal type: cash. Contract date: March 15, 2026. Closing date: April 5, 2026.
Buyer: RE Reset Holdings LLC. Seller: Tom Garcia. Title: First American Title."

"Generate a hard money closing checklist for 1240 Oak Ave. 
Lender: Catalyst Funding. Closing date: April 20. Loan amount $95,000."

"What items are still open on the 4821 Elm St checklist? Today is March 28."

"Give me the critical path items for the 4821 Elm St deal."
```

---

## Integration
- **Skill #25 (TC Workflow Dashboard)**: This checklist feeds the milestone tracker
- **Skill #26 (TC Intro Email)**: Use party info from intro email step to populate checklist
- **Skill #27 (Creative Finance TC)**: Sub-to, seller finance, and wrap checklists reference that skill for deeper detail
- **ClickUp**: Log checklist as tasks in the deal's ClickUp list for tracking

## Notes
- Always confirm wire instructions directly by phone with title — never rely solely on email
- Checklists are starting points — add deal-specific items as needed
- State-specific requirements vary; consult local counsel for unusual structures
