# Skill: TREC Contract Auto-Generator (Texas) (#76)

## Description
Generate TREC-compliant real estate contracts for Texas transactions. Input deal details and this skill fills out TREC Form 1-4 (Residential Real Estate Purchase Contract) or TREC Form 9 (Unimproved Property Contract), auto-attaches required addenda (Lead Paint Disclosure, HOA Addendum, Third-Party Financing Addendum), and outputs a ready-to-sign document.

## Category
Operations & Compliance

## Trigger Phrases
- "generate TREC contract"
- "fill out TREC 1-4"
- "TREC purchase agreement"
- "Texas real estate contract"
- "contract for [address]"
- "write up a contract"

## Inputs Required
- Property address (full: street, city, state, ZIP)
- Purchase price
- Buyer name(s) and entity (if applicable)
- Seller name(s)
- Earnest money amount and title company
- Closing date (or estimated days to close)
- Financing type: cash / conventional / FHA / VA / owner finance
- HOA: yes/no (if yes, HOA name and monthly dues)
- Property built before 1978: yes/no (triggers Lead Paint addendum)
- Option period: days and option fee
- Special provisions or notes

## Outputs
- Filled TREC contract (docx format) ready for DocuSign/review
- Checklist of addenda required
- Summary paragraph of deal terms
- List of missing fields that need human input before signing

## Steps
1. Collect all inputs from Jake (prompt for any missing fields)
2. Identify correct TREC form:
   - Residential with structure → TREC 1-4 (One to Four Family Residential Contract)
   - Vacant land / unimproved → TREC 9 (Unimproved Property Contract)
3. Identify required addenda:
   - Property built before 1978 → Lead-Based Paint Addendum (TREC OP-L)
   - HOA exists → HOA Addendum (TREC OP-H)
   - Conventional/FHA/VA financing → Third Party Financing Addendum (TREC 40-9)
   - Owner finance → Seller Financing Addendum (TREC 26-8)
4. Generate filled contract (populate all standard fields)
5. Flag any non-standard terms for Jake's review
6. Output as .docx with cover note listing what was auto-filled vs. needs review
7. Upload to Drive → Rspur Team → Clawd Output

## Output Format
- `.docx` document (TREC contract + addenda)
- Cover note with deal summary
- Checklist: addenda attached, fields confirmed, missing items

## Example Prompt
"Generate a TREC contract for 4521 Oak St, Dallas TX 75201. Buyer: Rspur LLC. Seller: John Smith. Price: $145,000 cash. Closing in 21 days. $1,000 earnest money with Lone Star Title. 10-day option period, $100 option fee. Built 1965. No HOA."

## Notes
- Texas-specific: TREC forms are required for licensed agents; investors using them should have attorney review
- Always flag non-standard terms for Jake's legal review before executing
- For assignment deals, pair with skill #78 (Assignment Agreement Generator) after contract is signed
- Reference: trec.texas.gov for current form versions
