---
name: purchase-agreement-generator
description: "Generate residential purchase agreements with standard contingency language. Inputs: buyer/seller names, property address, purchase price, earnest money, closing date, contingencies, financing type. Outputs: complete formatted agreement ready for .docx conversion."
---

# Skill: Purchase Agreement Generator

## Purpose
Generate a complete, attorney-standard residential purchase agreement from deal inputs. Includes inspection, financing, appraisal, and title contingencies. Output is clean formatted text suitable for .docx conversion and signature.

## Inputs
Collect all of the following before generating:

| Field | Description | Example |
|-------|-------------|---------|
| `buyer_name` | Full legal name(s) of buyer(s) | "John A. Smith and Jane B. Smith" |
| `seller_name` | Full legal name(s) of seller(s) | "Robert T. Jones" |
| `property_address` | Full street address, city, state, zip | "1234 Elm Street, Denver, CO 80202" |
| `legal_description` | Lot/block or metes/bounds from county records | "Lot 4, Block 12, Sunrise Estates" |
| `purchase_price` | Total purchase price (numbers) | 385000 |
| `earnest_money` | EMD amount | 5000 |
| `earnest_money_deadline` | Days after execution to deliver EMD | 3 |
| `earnest_money_holder` | Who holds EMD | "ABC Title Company" |
| `closing_date` | Target closing date | "June 15, 2026" |
| `possession_date` | When buyer gets keys | "At closing" or specific date |
| `financing_type` | cash / conventional / FHA / VA / seller_finance / sub_to | "conventional" |
| `loan_amount` | If financed, loan amount | 308000 |
| `down_payment` | Down payment amount | 77000 |
| `loan_type_details` | Term, rate type, max rate | "30-year fixed, max rate 7.5%" |
| `contingencies` | List: inspection / financing / appraisal / title / sale_of_home | ["inspection","financing","appraisal","title"] |
| `inspection_deadline` | Days for inspection period | 10 |
| `financing_deadline` | Days to secure financing commitment | 21 |
| `appraisal_deadline` | Days for appraisal completion | 21 |
| `title_deadline` | Days for title review | 15 |
| `included_items` | Personal property included in sale | "Refrigerator, washer, dryer, window coverings" |
| `excluded_items` | Items NOT included | "Seller's dining room chandelier" |
| `closing_cost_split` | Who pays what | "Buyer pays buyer's closing costs; seller pays seller's closing costs" |
| `state` | State where property located | "Colorado" |
| `execution_date` | Date agreement is signed | "April 10, 2026" |
| `special_terms` | Any additional terms | "Sale contingent on seller finding replacement property within 30 days" |

## Process

1. **Collect all inputs.** Ask for any missing required fields before generating.
2. **Select contingency clauses** from the clause library below based on `contingencies` list.
3. **Select financing section** based on `financing_type`.
4. **Assemble the full agreement** using the template below, substituting all variables.
5. **Format for output** with proper section numbering and signature blocks.
6. **Flag any unusual terms** or missing information that could create legal risk.

## Output Format

Output the complete agreement as clean formatted text. Use this structure:

```
RESIDENTIAL PURCHASE AGREEMENT

[Full agreement text with all sections]

SIGNATURES
[Signature blocks]
```

After the agreement, provide:
- **Risk Notes**: Any unusual or missing terms
- **Next Steps**: What parties need to do before closing

---

## Agreement Template

