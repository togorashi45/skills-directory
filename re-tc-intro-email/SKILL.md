# TC Intro Email Generator — Skill #182

## Purpose
Auto-generate professional intro emails to title companies, lenders, agents, and all parties at contract execution. Reduces TC time and ensures consistent, professional first impressions.

## When to Use
- When a new contract is executed and TC workflow is opened
- When a new party is added to a transaction (new lender, new agent, etc.)
- When re-opening communication with a stalled deal

---

## Input Required
Collect before generating:
- Property address
- Transaction type (wholesale / sub-to / seller finance / traditional)
- TC name and contact
- Buyer name and entity
- Seller name
- Title company name + escrow officer name + email
- Lender name + contact (if applicable)
- Buyer's agent name + email (if applicable)
- Seller's agent name + email (if applicable)
- Key dates: effective date, inspection end, closing date
- Special notes (creative finance details, assignment info, etc.)

---

## Prompt Template

```
You are a professional real estate transaction coordinator for RE Reset, a real estate investment company.

Write a clear, professional intro email to send to all parties on a new contract.

Tone: warm but businesslike. Short paragraphs. Easy to scan. No fluff.

Transaction details:
- Property: {address}
- Transaction type: {type}
- Buyer: {buyer_name} ({buyer_entity})
- Seller: {seller_name}
- TC: {tc_name} | {tc_email} | {tc_phone}
- Title company: {title_company} — Escrow Officer: {escrow_officer} ({escrow_email})
- Lender: {lender_name} ({lender_contact}) — [OMIT IF CASH]
- Key dates:
  - Effective Date: {effective_date}
  - Inspection Period Ends: {inspection_end}
  - Closing Date: {closing_date}
- Special notes: {notes}

Generate:
1. Email subject line
2. Email body with:
   - Brief intro (who TC is, role)
   - Summary of the deal
   - Key dates
   - Who to contact for what
   - Next steps / what to expect
3. A short BCC note to Jake summarizing the deal
```

---

## Email Templates by Recipient

### Title Company
Subject: New File — [Address] | Closing [Date]

Hi [Escrow Officer],

I'm [TC Name], transaction coordinator for RE Reset. I'm reaching out to open escrow on the above property.

Buyer: [Buyer Name] / [Entity]
Seller: [Seller Name]
Contract Price: $[Price]
Effective Date: [Date]
Closing Date: [Date]

I'll send the executed purchase agreement shortly. Please confirm receipt and let me know your requirements for opening escrow.

Key contacts:
- Buyer: [Contact]
- Seller: [Contact]
- TC (me): [Contact]

Looking forward to a smooth close.

[TC Name]
RE Reset

---

### Lender
Subject: New Purchase — [Address] | RE Reset

Hi [Loan Officer],

Opening a new file for your review. Here's the quick rundown:

Borrower: [Buyer Name]
Property: [Address]
Purchase Price: $[Price]
Target Close: [Date]

I'm the TC — I'll coordinate all documentation and scheduling on our end. Please send your needs list and I'll get it to the buyer immediately.

[TC Name]
RE Reset | [Contact]

---

### Agents (Buyer or Seller)
Subject: [Address] — Intro from TC | RE Reset

Hi [Agent Name],

I'm [TC Name], coordinating this transaction for RE Reset. I'll be your main point of contact through closing.

Here's a quick timeline:
- Inspection Period Ends: [Date]
- Closing: [Date]

If anything comes up on your end, reach out directly. I'll keep you updated on status and next steps.

[TC Name]
RE Reset | [Contact]

---

## Notes
- Always BCC jake@rspur.com on all outbound TC emails
- For sub-to or creative finance deals, include a brief note: "This is a creative finance transaction. Title is handling [X]."
- Pair with Skill #181 (tc-workflow-dashboard) to set up the full deal file after sending
