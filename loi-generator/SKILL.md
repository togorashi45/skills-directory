---
name: loi-generator
description: "Generate Letters of Intent for commercial or residential acquisitions. Supports cash, conventional financing, seller finance, sub-to, and wrap terms. Inputs: buyer entity, seller/broker, property, offer price, terms, due diligence period, closing timeline. Outputs: professional LOI with all standard sections."
---

# Skill: LOI Generator

## Purpose
Generate a professional, deal-ready Letter of Intent for any real estate acquisition — residential or commercial. Covers all standard terms and supports creative finance structures including seller finance, subject-to, and wraparound mortgages. Output is clean formatted text ready for PDF/email delivery.

## Inputs

| Field | Description | Example |
|-------|-------------|---------|
| `buyer_entity` | Full legal name of buying entity or individual | "Redemption Capital LLC, a Texas LLC" |
| `buyer_contact` | Name and email/phone of buyer's rep | "Jake McKinney, 806-340-1345" |
| `seller_name` | Seller's name or entity | "Martinez Family Trust" |
| `broker_name` | Listing broker name (if applicable) | "Cynthia Rhodes, XYZ Realty" |
| `property_address` | Full address | "1234 Commerce Blvd, Dallas, TX 75201" |
| `property_type` | SFR / duplex / multifamily / commercial / land | "12-unit multifamily" |
| `property_description` | Brief description | "12-unit apartment complex, approx 8,400 SF, built 1987" |
| `offer_price` | Offer price | 1200000 |
| `terms_type` | cash / conventional / seller_finance / sub_to / wrap / hybrid | "seller_finance" |
| `earnest_money` | EMD amount | 25000 |
| `earnest_money_deadline` | Days to deliver EMD after PSA execution | 3 |
| `due_diligence_period` | Days for due diligence | 30 |
| `closing_timeline` | Days from PSA execution to close | 45 |
| `financing_details` | Specific terms for creative finance | See term-specific fields below |
| `special_conditions` | Any deal-specific terms | "Seller to provide 12 months of operating statements" |
| `loi_date` | Date of LOI | "April 10, 2026" |
| `expiration` | Hours/days LOI is valid | "5 business days" |
| `non_binding` | Is LOI binding? (true = non-binding) | true |

### Additional Fields for Creative Finance Terms

**Seller Finance:**
- `sf_loan_amount` — amount seller will carry
- `sf_rate` — interest rate
- `sf_term` — loan term in years
- `sf_amortization` — amortization period
- `sf_balloon` — balloon date or "none"
- `sf_ppp` — prepayment penalty (none / describe)
- `sf_due_on_sale` — yes/no

**Subject-To:**
- `sto_lender` — existing lender name
- `sto_balance` — approximate current balance
- `sto_rate` — existing interest rate
- `sto_payment` — existing PITI payment
- `sto_seller_carryback` — any additional seller carryback amount

**Wrap:**
- `wrap_amount` — total wrap note amount
- `wrap_rate` — wrap interest rate
- `wrap_payment` — wrap monthly payment
- `underlying_lender` — underlying lender
- `underlying_balance` — underlying balance
- `underlying_rate` — underlying rate

## Process

1. **Collect all required inputs.** Confirm property type, terms, and any creative finance details.
2. **Select the appropriate financing section** from the clause library below.
3. **Assemble the LOI** using the template.
4. **Add any special conditions** in the Special Terms section.
5. **Output** the complete LOI plus a deal summary table.

## Output Format

Output:
1. **Deal Summary Table** — quick-reference snapshot of key terms
2. **Full LOI text** — professional letter format, ready to send as-is
3. **Notes** — any unusual terms, risks, or items buyer should address in PSA

---

## LOI Template

