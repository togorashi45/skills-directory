# Offer Letter Automator — Skill #37

Generate compliant offer letters with deal-specific terms, contingencies, and closing timeline. Multiple offer formats for different acquisition strategies.

## Description
Produce professional, legally sound offer letters for residential and commercial real estate acquisitions. Goes beyond an LOI — these are formal offers with full contract terms, ready for seller signature or TC handoff. Supports batch generation for multiple properties.

## Trigger Phrases
- "write an offer letter"
- "generate offer letter for [address]"
- "draft a purchase offer"
- "formal offer for [property]"
- "offer letter, [deal type]"
- "create multiple offers"
- "batch offer letters"

## Use When
- Submitting a formal written offer (not just an LOI)
- Responding to listed properties (MLS) with an offer letter
- Presenting multiple offer scenarios to a seller
- Generating compliant offer documentation for TC review
- Wholesaling: submitting offers at scale to motivated sellers

## Offer Letter Types

### Type 1 — Residential Purchase Offer Letter
Formal offer for single-family, small multifamily (1–4 units), vacant land. Includes all standard purchase terms. Ready for seller review.

### Type 2 — MLS / Listed Property Offer Letter
Formatted for use with traditional listed properties. Includes agent representation notes, earnest money timeline, and MLS-standard contingencies.

### Type 3 — Creative Finance Offer Letter
Structured for seller finance, subject-to, wrap, or hybrid deals. Clearly presents non-conventional terms in seller-friendly language.

### Type 4 — Multi-Scenario Offer Letter
Presents 2–3 offer structures to one seller (e.g., all-cash lower vs. seller-finance higher). Seller picks the structure that works best for them.

### Type 5 — Commercial Offer Letter
Longer-form offer for multifamily, commercial, or mixed-use. Includes NOI, cap rate, due diligence provisions, and financing terms.

## Required Inputs

```
Property Address:
Seller Name / Entity:
Buyer Name / Entity:
Offer Type: residential / MLS / creative-finance / multi-scenario / commercial

— Base Offer —
Purchase Price: $
Earnest Money: $
EMD Timeline: [X] business days after acceptance
Financing Type: cash / conventional / hard money / seller finance / subject-to
Due Diligence Period: [X] days
Closing Date: [specific date OR X days from acceptance]
Possession: At closing / [X] days post-closing (seller leaseback)

— Contingencies (check all that apply) —
☐ Inspection contingency: [X] days
☐ Financing contingency: [X] days
☐ Title contingency
☐ Appraisal contingency
☐ Partner/entity approval

— Special Terms —
Closing cost contribution: [none / seller pays $X / split]
Repairs to be completed before closing: [list or none]
Personal property included: [list or none]
Survey required: [yes / no]
HOA docs review period: [if applicable]

— For Creative Finance / Multi-Scenario —
[See LOI Generator skill for SF/sub-to/wrap term fields]

— For Commercial —
Rent roll review period: [days]
Financial statement review period: [days]
Environmental assessment: [Phase I / not required]

Offer Expiration: [date/time]
Prepared By: [Jake McKinney / RE Reset / entity name]
```

## Multi-Scenario Offer Format

When presenting multiple structures, frame each scenario as:

```
OPTION A — CASH OFFER
Price: $[Amount] | Close: [X] days | No contingencies
"Fastest close, clean offer. Best for you if timing matters most."

OPTION B — SELLER FINANCE
Price: $[Higher Amount] | Down: $[X] | [X]% over [Y] years
"Higher price, we handle your tax liability over time. Best if you want income stream."

OPTION C — SUBJECT-TO + CASH AT CLOSE
Price: $[Market] | Instant relief from payments | $[X] cash at closing
"We take over your loan. You walk away clean, pocket cash today."
```

## Output Format

Each offer letter includes:
1. Header: Buyer/seller identification, property address, date
2. Offer terms: Price, EMD, financing, timeline
3. Contingencies: Listed clearly with cure/waiver provisions
4. Special terms: Any seller-specific accommodations
5. Acceptance block: Signature lines for both parties + date
6. Expiration notice: "This offer expires at [time] on [date]"

File saved as: `Offer-Letter-[Address]-[Date].docx`

## Steps

1. Identify offer type (residential / MLS / creative / multi-scenario / commercial)
2. Collect all required inputs for that type
3. For multi-scenario: generate all options in a single document with clear headers
4. Format as professional offer letter (not a contract — this is an offer, not execution)
5. Note any missing info that would be needed for a TC-ready contract
6. Generate `.docx`, upload to Drive → Rspur Team → Clawd Output
7. Return Drive link + formatted offer text

## Compliance Notes
- These are offer letters, not executed contracts. A formal Purchase & Sale Agreement is required for binding transactions.
- State-specific contingency language may vary. Always have RE attorney review for large or complex deals.
- For MLS offers: agent will typically prepare the official offer in their state contract form. This letter serves as instruction/direction to the agent.

## Related Skills
- `loi-generator` — Skill #36 (non-binding LOI before this step)
- `contract-generator` — Skill #35 (full executed purchase agreement)
- `lease-generator` — Skill #38 (for lease-option or rental components)
- `closing-checklist` — Skill #28 (after offer acceptance)
- `tc-document-prep` — TC coordination after acceptance
