# Skill: Double-Close Compliance Checker (#79)

## Description
Get state-specific guidance on double-close (simultaneous or sequential close) transactions. Input the state, deal structure, and funding source — this skill advises on whether simultaneous vs. sequential close is appropriate, funding requirements, mandatory disclosures, title company requirements, and common legal pitfalls to avoid.

## Category
Operations & Compliance

## Trigger Phrases
- "double close compliance"
- "can I double close in [state]"
- "simultaneous close"
- "back-to-back close"
- "transactional funding"
- "double close requirements"
- "is double closing legal"
- "A-to-B B-to-C close"

## Inputs Required
- State (required — laws vary significantly by state)
- Deal structure: simultaneous vs. sequential close
- Funding source for A-B leg: transactional funding / private money / own cash / seller carryback
- Funding source for B-C leg: end buyer's cash / conventional loan / hard money
- End buyer financing type (cash, financed, FHA/VA)
- Title company preference (do they allow double closes?)

## Outputs
- Compliance summary for the specific state
- Recommended close structure (simultaneous vs. sequential + why)
- Disclosure requirements checklist
- Title company talking points
- Red flags to watch for
- Recommended next step

## Steps
1. Identify the state
2. Pull state-specific double-close rules
3. Analyze funding source compatibility:
   - Simultaneous close requires transactional funding OR cash for A-B leg
   - FHA/VA end buyers prohibit same-day closes (must do sequential, 90-day seasoning)
   - Some lenders require 90+ days of title seasoning before refinancing
4. Check title company requirements:
   - Many TX title companies allow same-day closes with transactional funding
   - Some require full disclosure of assignment fee
   - Some won't do double closes at all
5. Generate compliance checklist
6. Flag deal-killers (e.g., FHA buyer, uncooperative title company)
7. Recommend whether to double close or assign instead

## State Reference: Texas
- **Legal:** Yes, double closes are legal in Texas
- **Simultaneous close:** Allowed; transactional funding typically used for A-B leg
- **Sequential close:** Allowed; record A-B deed, then B-C deed (usually same day)
- **FHA/VA buyers:** Cannot do simultaneous; must season title 90 days
- **Disclosure:** No state law requiring disclosure of assignment fee, but title companies may ask
- **Transactional funders:** Many active in DFW market; typical cost 1-2% of A-B price
- **Common issue:** Seller sees HUD-1 and assignment fee — mitigate with sequential close + separate title companies for A-B vs. B-C if needed

## State Reference: Colorado
- **Legal:** Yes, double closes are legal
- **Simultaneous close:** Allowed with proper funding
- **FHA/VA buyers:** Same 90-day seasoning restriction applies
- **Disclosure:** Colorado requires written disclosure if acting as principal in transaction
- **Note:** CO has stricter "acting as agent" rules — ensure Rspur LLC is always principal, not agent

## Decision Framework
```
Does end buyer use FHA/VA?
  → YES: Cannot simultaneous close. Use sequential (different days).
  
Does seller object to assignment?
  → YES: Use double close to hide assignment fee.
  
Does seller prefer assignment transparency?
  → YES: Consider straight assignment (cheaper, simpler).
  
Will title company cooperate?
  → NO: Find a different title company or use sequential close.
```

## Example Prompt
"Can I double close in Texas? My seller is motivated but doesn't know I'm wholesaling. End buyer is paying cash. I want to close both on the same day. Transactional funding available."

## Notes
- This skill provides educational guidance, not legal advice
- Always have Jake's attorney review novel structures before executing
- Transactional funding contacts for DFW: Jake should have established relationships
- Keep this skill updated as state laws and title company policies change
- If end buyer is using a lender, confirm lender's seasoning/flip restrictions before proceeding