```
[LOI_DATE]

[SELLER_NAME]
[SELLER ADDRESS — ask if available]
[OR: c/o [BROKER_NAME], [BROKER FIRM]]

Re: Letter of Intent — [PROPERTY_ADDRESS]

Dear [SELLER_NAME / Broker Name]:

[BUYER_ENTITY] ("Buyer") is pleased to submit this Letter of Intent to purchase the above-referenced property ("Property") on the following terms and conditions. This letter is intended to outline the basic terms of a potential transaction and does not constitute a binding agreement. The parties acknowledge that a binding agreement will only be established upon the execution of a formal Purchase and Sale Agreement ("PSA").

PROPERTY
[PROPERTY_ADDRESS]
[PROPERTY_DESCRIPTION]

PURCHASE PRICE
$[OFFER_PRICE] ([OFFER_PRICE WRITTEN OUT] Dollars)

[FINANCING SECTION — insert applicable block]

EARNEST MONEY DEPOSIT (EMD)
Within [EARNEST_MONEY_DEADLINE] business days of PSA execution, Buyer shall deposit $[EARNEST_MONEY] as earnest money with a mutually agreed title company or closing attorney ("Escrow Agent"). The EMD shall be fully refundable during the Due Diligence Period. Upon expiration of the Due Diligence Period, the EMD shall become non-refundable except in the event of Seller default or title defects that cannot be cured.

DUE DILIGENCE PERIOD
Buyer shall have [DUE_DILIGENCE_PERIOD] calendar days from PSA execution ("Due Diligence Period") to conduct any and all inspections, investigations, financial analysis, environmental assessments, and reviews deemed necessary by Buyer in its sole discretion. Seller shall provide Buyer with access to the Property and all available documentation within 5 business days of PSA execution, including but not limited to:
   - Rent rolls (current and historical)
   - 12-24 months of operating statements / P&L
   - All leases, lease amendments, and tenant correspondence
   - Most recent property tax statements
   - Utility bills (12 months)
   - Capital improvement history
   - Any environmental reports, surveys, or studies
   - Existing loan statements and terms
   - HOA documents and financials (if applicable)
   - Any notices of violation, pending litigation, or insurance claims

At Buyer's sole discretion, Buyer may terminate this transaction at any time during the Due Diligence Period for any reason and receive a full return of the earnest money deposit.

CLOSING
This transaction shall close within [CLOSING_TIMELINE] calendar days of PSA execution, subject to satisfaction of all contingencies. Closing shall occur through a licensed title company or closing attorney mutually agreed upon by the parties.

TITLE AND DEED
Seller shall convey fee simple title by General Warranty Deed (or Special Warranty Deed for commercial), free and clear of all liens and encumbrances except those specifically approved by Buyer. Seller shall provide an owner's title insurance policy at closing in the amount of the purchase price.

CONDITION OF PROPERTY
[Select one based on deal type]

[NEGOTIATED VERSION:] Seller agrees that all major mechanical systems (HVAC, plumbing, electrical, roof) shall be in functional working order as of the closing date. Seller agrees to complete the following repairs prior to closing: [AGREED REPAIRS / "None at this time — subject to inspection findings"].

[AS-IS VERSION:] Buyer agrees to purchase the Property in its current as-is condition, subject to Buyer's due diligence review. This does not limit Buyer's right to conduct inspections and negotiate repairs during the Due Diligence Period.

POSSESSION
Seller shall deliver vacant possession of the Property at closing, unless otherwise agreed. [OR: Tenants in place — Buyer accepts existing tenancies per current leases.]

BROKERAGE
[Select applicable version]

[WITH BROKER:] Seller is responsible for all real estate commissions due to [BROKER_NAME] and any co-operating brokers. Buyer is unrepresented OR represented by [BUYER'S BROKER NAME] whose commission shall be [paid by seller / paid by buyer].

[NO BROKER / OFF-MARKET:] This is a direct buyer-seller transaction. No real estate broker is involved, and no commissions are due from either party.

SPECIAL CONDITIONS
[SPECIAL_CONDITIONS — or "None" if blank]

EXPIRATION
This Letter of Intent shall expire if not countersigned by Seller and returned to Buyer by [EXPIRATION DATE / "within [EXPIRATION] business days of the date above"]. Buyer reserves the right to withdraw this offer at any time prior to execution.

NON-BINDING NATURE
[NON-BINDING VERSION (default):]
This Letter of Intent is not intended to be, and shall not constitute, a legally binding contract between the parties. Neither party shall have any legal obligation to the other with respect to the proposed transaction until a formal PSA has been fully executed by all parties. The only legally binding provisions of this LOI are the Non-Disclosure / Confidentiality provisions below (if applicable) and any exclusivity provisions.

[BINDING VERSION (use only if requested):]
The parties intend this Letter of Intent to be binding with respect to the material terms set forth herein. A formal PSA shall be prepared within [10] business days of execution of this LOI and shall be consistent with the terms herein.

CONFIDENTIALITY
The parties agree to keep the terms of this letter and all information exchanged in connection with the potential transaction confidential and not to disclose such information to any third party other than advisors, lenders, and attorneys on a need-to-know basis, without the prior written consent of the other party.

EXCLUSIVITY / NO-SHOP (Optional — include if negotiating)
Upon execution of this LOI, Seller agrees not to solicit, accept, or negotiate offers from any other buyer for a period of [30] days ("Exclusivity Period") while Buyer conducts due diligence and the parties negotiate a PSA.

Please review the terms above and indicate your acceptance by signing below. We look forward to working with you toward a successful closing.

Sincerely,

_______________________________
[BUYER_CONTACT NAME]
[BUYER_ENTITY]
[BUYER_CONTACT EMAIL / PHONE]
Date: __________


SELLER'S ACKNOWLEDGMENT

The undersigned Seller acknowledges receipt of this Letter of Intent and agrees to the terms set forth above.

_______________________________
[SELLER_NAME]
Date: __________
```

