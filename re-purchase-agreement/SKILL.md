# Purchase Agreement Generator (#34)

## Description
Auto-fill a purchase agreement from deal details. Given property info, buyer/seller names, purchase price, financing terms, and key dates, this skill produces a complete, ready-to-review purchase agreement — either as a filled summary or a formatted document.

## Use When
- You have a deal under contract and need a purchase agreement drafted
- You want to pre-fill a state template from deal data
- You need to quickly document terms before formal paperwork

## Inputs
- Property address and legal description
- Buyer name(s) and entity (if applicable)
- Seller name(s)
- Purchase price
- Earnest money amount and who holds it
- Financing type (cash, conventional, hard money, seller finance, subject-to)
- Closing date / possession date
- Contingencies (inspection period, financing contingency, etc.)
- State (for clause variations)
- Any special terms

## Outputs
- Filled purchase agreement summary (all key fields populated)
- State-specific clause language recommendations
- A checklist of fields that still need confirmation

## Steps
1. Gather all inputs above from user
2. Ask: "What state is this property in?" if not provided
3. Apply state-specific requirements (e.g., Texas requires specific addenda, AZ uses AAR form, etc.)
4. Output a structured deal summary in clean table format
5. Flag any missing or ambiguous fields
6. Optionally generate a plain-English summary of the deal terms

## Example Prompts

**Basic:**
> "Generate a purchase agreement for 123 Main St, Lubbock TX 79401. Buyer: XYZ Holdings LLC. Seller: John Smith. Price: $185,000 cash. Earnest: $1,000 held by First American Title. Close in 21 days. 10-day inspection period."

**Creative Finance:**
> "Draft purchase agreement terms for a subject-to deal. Seller: Maria Gonzalez. Buyer: Rspur RE LLC. Address: 456 Oak Ave, Amarillo TX. Purchase price: $215,000. Existing loan balance: $167,000 at 3.25%. Buyer takes title subject to existing mortgage. No earnest money."

## State-Specific Clause Library

### Texas
- Buyer uses TREC 1-4 Family Residential Contract (Resale) for MLS transactions
- For wholesale/investor: Texas Real Estate Commission-compliant cash contract
- Third-party financing addendum required if not cash
- HOA addendum if applicable

### General Cash Offer Clauses
- "This is a cash transaction not contingent on financing"
- "Buyer has right to inspect property within [X] business days. If buyer terminates during inspection period, earnest money is fully refunded."
- "Property to be conveyed by general/special warranty deed, free and clear of all liens except..."

### Subject-To Clause
- "Buyer to take title subject to the existing mortgage held by [Lender], Account #[XXXX], with approximate balance of $[X] at [X]% interest rate. Seller makes no warranties regarding due-on-sale clause."

## Field Extractor Script
When given raw deal notes, extract these fields:
1. Property Address
2. Buyer Name + Entity
3. Seller Name
4. Purchase Price
5. Earnest Money + Holder
6. Close Date
7. Possession Date
8. Financing Type
9. Contingencies
10. State
11. Special Terms

## Notes
- Always recommend buyer have a real estate attorney review before signing
- For creative finance deals, flag any due-on-sale risk
- This skill generates terms and summaries — not legal documents. Final contracts should use state-approved forms or attorney-drafted agreements.
