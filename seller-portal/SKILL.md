# Skill: Seller Portal (Light) (#118)

## Description
A lightweight communication and update system for sub-to and seller-finance sellers who need periodic visibility into their property after selling. Keeps sellers informed, reduces "what's happening with my house?" calls, and maintains the trust relationship that's critical to creative finance deals. Use when onboarding a new sub-to seller, managing an existing creative finance portfolio, or building a scalable seller communication system.

**Triggers on:** seller portal, seller update, sub-to seller communication, seller transparency, seller check-in, creative finance seller management, monthly seller report

## Inputs
- **Seller name and contact:** Email, phone, mailing address
- **Property address:** Sold property address
- **Deal type:** Sub-to, seller finance, lease-option, wrap
- **Closing date:** When deal closed
- **Existing mortgage (sub-to):** Lender, balance, payment amount, payment due date
- **Communication preference:** Email, text, mail, or phone
- **Update frequency:** Monthly (recommended), quarterly, or on-demand
- **Payment status:** Current, deferred, or custom schedule

## Outputs
- Monthly seller update email/letter template
- Onboarding welcome letter (post-closing)
- Payment confirmation receipt
- Annual property summary report
- Seller FAQ document (handles common concerns proactively)
- Escalation response templates (for upset/concerned sellers)

## Steps

### Step 1 — Seller Onboarding (Post-Closing)
Send within 7 days of closing:

```
WELCOME LETTER PROMPT:
Write a warm, professional welcome letter to a seller who just sold their home via [deal type].

Seller: [name]
Property: [address]
Deal type: [sub-to / seller finance / lease-option]
Key points to cover:
- Thank them for trusting us with their home
- Explain how payments work (who pays, when, how)
- Explain what they'll see on their credit (sub-to: mortgage stays in their name temporarily)
- Give them one point of contact (Jake's name and number)
- Set expectations for communication frequency
- Address the #1 fear: "What if you stop paying?"
- Include FAQ sheet

Tone: reassuring, human, not corporate.
```

### Step 2 — Monthly Update Template
Send on the same day each month (1st or 15th recommended):

```
MONTHLY UPDATE PROMPT:
Write a short monthly update for a sub-to seller.

Seller: [name]
Property: [address]
Month: [month/year]
Payment status: [on time / early / note any delay and explanation]
Current mortgage balance (if available): $[amount]
Any maintenance or updates to mention: [yes/no — brief note]
Next payment date: [date]

Format: Short, friendly, 3-4 sentences max. Not a formal letter. Like a text from a professional.
```

Example output:
> "Hi [Seller Name], just a quick update on [address]. Your [Month] mortgage payment of $[amount] was made on [date] — you're all set. Property is in good shape. Nothing unusual to report. Talk soon, Jake."

### Step 3 — Payment Confirmation
After each payment (automated or manual):

```
PAYMENT RECEIPT PROMPT:
Generate a payment confirmation for a seller-finance or sub-to seller.

Seller: [name]
Property: [address]
Payment date: [date]
Amount paid: $[amount]
Applied to: [principal: $X | interest: $X | escrow: $X] (if seller finance)
Remaining balance (if seller finance): $[amount]
Next payment due: [date]

Format: Clean, simple receipt. Can be emailed or texted.
```

### Step 4 — Annual Summary
Send every 12 months on closing anniversary:

```
ANNUAL SUMMARY PROMPT:
Write an annual property summary for a creative finance seller.

Seller: [name]
Property: [address]
Deal type: [sub-to / seller finance]
Closing date: [date] — [X] year(s) ago
Total payments made this year: $[amount]
Current mortgage balance (sub-to) or loan balance (seller finance): $[amount]
Estimated property value (Zillow/Redfin estimate): $[amount]
Any significant events this year: [maintenance completed, refinance attempted, etc.]

Goal: Show stewardship. Demonstrate the property is being cared for and payments are being made. Reinforce their good decision to sell this way.
```

### Step 5 — Concern Response Templates
For common seller concerns:

**"I want to sell my note / get my money back"**
> "[Seller], totally understand. Let's talk through your options. Depending on where we are in the deal, we may be able to refinance you out or find a note buyer. Can we schedule a call this week?"

**"I saw my name is still on the mortgage"**
> "That's expected with how we structured this deal — it protects you, too. We're making every payment on time and this won't negatively affect you. [Include payment history.] When [X condition], we'll refinance the mortgage into our name. Any other questions?"

**"I'm not getting updates"**
> "So sorry about that — you should have been hearing from us monthly. Here's a summary of everything from the past [X] months. [Insert summary.] Going forward, you'll hear from us by the [date] of each month."

**"I need to verify payments are being made"**
> "Of course. Here's a record of every payment we've made since closing. [Attach payment log.] You can also call [servicer] at [number] and ask for payment history under account [last 4 digits]."

## Example Prompts

**Onboarding:**
> "Write a welcome letter for a sub-to seller. Seller is Mary Davis, property is 456 Oak St Dallas TX, we took over her mortgage of $1,240/mo to Mr. Cooper. She's nervous about her credit. Closing was last week."

**Monthly update:**
> "Write a quick monthly update for seller Tom Johnson. Property: 789 Elm Ave. Payment made on the 1st, on time, $987. Nothing to report."

**Escalation:**
> "Seller Sarah Brown is upset — she saw a late payment notice from the servicer. Our payment was 8 days late. Write a response that acknowledges the issue, explains what happened, and reassures her it won't happen again."

## Scripts

### seller-registry.md
Track all active sellers:
```
# Active Seller Registry
| Seller | Property | Deal Type | Closed | Next Update | Status |
|--------|----------|-----------|--------|-------------|--------|
| J. Smith | 123 Main | Sub-To | 2024-03 | 2026-04-01 | Current |
| M. Davis | 456 Oak  | S/F | 2025-01 | 2026-04-01 | Current |
```

### monthly-send-checklist.md
```
Monthly Seller Updates Checklist:
[ ] Pull payment confirmation from servicer/bank
[ ] Note any maintenance or property updates
[ ] Generate update using Step 2 prompt
[ ] Send via preferred channel (email/text/mail)
[ ] Log in seller registry (last contact date)
[ ] Check for any reply / concern from last month
```

## Notes
- Sub-to sellers are the most sensitive relationship in creative finance. One bad experience = lawsuit or "I'm calling the lender."
- Consistency beats perfection. A short monthly text beats a long quarterly letter.
- For seller-finance sellers: send payment receipts same day as payment — don't make them wonder.
- Keep a log of every communication. If dispute arises, you need paper trail.
- For sellers who move: update mailing address annually. Returned mail = disengaged seller = risk.
- Never ghost a seller. If you're late on a payment, call before they notice, not after.

## Related Skills
- `escrow-change-alert` — catch escrow issues before sellers hear from the servicer first
- `poa-expiration-tracker` — manage signing authority on sub-to portfolio
- `tc-creative-finance` — transaction coordination for creative finance closings
- `sub-to-deal-analyzer` — deal analysis and structure for subject-to acquisitions