```
RESIDENTIAL PURCHASE AGREEMENT

Date: [EXECUTION_DATE]

PARTIES

Buyer(s): [BUYER_NAME]
("Buyer")

Seller(s): [SELLER_NAME]
("Seller")

PROPERTY

The real property commonly known as [PROPERTY_ADDRESS], legally described as:
[LEGAL_DESCRIPTION]
(the "Property")

1. PURCHASE PRICE AND TERMS

1.1 Purchase Price. Buyer agrees to purchase and Seller agrees to sell the Property for the sum of [PURCHASE_PRICE WRITTEN OUT] Dollars ($[PURCHASE_PRICE]), payable as follows:

   (a) Earnest Money Deposit: $[EARNEST_MONEY] due within [EARNEST_MONEY_DEADLINE] business days of execution of this Agreement, to be held in trust by [EARNEST_MONEY_HOLDER].

   (b) Balance Due at Closing: The balance of the purchase price, plus or minus prorations and closing costs, to be paid at closing.

[FINANCING SECTION — insert applicable block below]

2. CLOSING

2.1 Closing Date. This transaction shall close on or before [CLOSING_DATE] ("Closing Date"), subject to extension as provided herein, at a location designated by [EARNEST_MONEY_HOLDER] or another mutually agreed location.

2.2 Possession. Seller shall deliver possession of the Property to Buyer [POSSESSION_DATE].

2.3 Closing Costs. [CLOSING_COST_SPLIT].

3. INCLUDED AND EXCLUDED ITEMS

3.1 Included Items. The following items are included in the purchase price and shall remain with the Property: [INCLUDED_ITEMS].

3.2 Excluded Items. The following items are excluded from this sale and shall be removed by Seller prior to closing: [EXCLUDED_ITEMS].

[CONTINGENCY SECTIONS — insert applicable blocks below]

[STANDARD CLAUSES — always included]

X. TITLE

X.1 Title Review Deadline. Seller shall cause a preliminary title commitment to be delivered to Buyer within [TITLE_DEADLINE] days of the execution date. Buyer shall have until the Title Review Deadline to review title and object to any encumbrances, exceptions, or defects.

X.2 Title Insurance. At closing, Seller shall provide Buyer with an owner's policy of title insurance in the amount of the purchase price, insuring Buyer's title subject only to matters approved in writing by Buyer.

X.3 Deed. Seller shall convey the Property to Buyer by General Warranty Deed, free and clear of all liens and encumbrances except those approved by Buyer.

X+1. PRORATIONS

Real property taxes, homeowner association fees, rents, and other recurring charges shall be prorated as of the date of closing. If the current year's taxes are not known, proration shall be based on the prior year's taxes.

X+2. CONDITION OF PROPERTY / AS-IS

[Select one — delete the other]

[NEGOTIATED REPAIRS VERSION:]
Seller warrants that all mechanical systems (HVAC, plumbing, electrical), appliances, and roof shall be in working condition at the time of closing. Seller agrees to complete the following repairs prior to closing: [AGREED REPAIRS OR "None"]. Buyer accepts the Property in its current condition subject to the inspection contingency set forth herein.

[AS-IS VERSION:]
Buyer acknowledges that Buyer is purchasing the Property in its current "AS-IS, WHERE-IS" condition, with all faults, and that Seller has made no representations or warranties regarding the condition of the Property. This provision does not limit Buyer's right to conduct inspections during the inspection period.

X+3. SELLER'S REPRESENTATIONS AND WARRANTIES

Seller represents and warrants that as of the date of closing:
   (a) Seller has full legal authority to sell the Property;
   (b) The Property is not subject to any unrecorded liens, encumbrances, or agreements that would materially affect Buyer's use and enjoyment of the Property;
   (c) Seller has no knowledge of any material defects in the Property not otherwise disclosed to Buyer;
   (d) There is no pending or threatened litigation involving the Property;
   (e) The Property is not in violation of any applicable zoning, building, or environmental laws.

X+4. DEFAULT

X+4.1 Buyer Default. If Buyer fails to complete the purchase without legal excuse, Seller's sole remedy shall be retention of the earnest money deposit as liquidated damages. The parties acknowledge that the amount of actual damages for Buyer's default would be difficult to determine and that the earnest money represents a reasonable estimate of such damages.

X+4.2 Seller Default. If Seller fails to complete the sale without legal excuse, Buyer may pursue specific performance or seek return of the earnest money deposit plus actual damages incurred.

X+5. DISPUTE RESOLUTION

Any dispute arising under this Agreement shall first be subject to good-faith mediation before either party may pursue arbitration or litigation. The prevailing party in any dispute shall be entitled to recover reasonable attorney's fees and costs.

X+6. ATTORNEY'S FEES

In the event of any legal proceeding arising from this Agreement, the prevailing party shall be entitled to recover reasonable attorney's fees and costs from the non-prevailing party.

X+7. ENTIRE AGREEMENT / AMENDMENTS

This Agreement, including all addenda and exhibits, constitutes the entire agreement between the parties and supersedes all prior negotiations, representations, and warranties. Any modification must be in writing and signed by both parties.

X+8. GOVERNING LAW

This Agreement shall be governed by the laws of the State of [STATE].

X+9. TIME IS OF THE ESSENCE

Time is of the essence with respect to all deadlines and dates set forth in this Agreement.

X+10. COUNTERPARTS / ELECTRONIC SIGNATURES

This Agreement may be executed in counterparts, each of which shall be deemed an original. Electronic signatures shall be deemed valid and binding.

X+11. SPECIAL TERMS AND CONDITIONS

[SPECIAL_TERMS — or "None" if blank]

SIGNATURES

BUYER:

_______________________________     Date: __________
[BUYER_NAME]


_______________________________     Date: __________
[BUYER_NAME 2 — delete if single buyer]


SELLER:

_______________________________     Date: __________
[SELLER_NAME]


_______________________________     Date: __________
[SELLER_NAME 2 — delete if single seller]
```

