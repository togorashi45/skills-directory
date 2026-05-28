# Tenant-Buyer Financing Pipeline — Skill #135

## Description
Manages the 6-month runway to get a lease-option tenant-buyer mortgage-ready before their option expires. Triggers automatically when 6 months remain on the option term. Runs a credit improvement plan, lender referral sequence, and pre-qual checklist to maximize the chance the tenant-buyer can exercise their option.

Use when: approaching the 6-month mark on any lease-option deal, or when a tenant-buyer needs a structured path to mortgage readiness.

## Trigger Phrases
- "Start financing pipeline for [tenant-buyer name]"
- "6 months left on the option at [address]"
- "Help my tenant-buyer get mortgage-ready"
- "Tenant-buyer financing prep"
- "Get [name] ready to exercise the option"
- "Credit improvement plan for lease-option buyer"
- "Tenant-buyer pre-qual checklist"

## Inputs Required
```
Tenant-Buyer Info:
- Name
- Current credit score (if known)
- Monthly income (gross, self-reported)
- Employment status: W2 | Self-Employed | Contract
- Monthly debts (car, student loan, credit cards)

Option Terms:
- Option expiration date
- Option strike price
- Credits accumulated
- Remaining credits to earn

Property:
- Address
- Estimated current market value
```

## What This Skill Produces

### 1. Mortgage Readiness Assessment
```
Tenant-Buyer: John Torres
Option Expiration: Sept 15, 2025 (6 months away)
Strike Price: $285,000
Credits Earned: $8,750 → reduces effective price to ~$276,250

Estimated Income: $6,200/mo gross
Existing Debts: $450/mo
Housing Payment at Strike Price: ~$1,720/mo (PITI est. at 7%)
DTI: 35% — WITHIN conventional guidelines ✅

Credit Score: 618
Minimum for conventional: 620 ⚠️ (2 points away)
Minimum for FHA: 580 ✅

Verdict: Likely financeable via FHA. Conventional possible with credit bump.
```

### 2. Credit Improvement Action Plan
Tailored 6-month sprint based on score gap:

**If score is 580-619 (FHA eligible, conventional marginal):**
- Pull authorized user on a low-utilization card (fastest impact: 30-90 days)
- Pay down any card balances above 30% utilization
- Dispute any collections under $500 — often removed in 30-60 days
- Avoid any new credit inquiries for 6 months
- Set up autopay on all accounts to prevent any missed payments

**If score is below 580:**
- Same steps above PLUS
- Consider secured card with $500 limit, report in 6 months
- Look at credit-builder loan from local credit union
- Evaluate if option needs to be extended (flag for investor)

**If score is 620+ (Conventional eligible):**
- Focus on income documentation prep
- Reduce DTI if borderline
- Accumulate 2 months reserves

### 3. Lender Referral Sequence
Week 1 (6 months out):
```
Email to tenant-buyer subject: "Let's Get You Ready to Own [Address]"

[Your name], it's time to start your mortgage prep. 
You have 6 months before your option expires.

Here's what I recommend:
1. Get a free credit check at AnnualCreditReport.com
2. Contact [Lender Name/Number] — tell them you have a lease-option expiring in 6 months
3. Reply to this email with your current score and we'll build your 6-month plan

You've earned $X,XXX in credits. Let's make sure you can use them.
```

Month 3 follow-up:
- Check credit pull from lender referral
- Review score progress
- Confirm income docs are ready (2 years tax returns, paystubs, bank statements)

Month 5 final push:
- Formal pre-qualification (not pre-approval — don't hard pull until ready)
- Confirm closing attorney / title company
- Set closing date assumption

### 4. Pre-Qual Checklist
Documents tenant-buyer needs to gather:
- [ ] 2 years W2s or 2 years tax returns (self-employed)
- [ ] 30 days of paystubs
- [ ] 2 months bank statements (all accounts)
- [ ] Photo ID
- [ ] SS number for credit pull
- [ ] Proof of rent credits earned (your letter)
- [ ] Copy of lease-option agreement
- [ ] Option strike price confirmation letter

### 5. Extension / Default Decision Framework
If buyer won't be ready by expiration:
```
Option A: Extend the option (if seller/market allows)
  - How long? Typically 6-12 months
  - Cost: Usually a new option fee or rate adjustment
  - When to offer: If buyer has 620+ score and just needs more time

Option B: Convert to Month-to-Month
  - Continue renting, offer to structure new option in 12 months
  - Only if property cash flows and you're not urgent to close

Option C: Non-Exercise / Default
  - Option fee earned (non-refundable)
  - Credits forfeited per contract
  - Begin re-marketing process (Skill #134 handles this)
```

## Example Workflow
```
User: "6 months left on Oak Ave option — start the pipeline for Marcus Webb"

Marcus: 

Kicking off the Tenant-Buyer Financing Pipeline for Marcus Webb at 456 Oak Ave.

Option expires: March 15, 2026 — 183 days away.
Strike price: $230,000 | Credits earned: $4,500

To build the action plan, I need:
1. Marcus Webb's current credit score (or ballpark)?
2. Gross monthly income?
3. Any major debts (car, student loans, credit cards)?

Once I have that, I'll give you the mortgage readiness assessment and 
draft the Week 1 email to send Marcus.
```

## Integration Points
- **Skill #134** (Lease-Option Manager): Triggers this skill at 6-month mark
- **Skill #136** (Creative Finance Portfolio Dashboard): Tracks pipeline status
- **Skill #138** (Creative Finance Seller Conversation Scripts): If tenant-buyer needs coaching on how to talk to lenders
- **Skill #77 / #73**: Reference for original deal structure and credit terms
