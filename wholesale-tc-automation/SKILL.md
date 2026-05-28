# Skill: Wholesale TC Automation System (#77)

## Description
Automate the transaction coordinator (TC) workflow for wholesale real estate deals. From signed contract to closing: auto-creates a Google Drive deal folder, sends the title company intro email, tracks earnest money deposit, manages all critical deadlines, and provides a deal status checklist. Replaces a human TC for straightforward wholesale transactions.

## Category
Operations & Compliance

## Trigger Phrases
- "set up TC for this deal"
- "start the TC process"
- "deal is under contract"
- "new wholesale deal"
- "start transaction coordination"
- "set up my deal folder"

## Inputs Required
- Property address
- Buyer and seller names
- Purchase price
- Title company name and contact (escrow officer)
- Closing date
- Earnest money amount and due date
- Option period end date (if applicable)
- Any special deadlines (inspection, financing contingency, etc.)
- Assignment fee (if wholesaling to end buyer)
- End buyer name (if known)

## Outputs
- Google Drive folder created at: Rspur Team / Active Deals / [Address]
- Title intro email draft (ready to send from jake@rspur.com)
- Deadline tracker table (all critical dates with days remaining)
- Deal checklist (what's done, what's pending)
- Weekly status update template

## Steps
1. Collect deal details
2. Create Google Drive folder structure:
   - `/Active Deals/[Address]/`
   - Subfolders: `Contracts`, `Title Docs`, `Photos`, `Comps`, `Correspondence`
3. Draft title company intro email with:
   - Purchase contract attached (or noted to follow)
   - Buyer/seller info
   - Closing date
   - Earnest money amount and wire instructions request
4. Build deadline tracker with all critical dates:
   - EMD due date
   - Option period expiration
   - Inspection deadline
   - Financing deadline (if applicable)
   - Closing date
   - Assignment fee collection date
5. Generate deal checklist
6. Set calendar reminders for 3-day warnings on each deadline
7. Output summary in chat + store deal file in Drive

## Output Format
- Drive folder (created via gog drive)
- Email draft (Gmail Drafts via gog gmail)
- Deadline tracker table
- Deal checklist

## Deadline Tracker Template
| Milestone | Due Date | Days Left | Status |
|-----------|----------|-----------|--------|
| Earnest Money Due | [date] | [N] | Pending |
| Option Period Expires | [date] | [N] | Pending |
| Title Commitment | [date] | [N] | Pending |
| Assignment Executed | [date] | [N] | Pending |
| Closing | [date] | [N] | Pending |

## Example Prompt
"Set up TC for 1234 Maple Ave, Garland TX 75040. Seller: Mike Davis. Buyer: Rspur LLC. Price: $165,000. Title: Lone Star Title, contact Sarah Jones. Closing March 30. EMD $1,000 due today. 7-day option expires March 10. Assigning to end buyer TBD."

## Notes
- Title intro email must be reviewed by Jake before sending (applies to all external emails)
- Keep deal folder structure consistent across all deals for easy retrieval
- For deals with complex title issues, flag for Jake + consider hiring a human TC
- Pair with skill #78 (Assignment Agreement Generator) when assigning to end buyer