---

## Financing Section Clause Library

### CASH
```
1.2 Financing. This is a CASH transaction. Buyer represents that Buyer has sufficient cash funds to close this transaction without financing. Proof of funds shall be provided to Seller within [3] business days of execution.
```

### CONVENTIONAL / FHA / VA
```
1.2 Financing Contingency. This Agreement is contingent upon Buyer obtaining a written loan commitment for a [LOAN_TYPE] loan in the amount of $[LOAN_AMOUNT] ([DOWN_PAYMENT] down payment), with a term of [LOAN_TERM] years and an interest rate not to exceed [MAX_RATE]% per annum. Buyer shall diligently pursue financing and provide written notice of loan commitment to Seller on or before the Financing Deadline of [FINANCING_DEADLINE] days from the execution date. If Buyer is unable to obtain a loan commitment by the Financing Deadline, Buyer may terminate this Agreement by written notice and receive a full refund of the earnest money deposit. Failure to provide timely notice of financing failure shall constitute Buyer's waiver of this contingency.
```

### SELLER FINANCE
```
1.2 Seller Financing. Seller agrees to carry a purchase money note and deed of trust in the amount of $[LOAN_AMOUNT] under the following terms:
   - Interest Rate: [RATE]% per annum
   - Term: [TERM] years
   - Monthly Payment: $[PAYMENT] (principal and interest)
   - Amortization: [AMORTIZATION] years
   - Balloon Payment: Due on [BALLOON_DATE] — full remaining balance
   - Prepayment Penalty: None / [DESCRIBE IF ANY]
   - Due on Sale: [YES/NO]
   - Security: First/Second Deed of Trust on the Property
   Seller and Buyer shall execute a promissory note and deed of trust at closing in form acceptable to both parties.
```

### SUBJECT-TO (SUB-TO)
```
1.2 Subject-To Existing Financing. Buyer shall purchase the Property subject to the existing first mortgage/deed of trust held by [LENDER NAME], with an approximate outstanding balance of $[BALANCE], currently bearing interest at [RATE]% per annum, with monthly payments of approximately $[PAYMENT] (PITI). Buyer acknowledges:
   (a) The existing loan contains a due-on-sale clause and may be called due by the lender upon transfer of title;
   (b) Buyer assumes responsibility for all payments on the existing loan from and after the closing date;
   (c) Seller's name remains on the existing loan until paid off, paid down, or refinanced;
   (d) Buyer shall make all loan payments directly to the loan servicer on or before the due date;
   (e) Buyer shall provide Seller with proof of payment upon request;
   (f) Buyer shall not allow the loan to go into default.
   Seller acknowledges the risks of leaving their credit exposed and agrees to this arrangement voluntarily.
   This transaction shall close via [TITLE COMPANY / CLOSING ATTORNEY], with title conveyed by deed recorded in the public records.
```

### WRAP (WRAPAROUND MORTGAGE)
```
1.2 Wraparound Financing. Seller agrees to carry a wraparound purchase money note and deed of trust ("Wrap Note") in the amount of $[WRAP_AMOUNT] at [WRAP_RATE]% per annum, with monthly payments of $[WRAP_PAYMENT]. The Wrap Note shall wrap around the existing underlying loan held by [LENDER], with an approximate balance of $[UNDERLYING_BALANCE] at [UNDERLYING_RATE]%. Seller shall be responsible for making all payments on the underlying loan from funds received from Buyer. A neutral third-party servicer ([SERVICER NAME]) shall be engaged to collect Buyer's payments and disburse funds to the underlying lender, with the balance remitted to Seller.
```

---

## Contingency Clause Library

