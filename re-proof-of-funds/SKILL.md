# Proof of Funds Generator — Skill #37

Create and format professional Proof of Funds (POF) letters for real estate offers and negotiations.

## Trigger Phrases
- "generate a proof of funds letter"
- "I need a POF for [amount]"
- "create proof of funds"
- "write a POF letter for [property]"
- "they're asking for proof of funds"

## What This Skill Does
1. Generates a professional POF letter on RE Reset letterhead
2. Customizes for specific property or general use
3. Formats as `.docx` and delivers via Drive link

## POF Types
- **General POF** — shows available funds without tying to specific deal (reusable)
- **Property-Specific POF** — references specific property address and purchase price
- **Entity POF** — signed by company (RE Reset LLC) for corporate buys
- **Transactional Funding POF** — references transactional / hard money line

## Required Info
```
Amount to Show: $
Buyer Name: [Jake McKinney / RE Reset LLC]
Property Address (optional, for specific POF):
Date:
Authorized By: Jake McKinney
Contact Info: jake@rspur.com | 806-340-1345
```

## Process

### Step 1 — Identify POF Type
General (reusable) or property-specific?

### Step 2 — Collect Fields
Amount, buyer name, optional property address.

### Step 3 — Generate

```bash
python3 skills/proof-of-funds-generator/scripts/generate_pof.py \
  --amount 250000 \
  --buyer "RE Reset LLC" \
  --address "123 Main St, Amarillo TX 79101" \
  --type "specific"
```

Output: `output/POF-[Date]-[Amount].docx`

### Step 4 — Deliver
Upload to Drive → Clawd Output. Return link.

## POF Template

```
[RE RESET LLC LETTERHEAD]
[Date]

RE: Proof of Funds — {{property_address or "Real Estate Acquisitions"}}

To Whom It May Concern,

This letter confirms that {{buyer_name}} has sufficient funds available to complete 
the purchase of the above-referenced property in the amount of ${{amount}}.

These funds are liquid and available for immediate closing.

This letter is provided for the purpose of demonstrating financial capacity and 
does not constitute a binding commitment.

Please contact us with any questions.

Sincerely,

Jake McKinney
Managing Member, RE Reset LLC
jake@rspur.com
806-340-1345
```

## Notes
- **Never fabricate account numbers, bank names, or statements** — this is a letter, not a bank statement
- POF letters establish credibility; they are not legal guarantees
- For larger amounts ($500K+), Jake should provide actual bank statement or LOC documentation
- Keep general POF amount at $250K–$500K for flexibility
- Regenerate with new date for each use (stale dates look suspicious)
- For transactional funding deals: "Funding available through established private lending relationships"

## Brand
RE Reset letterhead: Terracotta header bar, company name prominent, clean professional layout. Dark Green for body text accents.
