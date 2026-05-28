# Contract Clause Extractor — Skill #29

## Description
Upload any purchase agreement and get a clean summary of every key term in plain English. Flags non-standard clauses, risky provisions, and anything that differs from your normal deal structure. Works on contracts you're receiving (buyer review) and contracts you've sent (audit trail).

## When to Use
- You received a contract from a seller or their agent and want to know what you're signing
- You want to quickly extract terms for your CRM or deal tracker
- You're reviewing a wholesale deal from another investor
- You have a stack of contracts to audit and can't read every word of each one
- You need to brief Jake on a contract without him reading the full document

## Inputs
- PDF or DOCX of purchase agreement (or paste the text)
- Deal type context (wholesale, sub-to, seller finance, cash purchase, listed deal)
- Your standard terms for comparison (optional — improves flagging)

## Outputs
- Key terms summary (plain English)
- Clause risk flags
- Comparison to your standard deal structure
- Action items before signing
- CRM-ready data extract

---

## Key Terms Extracted

### Financial Terms
- Purchase price
- Earnest money (amount, held by, at-risk date)
- Down payment (if any)
- Financed amount (if seller finance)
- Assignment fee language (wholesale)
- Credits or concessions

### Timeline Terms
- Effective date
- Inspection period (length + type)
- Due diligence period
- Financing contingency deadline
- Closing date
- Extension options / penalties

### Property Terms
- Property address + legal description
- Included personal property
- Excluded items
- Property condition (as-is vs. repair obligations)
- HOA disclosures

### Party Terms
- Buyer name(s) / entity
- Seller name(s) — all deed holders?
- Authorized signatories
- Assignment rights: "and/or assigns" present?

### Contingencies & Conditions
- Inspection contingency: waived or active?
- Financing contingency: present?
- Appraisal contingency: present?
- Sale contingency (selling existing home): present?
- Clear title requirement

### Default & Remedies
- What happens if buyer defaults? (EMD forfeited? Seller can sue?)
- What happens if seller defaults? (Return EMD only? Specific performance?)
- Liquidated damages clause: present?

---

## Risk Flags to Watch

### 🔴 High Risk
- `Specific Performance` clause — seller can force you to close even if you can't
- Non-refundable EMD with no contingencies
- Financing contingency waived but deal requires funding
- Missing "and/or assigns" language on a wholesale deal
- Seller not all deed holders (quit-claim issues)
- Closing date under 7 days with no extension language
- Arbitration clause that waives jury trial rights

### 🟡 Medium Risk
- Short inspection period (< 7 days) with no waiver confirmation
- No default remedy language (ambiguous enforcement)
- HOA transfer fees not addressed
- Prorations method not specified
- No title insurance requirement
- Possession date differs from closing date

### 🟢 Standard / Low Risk
- As-is addendum present
- EMD held by neutral title company
- Assignment rights explicitly granted
- 21-30 day closing timeline
- Lead paint disclosure for pre-1978 property

---

## Output Format

### Summary Card
```
CONTRACT SUMMARY — {Address}

PARTIES:
  Buyer: {buyer_name}
  Seller: {seller_name}

FINANCIAL:
  Purchase Price: ${price}
  Earnest Money: ${emd} (held by {holder}, at-risk: {date})
  Assignment: {yes/no}

TIMELINE:
  Effective Date: {date}
  Inspection Period: {days} days (expires {date})
  Closing Date: {date}
  Extension Option: {yes/no}

CONTINGENCIES:
  Inspection: {active/waived}
  Financing: {active/waived/N/A}
  Appraisal: {active/waived/N/A}

FLAGS:
  🔴 {list high-risk items}
  🟡 {list medium-risk items}
  🟢 {list standard items confirmed}

ACTION ITEMS:
  [ ] {action 1}
  [ ] {action 2}
  ...

RECOMMENDATION: {SIGN / REVIEW WITH ATTORNEY / DO NOT SIGN}
```

---

## How to Use

**Option 1 — File Upload:**
> "Extract the key terms from this contract" + attach PDF

**Option 2 — Paste Text:**
> "Here's a contract I need you to review: [paste text]"

**Option 3 — Specific Question:**
> "Does this contract have an assignment clause?"
> "What's the earnest money situation in this contract?"
> "Flag anything unusual in this purchase agreement"

---

## Comparison Mode
If you provide your standard terms, Marcus will flag any deviation:

**Your standard terms (configure once):**
- EMD: $1,000 (refundable during inspection)
- Inspection period: 10 business days
- Closing: 21 days
- Assignment: always required
- Buyer entity: RE Reset Investments LLC (or assigns)

Any contract that deviates from these defaults gets flagged automatically.

---

## CRM Data Extract (GHL / Notion Ready)
```json
{
  "address": "",
  "purchase_price": "",
  "earnest_money": "",
  "closing_date": "",
  "seller_name": "",
  "buyer_name": "",
  "assignment_rights": true/false,
  "inspection_period_days": "",
  "contingencies": [],
  "risk_flags": [],
  "contract_type": ""
}
```

Use this output to auto-populate deal records in GHL or Notion.

---

## Integration Map
- **Contract Auto-Generator (#28):** Complement — generate contracts, then audit them here
- **GHL Deal Pipeline:** Paste summary card into contact notes
- **Notion Deal Tracker:** Log key terms + flags on deal record
- **Google Drive:** Save summary PDF alongside original contract in `/Deals/{Address}/`

## Important Notes
- This skill identifies terms and flags risks — it does not provide legal advice
- Always have an attorney review contracts with 🔴 High Risk flags before signing
- Accuracy depends on OCR quality for scanned PDFs — prefer digital PDFs
- This tool is for review assistance only; do not rely on it as your sole due diligence
