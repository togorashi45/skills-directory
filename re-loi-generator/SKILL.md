# LOI Generator — Skill #36

Draft a Letter of Intent for any deal type (wholesale, creative finance, commercial) using deal parameters and negotiation strategy.

## Description
Generate professional, deal-appropriate Letters of Intent that open negotiations, signal seriousness, and set the stage for contract. Handles all deal structures: cash, seller finance, subject-to, wrap, lease-option, and commercial.

## Trigger Phrases
- "write an LOI"
- "draft a letter of intent"
- "LOI for [address]"
- "make an offer on [property]"
- "submit an offer"
- "generate LOI"
- "letter of intent for [address]"
- "send an LOI on [property]"

## Use When
- Making an offer before a formal purchase agreement
- Testing seller flexibility on price or terms
- Initiating commercial/multifamily negotiations
- Wholesaling and need a quick professional offer document
- Presenting creative finance terms to a motivated seller

## Inputs to Collect

```
Property Address:
Seller Name / Entity:
Buyer Name / Entity:
Offer Price: $
Earnest Money: $
Deal Type: cash / seller-finance / subject-to / wrap / lease-option / commercial
  → If seller-finance: Down Payment $, Interest Rate %, Amortization [yrs], Balloon [yrs]
  → If subject-to: Existing loan balance $, existing P&I $
  → If lease-option: Monthly rent $, Option price $, Option period [months]
Due Diligence Period: [days]
Closing Timeline: [days from acceptance]
Contingencies: inspection / title / financing / none
Special Terms (repairs, seller leaseback, closing cost credits, etc.):
LOI Expiration: [days]
Tone: Aggressive / Standard / Friendly
```

## LOI Types & Structure

### Cash Offer LOI
```
LETTER OF INTENT — CASH PURCHASE

Date: [Date]
Property: [Address]

To: [Seller Name]
From: [Buyer Name / Entity]

OFFER PRICE: $[Amount]
EARNEST MONEY: $[EMD] (deposited within [X] business days of executed LOI)
CLOSING: On or before [Date] / [X] days from acceptance
DUE DILIGENCE: [X] days from acceptance
CONTINGENCIES: [List]
AS-IS: Buyer accepts property in as-is condition, subject to inspection rights.
TITLE: Seller to provide clear, marketable title.
CLOSING COSTS: [Split / Each party pays own / Seller credits $X]

[Special terms]

This LOI is non-binding and subject to a formal Purchase & Sale Agreement.
Offer expires [Date/Time].

[Signature block]
```

### Seller Finance LOI
Add to base structure:
```
FINANCING TERMS:
  Purchase Price: $[Amount]
  Down Payment: $[Amount] at closing
  Seller-Carried Note: $[Balance]
  Interest Rate: [X]% per annum
  Amortization: [X] years
  Balloon Payment: Due [X] years from closing
  Monthly Payment (P&I): $[Estimated]
  First Payment Due: [30 days from closing]
  Security: First position deed of trust / mortgage
  Due-on-Sale: [Yes/No]
  Prepayment Penalty: [None / X months interest]
```

### Subject-To LOI
Add to base structure:
```
SUBJECT-TO TERMS:
  Existing Loan Balance: ~$[Amount]
  Existing Lender: [Name]
  Existing Monthly P&I: $[Amount]
  Buyer takes title subject to existing financing. Deed transferred at closing.
  Seller released from personal liability via [performance deed of trust / indemnification].
  Buyer to make payments directly to servicer / via escrow [specify].
```

### Lease-Option LOI
```
LEASE-OPTION TERMS:
  Option Price: $[Amount] (fixed through option period)
  Option Period: [X] months
  Monthly Rent: $[Amount]
  Option Consideration: $[Amount] (credited toward purchase price)
  Monthly Rent Credit: $[Amount] per month credited toward purchase
  Option Exercise: Written notice [X] days before expiration
  Maintenance Responsibility: [Buyer/Tenant]
```

