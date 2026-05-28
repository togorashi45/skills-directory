# Addendum Builder (#38)

## Description
Generate common real estate contract addenda based on deal scenario. Given the situation, select and populate the right addendum — inspection, financing, possession, repair, AS-IS, or custom. Works alongside the Purchase Agreement Generator.

## Use When
- Need to add terms to an existing purchase contract
- Modifying close date, possession date, or repair credits after negotiations
- Adding contingencies mid-transaction
- Documenting a seller concession or credit

## Inputs
- Addendum type (see list below)
- Original contract reference (address, parties, original contract date)
- Specific terms to add or modify

## Outputs
- Complete, ready-to-attach addendum
- Plain-English summary of what the addendum does
- Flagged risks or things to watch

## Addendum Types & Triggers

### 1. Inspection Contingency Addendum
Use when: Buyer wants inspection rights and/or ability to terminate or renegotiate based on findings.

Key fields:
- Inspection period length (e.g., 10 business days from execution)
- Who pays for inspection
- Termination rights (full refund of earnest money if terminated within period)
- Repair request deadline
- Seller response deadline

### 2. Financing Contingency Addendum
Use when: Buyer needs a loan and wants ability to terminate if financing falls through.

Key fields:
- Loan amount
- Loan type (conventional, FHA, VA, DSCR, hard money)
- Lender name (if known)
- Financing deadline
- Termination and earnest money refund terms

### 3. Possession / Leaseback Addendum
Use when: Seller needs to stay in property after closing, or buyer gets possession before closing.

Key fields:
- Possession date (if different from closing)
- Leaseback terms: daily rent rate, security deposit, duration
- Utility responsibility during leaseback
- Condition of property at surrender

### 4. Repair Addendum
Use when: Seller agrees to make repairs as condition of sale.

Key fields:
- Specific repairs (itemized list)
- Who performs repairs (licensed contractor required?)
- Deadline for completion
- Buyer's right to re-inspect
- What happens if repairs aren't completed (price reduction, termination, or escrow holdback)

### 5. AS-IS Addendum
Use when: Seller selling property in current condition, no repairs, no credits.

Key language:
- "Buyer accepts property in its current AS-IS condition"
- "Seller makes no representations or warranties regarding the condition of the property"
- "Buyer has had opportunity to inspect and accepts property based on their own investigation"
- Buyer's right to inspect and terminate (even AS-IS, buyer usually keeps inspection period)

### 6. Closing Date Extension Addendum
Use when: Original closing date can't be met and both parties agree to extend.

Key fields:
- New closing date
- Reason for extension (optional — lender delay, title issue, etc.)
- Any costs associated with extension
- Earnest money status during extension

### 7. Price Reduction Addendum
Use when: After inspection or appraisal, parties agree to reduce purchase price.

Key fields:
- Original purchase price
- Amended purchase price
- Reason (inspection findings, appraisal gap, etc.)
- Any changes to other terms as result

### 8. Earnest Money Addendum
Use when: Parties need to clarify or change earnest money terms.

Key fields:
- Amount (original vs. amended)
- Who holds (title company, broker, attorney)
- Deposit deadline
- Conditions for refund vs. forfeiture

### 9. Custom / Special Terms Addendum
Use when: Deal has unique terms not covered by standard addenda.

Format:
- Reference original contract
- State additional terms clearly in plain language
- Both parties initial each page

## Addendum Selector by Deal Scenario

| Scenario | Recommended Addendum |
|----------|---------------------|
| Cash buyer, AS-IS | AS-IS + Inspection (buyer terminates) |
| Financed buyer | Financing Contingency |
| Seller needs 60 days after close | Leaseback |
| Found issues on inspection | Repair or Price Reduction |
| Lender slow, need more time | Closing Date Extension |
| Creative finance deal | Custom / Special Terms |

## Example Prompts

**Inspection addendum:**
> "Generate an inspection contingency addendum. Contract dated March 15 for 456 Oak Ave. Buyer gets 10 business days to inspect, right to terminate for full earnest money refund. Seller has 5 days to respond to repair requests."

**Leaseback:**
> "Seller needs to stay 45 days after closing. Generate a leaseback addendum. Daily rate: $65/day. $2,000 security deposit. Seller responsible for all utilities during leaseback."

**Repair addendum:**
> "Seller agreed to fix the roof and replace the HVAC. Generate a repair addendum. Both repairs by licensed contractors, completed 5 days before closing. Buyer has right to re-inspect. If not completed, $15,000 price reduction instead."

**Price reduction:**
> "Inspection came back with $22,000 in repairs. Seller agreed to reduce price by $15,000. Generate an amendment reducing purchase price from $195,000 to $180,000."

## Notes
- All addenda should be signed by all parties on the original contract
- Addenda supersede conflicting terms in the original contract — be specific about which terms are being modified
- Number and date each addendum (Addendum A, B, C...)
- Keep a paper trail — every change to a contract should be documented in writing