### INSPECTION CONTINGENCY
```
INSPECTION CONTINGENCY

Buyer shall have [INSPECTION_DEADLINE] days from the execution date ("Inspection Period") to conduct any and all inspections, investigations, surveys, and tests of the Property at Buyer's expense. 

During the Inspection Period, Buyer may:
   (a) Approve the condition of the Property and proceed to closing;
   (b) Provide Seller with a written Request for Repairs listing any items Buyer requires Seller to repair or credit; or
   (c) Terminate this Agreement and receive a full return of the earnest money deposit.

If Buyer submits a Request for Repairs, Seller shall have [3] business days to respond in writing, agreeing to all repairs, agreeing to some repairs, or declining all repairs. If the parties cannot reach agreement within [2] business days of Seller's response, Buyer may terminate and receive a full return of the earnest money deposit, or waive the objections and proceed.

Failure of Buyer to provide written notice before the expiration of the Inspection Period shall constitute Buyer's acceptance of the Property's condition and waiver of this contingency.
```

### FINANCING CONTINGENCY (standalone)
```
FINANCING CONTINGENCY

This Agreement is contingent upon Buyer obtaining a written loan commitment on or before [FINANCING_DEADLINE] days from the execution date ("Financing Deadline"). If Buyer is unable to obtain a loan commitment by the Financing Deadline despite diligent efforts, Buyer may terminate this Agreement by written notice to Seller, and the earnest money shall be returned to Buyer in full. Buyer shall notify Seller in writing within [2] business days of receiving a loan denial. Failure to provide timely written notice of inability to obtain financing shall constitute Buyer's waiver of this contingency.
```

### APPRAISAL CONTINGENCY
```
APPRAISAL CONTINGENCY

This Agreement is contingent upon the Property appraising at or above the purchase price of $[PURCHASE_PRICE] as determined by an independent licensed appraiser selected by Buyer's lender. The appraisal shall be completed on or before [APPRAISAL_DEADLINE] days from the execution date ("Appraisal Deadline").

If the Property appraises below the purchase price, Buyer may:
   (a) Proceed with the purchase at the original purchase price;
   (b) Renegotiate the purchase price with Seller; or
   (c) Terminate this Agreement and receive a full return of the earnest money deposit.

Seller shall have [3] business days to respond to any renegotiation request. If the parties do not reach agreement, Buyer may terminate and receive a full return of earnest money.
```

### TITLE CONTINGENCY
```
TITLE CONTINGENCY

Seller shall provide Buyer with a current preliminary title commitment within [TITLE_DEADLINE] days of the execution date. Buyer shall have [5] business days from receipt of the title commitment to review and provide written objections to any title exceptions, encumbrances, easements, liens, or other matters that materially affect Buyer's use and enjoyment of the Property ("Title Objection Deadline").

Seller shall have [5] business days to cure or agree to cure any valid title objections prior to closing. If Seller is unable or unwilling to cure valid title objections, Buyer may terminate this Agreement and receive a full return of the earnest money deposit, or waive the objections and proceed to closing.
```

### SALE OF BUYER'S HOME CONTINGENCY
```
SALE OF BUYER'S HOME CONTINGENCY

This Agreement is contingent upon the closing of the sale of Buyer's existing property located at [BUYER'S PROPERTY ADDRESS] on or before [DATE]. If Buyer's existing property does not close by such date, Buyer may, at Buyer's option, terminate this Agreement and receive a full return of the earnest money deposit. Seller may, upon [3] business days' written notice ("Kick-Out Notice"), continue to market the Property and accept backup offers. Upon delivery of a Kick-Out Notice, Buyer shall have [48] hours to waive this contingency or terminate. Failure to respond constitutes termination.
```

---

## Examples

### Example 1: Cash Investor Purchase (As-Is)
**Inputs:**
- Buyer: Redemption Capital LLC
- Seller: Mary T. Williams
- Property: 456 Oak Ave, Houston, TX 77001
- Purchase Price: $185,000
- EMD: $2,500 / 2 business days / Houston Title Co.
- Closing: May 30, 2026
- Financing: Cash
- Contingencies: inspection (7 days), title (10 days)
- Included: None specified
- Special Terms: "Property sold as-is. Seller to provide 30-day leaseback at $0 rent."

**Output:** Full agreement with cash financing section, 7-day inspection contingency, title contingency, as-is language, and leaseback special term.

### Example 2: Conventional Buy with All Contingencies
**Inputs:**
- Buyer: Sarah K. Chen
- Seller: David and Patricia Nguyen
- Property: 789 Maple Drive, Phoenix, AZ 85001
- Purchase Price: $425,000
- EMD: $8,500 / 3 business days / Desert Title
- Closing: July 1, 2026
- Financing: Conventional, $340,000, 30yr fixed, max 7.5%
- Contingencies: inspection (10 days), financing (21 days), appraisal (21 days), title (15 days)

**Output:** Full agreement with conventional financing block and all four contingency sections.
