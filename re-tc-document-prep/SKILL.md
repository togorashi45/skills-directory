# TC Document Prep Automation — Skill #29

## Purpose
Auto-fill and generate real estate transaction documents: purchase agreements, addendums, amendments, assignments, and closing checklists. Reduces manual entry errors and TC time.

## When to Use
- Drafting a purchase agreement from deal details
- Generating an assignment of contract
- Creating an amendment or addendum (extension, price change, repair credit)
- Preparing a closing checklist package for title
- Creating a seller finance or sub-to addendum

---

## Supported Document Types

### 1. Purchase Agreement
Standard residential purchase agreement.

**Required fields:**
- Buyer name and entity
- Seller name
- Property address + legal description (from tax records)
- Purchase price
- Earnest money amount + who holds it
- Closing date
- Option period (TX) or inspection period
- Financing or all-cash
- Any inclusions / exclusions
- Special provisions

**Prompt:**
```
Generate a purchase agreement summary and variable fill-in for RE Reset.

Buyer: {buyer_name} / {buyer_entity}
Seller: {seller_name}
Property: {address} | Legal: {legal_description}
Purchase price: ${price}
Earnest money: ${emd} held by {holder}
Closing date: {date}
Option period: {days} days / Inspection: {days} days
Financing: {cash | conventional | hard money | seller finance}
Special provisions: {notes}

Output:
1. Summary of key terms (for TC review)
2. Variable list formatted for DocuSign / pdf fill-in
3. Any missing fields that need to be obtained
```

---

### 2. Assignment of Contract
Assign buyer's interest to a third-party buyer (wholesale assignment).

**Required fields:**
- Original buyer (assignor)
- New buyer (assignee)
- Property address
- Original contract date
- Assignment fee
- Closing date
- Assignee's entity and contact

**Prompt:**
```
Generate an assignment of contract.

Original contract: {date} | Property: {address}
Assignor (original buyer): {name} / {entity}
Assignee (new buyer): {name} / {entity}
Assignment fee: ${fee} (paid at closing by assignee)
Closing date: {date}

Output:
1. Assignment of contract document in plain language
2. Recitals, consideration clause, signature blocks
3. Closing instruction note for title company
```

---

### 3. Amendment / Addendum

**Types:**
- Closing date extension
- Price reduction / repair credit
- Inspection response (accept, reject, counter)
- Financing contingency waiver
- Special provisions addendum

**Prompt:**
```
Generate an amendment to an existing purchase agreement.

Original contract date: {date}
Property: {address}
Buyer: {buyer} | Seller: {seller}
Amendment type: {extension | price change | repair credit | other}
Amendment details: {description}
New terms: {what changes}

Output:
1. Amendment / addendum in proper legal format
2. Signature block for all parties
3. Note to TC confirming what replaces what in the original
```

---

### 4. Sub-To / Seller Finance Addendum
Attaches to the purchase agreement to memorialize creative finance terms.

**Sub-To Addendum fields:**
- Existing loan servicer
- Existing loan balance, rate, payment
- Acknowledgment that title transfers subject to existing debt
- Buyer's obligations

**Seller Finance Addendum fields:**
- Note amount
- Interest rate
- Monthly payment
- Term and balloon date
- Late fee
- Default provisions

**Prompt:**
```
Generate a creative finance addendum.

Type: {sub-to | seller finance | wrap}
Property: {address}
Buyer: {buyer} | Seller: {seller}

For sub-to:
- Servicer: {servicer}
- Existing balance: ${balance}
- Existing monthly payment: ${payment}
- Rate: {rate}%

For seller finance:
- Note amount: ${amount}
- Rate: {rate}%
- Monthly payment: ${payment}
- Term: {term} years | Balloon: {balloon_date}
- Late fee: ${late_fee} after {grace_period} days

Output: Full addendum with recitals, terms, signature block, and attorney referral note.
Note: Flag any provisions requiring state-specific legal review.
```

---

### 5. Closing Package Checklist
Document package for title company at closing.

```
Generate a closing package checklist for title.

Property: {address}
Transaction type: {type}
Buyer: {buyer} | Seller: {seller}
Title company: {company} | Escrow officer: {officer}
Closing date: {date}

Output:
1. Complete document list (what buyer provides, what seller provides, what TC provides)
2. Wire instruction verification steps (anti-fraud)
3. Day-of closing sequence
4. Post-closing actions (deed recording, distribute HUD, archive file)
```

---

## Document Storage Protocol
1. All documents saved to: Google Drive → Rspur Team → Deals → {Address}
2. Naming convention: `{Address}_{DocumentType}_{Date}.docx`
3. Share link with TC, Jake, and title company escrow officer

---

## Notes
- **Never draft promissory notes or deeds of trust without attorney review.** Use prompts to create a summary/term sheet; send to attorney for final drafting.
- For TX transactions, TREC forms are required for licensed activity. Use addendums to customize.
- Pair with Skill #26 (Intro Email) to send completed docs to parties
- Pair with Skill #25 (TC Workflow) for overall deal management
