# Creative Finance TC Coordination — Skill #27

## Description
Specialized transaction coordinator workflow for non-traditional deal structures — subject-to existing financing, seller finance, wrap mortgages, and hybrid arrangements. Generates deal-type-specific checklists, lender/servicer notification templates, and compliance checkpoints that go beyond standard cash or hard money TC workflows.

Use when: a deal involves subject-to, seller finance, a wrap mortgage, or any structure where the title does not transfer free-and-clear to a new conventional mortgage.

## Inputs
- Property address
- Deal type: `sub-to` | `seller-finance` | `wrap` | `hybrid`
- Existing loan details (if sub-to or wrap): lender name, loan balance, interest rate, monthly payment, servicer name
- Seller name and contact
- Buyer name/entity and contact
- Title company name and contact (must be experienced with creative deals — confirm upfront)
- Closing attorney (if required by state)
- Contract date
- Target closing date
- Insurance plan (sub-to: buyer takes over policy OR new policy naming seller as additional insured)
- Any special terms (balloon date, seller carryback amount, due-on-sale waiver, etc.)

## Outputs
- Creative finance open-to-close checklist (milestone list tailored to deal type)
- Lender/servicer notification letter (sub-to deals)
- Seller finance promissory note outline + closing checklist
- Wrap mortgage coordination checklist
- Due-diligence questions for title company
- Party intro email body (integrates with Skill #26 — TC Intro Email)

## Trigger Phrases
- "creative finance TC checklist for [address]"
- "sub-to closing checklist"
- "seller finance transaction coordinator"
- "wrap mortgage TC coordination"
- "creative deal workflow"

---

## Steps

### Step 1 — Identify the Deal Structure
Start by confirming the structure:

> "Generate a creative finance TC checklist for [address]. Deal type: [sub-to / seller finance / wrap / hybrid]. Closing date: [date]. Existing loan: [lender, balance, rate, servicer]. Parties: Buyer — [name/entity], Seller — [name], Title — [company + contact]."

### Step 2 — Generate the Milestone Checklist

Marcus will output a numbered checklist specific to the deal type. See below for each structure.

---

#### Subject-To (Sub-To) Checklist
1. Confirm title company is experienced with sub-to transactions
2. Pull existing mortgage statement — confirm balance, rate, payment, servicer
3. Order title search — check for HOA liens, IRS liens, mechanic's liens
4. Verify insurance: buyer adds new policy or is added to seller's policy
5. Prepare subject-to purchase and sale agreement (addendum with full disclosure)
6. Seller signs Authorization to Release Loan Information (to servicer)
7. Confirm due-on-sale clause status — document seller's acknowledgment
8. Prepare deed (warranty or quitclaim depending on state + title co requirement)
9. Set up payment processing: servicer portal login transfer OR third-party servicer (e.g., DoD, National Loan Servicer)
10. Send lender/servicer notification letter (template in scripts/)
11. Closing appointment set with title
12. Deed recorded — confirm with county recorder
13. Seller notified: deal closed, deed recorded, servicer updated
14. File all closing docs in deal folder
15. Set calendar reminder: 12-month check-in (loan balance, insurance, tax status)

---

#### Seller Finance Checklist
1. Confirm deal terms: purchase price, down payment, interest rate, amortization, balloon date
2. Confirm title company can handle seller-financed closings (or use closing attorney)
3. Order title search + title insurance (owner's + lender's policy on seller note)
4. Draft or review promissory note (see scripts/seller-finance-note-outline.md)
5. Draft or review deed of trust / mortgage (secures the note)
6. Prepare closing disclosure (HUD-1 or equivalent)
7. Confirm IRS installment sale treatment if applicable (seller's CPA to advise)
8. Confirm any balloon date disclosures are in writing and buyer acknowledges
9. Closing appointment set with title / attorney
10. Deed and deed of trust recorded
11. Seller receives original promissory note — copy to buyer and file
12. Set calendar reminder: first payment due date + balloon date
13. File all closing docs

---

#### Wrap Mortgage Checklist
1. Confirm state allows wrap mortgages (check with closing attorney)
2. Pull underlying loan details: servicer, balance, rate, monthly P&I
3. Confirm all-inclusive trust deed (AITD) or wrap note is prepared
4. Title company orders title search — confirm no liens that would block wrap
5. Confirm title insurance position (some title cos won't insure wraps — know in advance)
6. Seller and buyer sign wrap note + AITD
7. Set up wrap payment collection: buyer pays seller (or loan servicer), seller pays underlying
8. Recommend third-party servicer for wrap collection to protect both parties
9. Confirm recording plan: deed recorded, AITD recorded
10. Seller retains original wrap note
11. Set calendar reminder: monitor underlying loan performance monthly

---

### Step 3 — Send Lender/Servicer Notification (Sub-To)

Use the template in `scripts/servicer-notification-letter.md`. Fill in:
- Servicer name and address
- Loan number
- Property address
- New buyer's name and entity
- Request for: payment address update, online portal access transfer, insurance contact update

> "Draft a servicer notification letter for [lender/servicer] for the sub-to purchase of [address]. Loan #[number]. New buyer: [name/entity]. Seller: [name]."

---

### Step 4 — Due Diligence Questions for Title Company

Before opening escrow on any creative finance deal, confirm:

> "Give me the due diligence question checklist to qualify a title company for a [sub-to / seller finance / wrap] transaction at [address]."

Marcus will generate 8-12 qualifying questions covering: experience with creative structures, insurance requirements, recording process, and any state-specific requirements.

---

### Step 5 — Compliance & Risk Checkpoints

Marcus will flag the following on every creative deal:
- **Due-on-sale clause**: Seller must understand risk; document with signed disclosure
- **Insurance gap**: Sub-to properties must have continuous coverage; never let it lapse
- **Loan status**: Verify no missed payments before sub-to close
- **Recording**: Deed must be recorded promptly — do not delay
- **State-specific laws**: Some states restrict wraps or require specific language — flag for attorney review

---

## Example Prompts

```
"Generate a sub-to closing checklist for 4821 Elm St, Lubbock TX. Closing date: April 15, 2026. 
Existing loan: Wells Fargo, balance $87,000, 3.75%, servicer: BSI Financial. 
Buyer: RE Reset Holdings LLC. Seller: Tom & Linda Garcia. Title: First American."

"Draft a servicer notification letter for BSI Financial for 4821 Elm St.
Loan #1234567. Transferring to RE Reset Holdings LLC."

"What questions should I ask a title company before opening escrow on a sub-to deal?"

"Give me the seller finance closing checklist for 210 Oak Ave. 
Purchase price $145K, seller carry $120K, 7%, 30yr amort, 5yr balloon. Closing April 30."
```

---

## RMLO & Dodd-Frank Notes (from tc-creative-finance)

**Seller Finance:**
- RMLO (Residential Mortgage Loan Originator) may be required if seller is not exempt
- Texas: Dodd-Frank exemption applies to individual sellers (not dealers)
- Third-party servicers recommended: LOANADMIN, AmeriNote Servicing, Dovenmuehle

**Wrap Mortgage:**
- State-specific — confirm state allows wraps before proceeding
- Land trust or LLC structure if used for privacy
- All-Inclusive Deed of Trust (AITD) in applicable states

**Red flags to watch:**
- Seller is a regular dealer in seller finance (may trigger RMLO requirements)
- No attorney review of note — always recommend
- Balloon date too short for buyer to refinance
- Contractor claims inspection waived — get it in writing

## Recommended Resources
- Sub-to servicer authorization: SubTo.com templates
- RMLO exemption rules: vary by state
- Phil Gore: handles curative title and creative finance for RE Reset (see PROFILE.md)

## Integration
- **Skill #25 (TC Workflow Dashboard)**: Use sub-to/seller finance checklists as the milestone template
- **Skill #26 (TC Intro Email)**: Add creative deal structure note in special terms field
- **Skill #28 (Closing Checklist)**: Sub-to and seller finance options built into deal-type selector

## Notes
- Always recommend buyer and seller each have independent legal counsel on creative deals
- Creative finance transactions have higher complexity — build in extra buffer time (2-3 extra weeks)
- Insurance is the #1 risk on sub-to deals — address it on day one, not closing day