### Commercial LOI
Add to base structure:
```
PROPERTY TYPE: [Multifamily / Mixed-Use / Industrial / Retail / Office]
UNITS/SF: [Number of units or square footage]
CURRENT NOI: $[Amount] (per seller representation — to be verified in DD)
CAP RATE AT OFFER: [X]%
DSCR: [X]x (with proposed financing)
DUE DILIGENCE: [30-60] days — full review of rent rolls, financials, leases, physical inspection
FINANCING: [Cash / Conventional / Agency / Bridge / Seller Finance]
ENVIRONMENTAL: Phase I within DD period
```

## Standard Letter Template (LOI-Builder Format)

```
LETTER OF INTENT — NON-BINDING

Date: {{date}}
To: {{seller_name}}
Re: Property at {{address}}

Dear {{seller_name}},

This Letter of Intent outlines the general terms under which RE Reset LLC ("Buyer")
proposes to acquire the above-referenced property from {{seller_name}} ("Seller").

PURCHASE PRICE: ${{price}}

EARNEST MONEY: ${{earnest}}, deposited within 3 business days of executed Purchase Agreement.

DUE DILIGENCE: {{dd_days}} business days from execution of Purchase Agreement.

CLOSING: Within {{close_days}} days of executed Purchase Agreement, or {{close_date}}.

FINANCING: {{financing_type}}

TITLE: Clear and marketable title, conveyed by Special Warranty Deed.

SPECIAL TERMS: {{special_terms}}

This LOI is non-binding and subject to execution of a formal Purchase and Sale Agreement.
This offer expires {{expiration_date}}.

Sincerely,

Jake McKinney
RE Reset LLC
jake@rspur.com | 806-340-1345
```

## Negotiation Tone Guide

**Aggressive:** Lead with lowest reasonable offer. Limit contingencies. Short timeline. Convey urgency and multiple offers in play. "We are prepared to move immediately."

**Standard:** Fair market offer. Standard contingencies. Professional tone. "We look forward to working with you."

**Friendly:** Build rapport first. Acknowledge seller's situation. Flexible terms. "We understand this decision is significant..." Use when dealing with motivated sellers who need handholding.

## Deal-Type Quick Reference

| Deal Type | Key Differentiator |
|-----------|-------------------|
| Cash | Speed, certainty, no contingencies |
| Seller Finance | Monthly income, avoid taxes, no bank |
| Subject-To | Relieve mortgage burden, fast close |
| Wrap | Seller keeps underlying loan, earns spread |
| Conventional | Standard, longer close, more contingencies |

## Negotiation Counter-Offer Positioning

When seller counters:
> "Seller countered at $[X]. Generate 3 counter-offer positions with different creative structures (lower cash price, seller carry, or hybrid) and a brief rationale for each."

## Steps

1. Ask for deal type first — determines LOI structure
2. Collect all required inputs (see form above)
3. Select appropriate template variant
4. Draft complete LOI with professional header, all terms, signature block
5. Include: "Subject line for email delivery" (e.g., "Letter of Intent — 123 Main St, Offer Price $[X]")
6. Optional: Add brief cover note / email body (3-5 sentences)
7. Generate as `.docx` and upload to Drive → Rspur Team → Clawd Output
8. Return Drive link + LOI text for review

## Output Format
- Complete 1–2 page LOI document
- Email subject line
- Optional: email cover note (3–5 sentences)
- File saved as: `LOI-[Address]-[Date].docx`

## Brand
Use RE Reset letterhead colors (Terracotta #C65E2C header, Dark Green #36544F accents). Professional but approachable.

## Related Skills
- `contract-generator` — Skill #35 (move to formal PSA after LOI accepted)
- `offer-letter-automator` — Skill #37 (compliant offer letters with deal terms)
- `closing-checklist` — Skill #28 (next step after acceptance)
