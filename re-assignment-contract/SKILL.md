# Assignment Contract Generator (#37)

## Description
Generate assignment of contract documents for wholesale deals. Given the original contract details and the end buyer's information, this skill produces a complete assignment agreement and calculates the assignment fee.

## Use When
- Wholesaling a property and assigning your equitable interest to a cash buyer
- Need to document the assignment fee and terms clearly
- Want to ensure the assignment is properly structured to protect both parties
- Double-closing or co-wholesale deal where assignment is step one

## Inputs
- Original purchase contract: property address, seller name, original buyer (you/your entity), original purchase price, closing date
- Assignee (end buyer) name and entity
- Assignment fee (or desired spread)
- Any special terms (assignee inspection rights, earnest money handling, etc.)
- State

## Outputs
- Complete assignment of contract document
- Assignment fee / spread calculation summary
- Instructions for title company

## Steps
1. Confirm you have the original contract details
2. Get assignee information
3. Calculate or confirm assignment fee
4. Generate assignment document
5. Provide title company instructions

## Assignment Fee / Spread Calculator

**Standard Wholesale:**
- Original contract price: $[X]
- Assignment to end buyer at: $[Y]
- Assignment fee: $[Y - X]

**Example:**
- Under contract at: $120,000
- End buyer paying: $145,000
- Your assignment fee: $25,000

**Co-Wholesale Split:**
> "I'm co-wholesaling with a partner. My contract is at $110,000, we're selling to buyer at $135,000. We agreed to split 60/40. Calculate each party's share."
- Total fee: $25,000
- Partner A (60%): $15,000
- Partner B (40%): $10,000

## Assignment Document Template

---

**ASSIGNMENT OF REAL ESTATE PURCHASE CONTRACT**

Date: [DATE]

**Assignor:** [YOUR NAME / ENTITY]
**Assignee:** [END BUYER NAME / ENTITY]

**Property:** [ADDRESS]

**Original Contract Date:** [DATE]
**Original Purchase Price:** $[AMOUNT]
**Original Closing Date:** [DATE]

**Assignment Fee:** $[AMOUNT], payable at closing

Assignor hereby assigns all rights, title, and interest in and to the above-referenced Purchase and Sale Agreement to Assignee. Assignee accepts this assignment and agrees to be bound by all terms and conditions of the original contract.

Assignor represents that the original contract is in full force and effect, that Assignor has not defaulted under the contract, and that Assignor has the full right to assign this contract.

Assignee acknowledges that they have reviewed the original purchase contract and accept all terms therein.

**Earnest Money:** [Assignee to deposit / Earnest money transfers to Assignee / Held by Title Company per original terms]

**Assignment Fee Payment:** Assignment fee of $[AMOUNT] to be paid to Assignor at closing through escrow/title.

ASSIGNOR: _________________________ Date: _______
[Name / Entity]

ASSIGNEE: _________________________ Date: _______
[Name / Entity]

---

## Buyer/Seller Field Mapper

When you have raw deal notes, extract:

| Field | Source |
|-------|--------|
| Assignor | Original buyer on contract (you/your LLC) |
| Assignee | Your end cash buyer |
| Property Address | From original contract |
| Original Price | What you contracted to buy at |
| Assignment Price | What end buyer is paying |
| Assignment Fee | Difference (your profit) |
| Closing Date | Must match or update original contract |
| Earnest Money | Clarify who holds and what happens |

## Title Company Instructions Template

> "We have an assignment of contract for [address]. The original buyer [Assignor Name] is assigning their equitable interest to [Assignee Name]. The assignment fee of $[X] should be paid to [Assignor / Entity] through escrow at closing. Please confirm you can handle this and send closing instructions to both parties."

## Example Prompts

**Basic assignment:**
> "Generate an assignment contract. I have 123 Main St under contract at $95,000. Selling to Cash Buyer LLC for $118,000. My entity is Rspur Acquisitions LLC. Close date is April 15."

**With split:**
> "Co-wholesale assignment. Me and my partner Jake both need to be listed as assignors. Property at $140,000, buyer paying $165,000. 50/50 split."

## Notes
- Some purchase contracts have anti-assignment clauses — check before assigning
- If contract prohibits assignment, consider a double close instead
- In a double close: Assignor buys from seller (A-B transaction), then immediately sells to end buyer (B-C transaction) — requires two closings and two sets of closing costs
- Always disclose you are assigning your equitable interest, not acting as a licensed agent (unless licensed)
- Texas: Assignments are legal and common. Disclose if you are a licensed agent.
