# Contract Generator — Skill #35

Generate purchase contracts, assignment agreements, and addendums from templates for real estate transactions.

## Trigger Phrases
- "generate a contract"
- "create a purchase agreement"
- "write an assignment contract"
- "draft an addendum"
- "contract for [property address]"

## What This Skill Does
1. Collects deal-specific details (property, parties, price, terms, contingencies)
2. Selects the right template (wholesale assignment, purchase & sale, addendum, etc.)
3. Populates all fields with provided data
4. Generates a formatted `.docx` file
5. Optionally uploads to Google Drive → Rspur Team → Clawd Output

## Templates Available
- **Wholesale Assignment Agreement** — assigns equitable interest to end buyer
- **Purchase & Sale Agreement** — direct purchase contract
- **Addendum to Purchase Agreement** — inspection extension, price adjustment, close date change
- **Assignment of Contract** — assigns seller's or buyer's position
- **Option Agreement** — option to purchase with fixed price/timeline

## Required Info to Collect
```
Property Address:
Seller Name(s):
Buyer/Assignee Name(s):
Purchase Price: $
Earnest Money: $
Closing Date:
Contingencies (if any): inspection, financing, clear title
Special Terms:
Prepared By: [Jake McKinney / RE Reset]
```

## Process

### Step 1 — Identify Contract Type
Ask Jake which type if not obvious from context.

### Step 2 — Collect Missing Fields
Only ask for what's missing. If Jake provides a deal sheet, extract fields automatically.

### Step 3 — Generate Document

Use Python + `python-docx` to fill the template. Script location:
`skills/contract-generator/scripts/generate_contract.py`

Run:
```bash
python3 skills/contract-generator/scripts/generate_contract.py \
  --type "assignment" \
  --address "123 Main St, Amarillo TX 79101" \
  --seller "John Smith" \
  --buyer "RE Reset LLC" \
  --price 85000 \
  --earnest 1000 \
  --close "2026-04-15"
```

Output: `output/[PropertyAddress]-[Type]-[Date].docx`

### Step 4 — Deliver
Upload to Google Drive and return the link.

```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog drive upload <file.docx> \
  --parent 1EPakHgKl7eOlInEZN0kLeD2Y-WI5lQSb --no-input
```

## Contract Templates (Inline)

### Wholesale Assignment Agreement
```
ASSIGNMENT OF PURCHASE AND SALE AGREEMENT

Property: {{address}}
Original Contract Date: {{contract_date}}

ASSIGNOR (Seller/Wholesaler): {{seller_name}}
ASSIGNEE (Buyer): {{buyer_name}}
Assignment Fee: ${{assignment_fee}}
Purchase Price to Seller: ${{purchase_price}}

Closing Date: {{closing_date}}
Earnest Money Deposit: ${{earnest}}

Assignor hereby assigns all rights, title, and interest in the above-referenced 
Purchase and Sale Agreement to Assignee. Assignee assumes all obligations of Assignor 
under the original agreement from the date of this assignment forward.

Special Conditions: {{special_terms}}

Assignor Signature: _________________________  Date: __________
{{seller_name}}

Assignee Signature: _________________________  Date: __________
{{buyer_name}}
```

### Purchase & Sale Agreement (Summary)
Key fields: Property legal description, seller/buyer full names, purchase price, earnest money, title company, closing date, inspection period, contingencies, possession date.

## Speed Use (from contract-auto-generator)

Tell Marcus:
> "Generate a cash purchase contract for 123 Main St, Dallas TX.
> Seller: John & Mary Smith. Buyer: RE Reset Investments LLC.
> Purchase price: $142,000. EMD: $1,000 held by Texas Title Co.
> Closing in 21 days. As-is, no contingencies."

Marcus will: confirm all fields → identify required state disclosures → generate filled contract → output DOCX → provide DocuSign setup instructions.

## State-Specific Requirements

| State | Notes |
|-------|-------|
| Texas | Use TREC forms or custom investor contract (TREC not required for investors) |
| Florida | FAR/BAR standard or custom; Radon disclosure required |
| California | CAR forms or custom; TDS disclosure required |
| Georgia | GAR forms or custom; as-is addendum standard |
| All states | Lead paint disclosure required for pre-1978 construction |

## Seller-Facing Summary

After generating a contract, optionally produce a plain-English summary for seller review:
> "Summarize this contract in plain English — what the seller is agreeing to, key dates, price, EMD, and what happens if the deal falls through."

## Extended Contract Types (from contract-auto-generator)

### Lease-Option
**Generated docs:**
- Lease Agreement + Option to Purchase Addendum + Option Consideration receipt
**Key terms:** Monthly rent, option fee, option period (12-36 months), option price or formula, maintenance responsibilities

### Additional Common Addenda
- AS-IS: No repairs required, buyer accepts property condition
- Assignment: Allows buyer to assign contract to third party
- Extension: Extends closing date (get seller to sign)
- Price Reduction: Documents agreed price change

## DocuSign Integration
1. Upload DOCX/PDF to DocuSign
2. Set signing order: Seller(s) first → Buyer
3. Add required fields: Signature, Date, Initials on each page
4. Send with subject: "Purchase Agreement — [Address]"
5. Set reminder: 24h, 48h

Alternatively: Use GHL's built-in document signing (Contracts module).

## Notes
- Always add "Time is of the essence" clause
- Include assignment clause if Jake wants to wholesale later
- Default earnest money: $500–$1,000 for wholesale deals
- Default inspection period: 10 business days
- Contracts are not legal advice — Jake should have an attorney review before execution

## Brand
Apply RE Reset formatting to any human-facing cover page. Contract body follows standard legal formatting (no brand colors inside contract text).