---

## Financing Section Clause Library

### CASH
```
PURCHASE TERMS — ALL CASH
This is an all-cash offer. Buyer shall provide proof of funds within 3 business days of PSA execution. No financing contingency.
```

### CONVENTIONAL / INSTITUTIONAL
```
PURCHASE TERMS — CONVENTIONAL FINANCING
Buyer intends to finance the acquisition with a conventional mortgage loan in the approximate amount of $[LOAN_AMOUNT]. This offer is subject to a financing contingency. Buyer shall apply for financing within 5 business days of PSA execution and provide Seller with written notification of loan approval or denial within [21] days.
```

### SELLER FINANCE
```
PURCHASE TERMS — SELLER FINANCING
Buyer proposes the following seller-financed terms:
   - Purchase Price: $[OFFER_PRICE]
   - Down Payment / Cash at Close: $[DOWN_PAYMENT]
   - Seller Carry Note: $[SF_LOAN_AMOUNT]
   - Interest Rate: [SF_RATE]% per annum
   - Term: [SF_TERM] years
   - Amortization: [SF_AMORTIZATION] years
   - Monthly Payment (P&I): $[CALCULATED OR TBD]
   - Balloon Payment: Due [SF_BALLOON] — full remaining balance
   - Prepayment Penalty: [SF_PPP]
   - Security: First/Second Deed of Trust on the Property
   - Due on Sale Clause: [SF_DUE_ON_SALE]
   Seller and Buyer shall execute a promissory note and deed of trust at closing acceptable to both parties. Seller acknowledges this arrangement allows Seller potential tax benefits via installment sale treatment.
```

### SUBJECT-TO
```
PURCHASE TERMS — SUBJECT TO EXISTING FINANCING
Buyer proposes to purchase the Property subject to the existing first mortgage/deed of trust with [STO_LENDER] (approximate balance: $[STO_BALANCE], rate: [STO_RATE]%, monthly PITI: $[STO_PAYMENT]).

Key terms:
   - Cash to Seller at close: $[CASH_TO_SELLER]
   [IF CARRYBACK:] - Seller Carryback Note: $[STO_SELLER_CARRYBACK] (terms TBD in PSA)
   - Buyer assumes responsibility for all payments on existing loan from and after closing
   - Title transfers to Buyer at closing via recorded deed
   - Seller's name remains on existing loan until paid off or refinanced
   - Buyer commits to not allowing the loan to default

Seller acknowledges the existing loan contains a due-on-sale clause. Both parties voluntarily enter into this arrangement understanding this risk. Buyer will make best efforts to refinance or pay off the existing loan within [TARGET TIMEFRAME, e.g., "3-5 years"].
```

