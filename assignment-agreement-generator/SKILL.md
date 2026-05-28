# Skill: Assignment Agreement Generator (#78)

## Description
Generate a complete assignment of contract agreement for wholesale real estate deals. Input seller, buyer, and assignment fee details — this skill produces a professional assignment agreement, prepares it for e-signature, and logs the deal in GHL CRM. Designed for Texas wholesale transactions.

## Category
Operations & Compliance

## Trigger Phrases
- "generate assignment agreement"
- "create assignment contract"
- "assignment for this deal"
- "write up the assignment"
- "I'm assigning this deal"
- "wholesale assignment"

## Inputs Required
- Property address (full)
- Assignor name (seller of assignment = Rspur LLC or Jake McKinney)
- Assignee name (end buyer / new buyer)
- Original purchase price (from contract)
- Assignment fee / wholesale fee
- Total purchase price for assignee (original price + assignment fee)
- Original contract date
- Closing date
- Title company name
- Special terms or conditions (if any)

## Outputs
- Assignment of contract agreement (.docx, ready for e-signature)
- DocuSign cover note with signing instructions
- Deal summary for CRM entry
- GHL pipeline update (moves deal to appropriate stage)

## Steps
1. Collect all required inputs (prompt for missing fields)
2. Draft assignment agreement with:
   - Recitals: original contract reference, property description
   - Assignment: Assignor assigns all rights to Assignee
   - Consideration: assignment fee terms (paid at closing via title company)
   - Closing instructions: title company and date
   - Representations: Assignor warrants contract is in full force
   - Counterpart signatures: Assignor and Assignee
3. Format as .docx with professional header
4. Prepare DocuSign sending instructions (who signs first, signing order)
5. Draft GHL CRM entry: contact record for Assignee + opportunity update
6. Upload agreement to Google Drive → Active Deals → [Address]
7. Present draft to Jake for review before sending

## Output Format
- `.docx` assignment agreement
- Signing instructions for DocuSign
- GHL entry note
- Drive upload confirmation

## Example Assignment Agreement Structure
```
ASSIGNMENT OF CONTRACT

This Assignment of Contract ("Assignment") is entered into as of [Date]
between:

ASSIGNOR: [Jake/Rspur LLC name and address]
ASSIGNEE: [End buyer name and address]

RECITALS:
Assignor is the Buyer under a Purchase Agreement dated [Original Contract Date]
for the property located at [Address] ("Property"), with a purchase price of
[$Original Price].

ASSIGNMENT:
For good and valuable consideration of $[Assignment Fee], the receipt of which
is hereby acknowledged, Assignor hereby assigns all right, title, and interest
in and to the above-referenced Purchase Agreement to Assignee.

ASSIGNEE agrees to:
1. Assume all obligations of Buyer under the original Purchase Agreement
2. Close on the Property on or before [Closing Date]
3. Pay Assignor the assignment fee of $[Assignment Fee] at closing via title company

...signatures...
```

## Example Prompt
"Generate an assignment agreement. Property: 4521 Oak St, Dallas TX 75201. Assigning to John Buyer. Original price: $145,000. My assignment fee: $15,000. Total for John: $160,000. Contract dated March 1. Closing March 25. Title: Lone Star Title."

## Notes
- Always present to Jake for review before sending to Assignee
- Assignment fee should be paid via title company (not directly) for clean paper trail
- Texas doesn't require license to wholesale, but double-closing has different rules (see skill #79)
- Store signed copy in Drive + GHL contact record
- Log assignment fee as revenue in bookkeeping once collected
