# privacy-checker

**Skill #69 — Deal Privacy Checker**

Identify personally identifiable information (PII) in real estate documents and recommend redaction or handling strategies. Protects buyers, sellers, and investors from accidental data exposure in shared documents, marketing materials, and deal packages.

## Trigger Phrases
- "Check this document for PII"
- "Is there any sensitive info in this contract?"
- "Can I share this deal package with my buyers?"
- "Redact this before I send it"
- "Privacy check on this document"
- "Does this have anything I shouldn't share?"

## Inputs
- Document text or uploaded file (contract, title report, settlement statement, deal package, marketing flyer)
- Intended recipient (cash buyer, agent, partner, title company, lender)
- Use context (will this be shared publicly, with verified buyers only, or internally only?)

## Outputs
- List of identified PII with location in document
- Risk classification for each item (High / Medium / Low)
- Redaction recommendations
- Cleaned document summary (fields to remove/mask)
- Data handling checklist for the deal

## Steps

### Step 1: Scan for PII Categories

**High Risk — Always Redact Before Public Sharing:**
- Social Security Numbers (SSN/EIN of individuals)
- Bank account numbers / routing numbers
- Date of birth
- Driver's license numbers
- Passport numbers
- Full financial statements with account details
- Mortgage account numbers (seller's existing loan)

**Medium Risk — Redact Based on Recipient:**
- Seller's full name (may redact in buyer marketing)
- Seller's current address
- Seller's phone number / email
- Seller's marital status / family situation
- Loan payoff amounts
- Purchase price (if confidential)
- Seller's outstanding liens / judgment details

**Low Risk — Context Dependent:**
- Property address (usually okay to share)
- Buyer's name (for assignments — check with title)
- Closing date
- Earnest money amount
- General deal terms

### Step 2: Flag Specific PII Types by Document

**Purchase Contract:**
- Seller name, address, contact info
- Buyer name (if assigning — partial redact)
- Earnest money account details
- Financing terms / lender info

**Title Commitment / Title Report:**
- Prior owner chains (names, SSNs sometimes appear)
- Existing mortgage lender + account numbers
- Lien holder names and amounts
- Legal descriptions (generally safe but confirm)

**Settlement Statement (HUD-1 / ALTA):**
- All financial account numbers
- SSNs (appear on some older HUDs)
- Seller net proceeds
- Loan payoff details

**Deal Package (sent to cash buyers):**
- Remove seller contact info entirely
- Remove any financial account details
- Keep: address, ARV, asking price, photos, repair estimates

**LOI / Assignment Agreement:**
- Assignment fee (between wholesaler and buyer — keep internal)
- Seller's name (may redact)
- Chain of title complications

### Step 3: Output PII Report

Format the report as:

```
PRIVACY SCAN RESULTS
Document: [Document Name]
Intended Recipient: [Recipient Type]

HIGH RISK ITEMS (Must Redact):
- [Line/Section]: [Data Type] — [Example/Preview]

MEDIUM RISK ITEMS (Redact if sharing externally):
- [Line/Section]: [Data Type] — [Example/Preview]

LOW RISK ITEMS (Review before sharing):
- [Line/Section]: [Data Type] — [Example/Preview]

RECOMMENDATION: [Safe to share / Redact marked items / Do not share]
```

### Step 4: Generate Data Handling Checklist

```
DATA HANDLING CHECKLIST — [Deal Address]

Before sharing externally:
[ ] Remove all SSNs and account numbers
[ ] Remove seller personal contact info
[ ] Redact existing mortgage account numbers
[ ] Remove settlement statement financial details
[ ] Strip metadata from PDFs (file > properties)
[ ] Use secure file sharing (not unencrypted email for sensitive docs)
[ ] Verify recipient is a vetted buyer (signed NDA if applicable)

For internal use only:
[ ] Store sensitive docs in secure folder (Drive with restricted access)
[ ] Do not screenshot or forward seller financials
[ ] Shred physical copies after closing
```

## Example Prompts

### Quick PII Scan
```
I'm about to email this deal package to my cash buyer list. Can you check it for any sensitive info I shouldn't be sharing?

[paste document text]
```

### Contract Privacy Review
```
Here's a purchase agreement. I want to send the first 3 pages to my title company. Flag anything I should remove first.
```

### Post-Closing Document Cleanup
```
The deal just closed. I want to archive these documents. What PII should I strip from the digital copies before storing in a shared Drive folder?
```

## Scripts

### PII Scanner Prompt Template
```
Review the following document for personally identifiable information (PII). 

For each piece of PII found:
1. Identify the type (SSN, account number, personal contact info, financial data, etc.)
2. Rate the risk: HIGH (must redact), MEDIUM (redact if sharing externally), LOW (context-dependent)
3. Quote the approximate location (paragraph, section, line number if possible)
4. Recommend action: Redact | Mask | Keep | Flag for review

Document:
[PASTE DOCUMENT HERE]

Recipient: [WHO WILL RECEIVE THIS]
Purpose: [WHY ARE THEY RECEIVING IT]
```

### Quick Redaction List
After scanning, output a simple list:
```
REDACT BEFORE SENDING:
1. Seller SSN (Section 3, Line 2)
2. Seller bank account (Exhibit B)
3. Existing mortgage account number (Title Commitment, Schedule B)
4. Seller's date of birth (Seller disclosure, Page 2)
```

## Notes
- This skill provides practical guidance — not legal advice
- Some states have specific real estate data privacy laws (California CCPA applies to consumer data)
- RESPA governs what can be shared with settlement service providers
- Always get buyer NDAs before sharing deal specifics with non-vetted buyers