### WRAP (WRAPAROUND)
```
PURCHASE TERMS — WRAPAROUND FINANCING
Buyer proposes a wraparound mortgage structure:
   - Wrap Note Amount: $[WRAP_AMOUNT] (wraps underlying loan balance of ~$[UNDERLYING_BALANCE])
   - Wrap Note Rate: [WRAP_RATE]% per annum
   - Wrap Monthly Payment (Buyer to Seller): $[WRAP_PAYMENT]
   - Underlying Loan: [UNDERLYING_LENDER], ~$[UNDERLYING_BALANCE] at [UNDERLYING_RATE]%
   - Seller continues making payments on underlying loan from wrap proceeds
   - Third-party servicer to be engaged for payment collection and disbursement
   - Wrap note secured by [first/second] Deed of Trust on the Property
   - Wrap note to be recorded in the public records
```

### HYBRID (e.g., Seller Finance + Cash)
```
PURCHASE TERMS — HYBRID (CASH + SELLER CARRY)
   - Cash at close: $[CASH_AMOUNT]
   - Seller carry note: $[CARRY_AMOUNT] at [RATE]% for [TERM] years
   - Total consideration: $[OFFER_PRICE]
   [Detailed terms per seller finance section above]
```

---

## Deal Summary Table Template

```
DEAL SUMMARY — [PROPERTY_ADDRESS]
===========================================
Date of LOI:          [LOI_DATE]
Buyer:                [BUYER_ENTITY]
Seller:               [SELLER_NAME]
Property Type:        [PROPERTY_TYPE]
Offer Price:          $[OFFER_PRICE]
Terms:                [TERMS_TYPE]
EMD:                  $[EARNEST_MONEY] (due [EARNEST_MONEY_DEADLINE] days post-PSA)
Due Diligence:        [DUE_DILIGENCE_PERIOD] days
Closing Timeline:     [CLOSING_TIMELINE] days from PSA
Broker:               [BROKER_NAME or "None — off-market"]
Non-Binding:          [YES/NO]
LOI Expiration:       [EXPIRATION]
===========================================
```

---

## Examples

### Example 1: Off-Market SFR — Subject-To
**Inputs:** Buyer: Redemption Capital LLC | Seller: Frank Hernandez | 4512 Birch St, San Antonio TX | SFR | $210,000 | Sub-to existing Rocket Mortgage (~$178,000 @ 3.25%, $1,240/mo PITI) | Cash to seller: $5,000 | DD: 14 days | Close: 21 days

**Output:** Full sub-to LOI with existing loan details, cash to seller breakdown, no broker section, non-binding language.

### Example 2: Commercial Multifamily — Seller Finance
**Inputs:** Buyer: Blue Oak Investments LLC | Seller: Johnson Family Trust | 88-unit apartment complex, Tulsa OK | $4,200,000 | Seller finance: $3,360,000 @ 6% / 30yr am / 10yr balloon | Cash down: $840,000 | DD: 45 days | Close: 60 days | Broker: Marcus Webb, CBRE

**Output:** Full commercial LOI with seller finance terms, due diligence document checklist, broker commission section, exclusivity clause.

### Example 3: Residential — Clean Cash Offer
**Inputs:** Buyer: Sarah Martinez | Seller: Estate of Robert Kim | 222 Pine Ave, Denver CO | SFR | $320,000 cash | DD: 10 days | Close: 21 days | No broker

**Output:** Clean cash LOI, short and direct, as-is language, quick close emphasis.
