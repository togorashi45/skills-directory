# Skill: Auto-Offer Generator (#105)

## Description
Generate and stage offers automatically for deals that meet Jake's acquisition criteria. Takes property data, runs the numbers, produces offer amounts at multiple price points, and prepares the offer package for Jake's review/send.

## When to Use
- Lead comes in from cold call, direct mail, or inbound inquiry
- Running a batch of offers on a scored lead list
- Seller asks "what would you offer?" and you need numbers fast
- Building a systematic offer machine to increase deal volume

## How It Works

### Step 1 — Qualify the Deal First
Before generating an offer, a deal must pass minimum criteria:

**Hard Filters (if any fail → no offer)**
- Property in target market? ✓/✗
- Single family, duplex, or small multifamily (≤4 units)? ✓/✗
- Not currently listed on MLS at retail? ✓/✗
- Owner has equity (not underwater)? ✓/✗
- No active bankruptcy stay? ✓/✗

**Soft Filters (flag but still offer)**
- Title issues (clouds, disputed ownership) → note in offer
- Occupied by tenant with long-term lease → adjust timeline
- Extreme repair needs → verify estimate before submitting final number

### Step 2 — Pull the Numbers

Inputs needed:
```
ARV (After Repair Value): $[from comps]
Estimated Repairs: $[from walkthrough or drive-by estimate]
Target Acquisition Strategy: [Wholesale / Fix & Flip / Buy & Hold]
```

### Step 3 — Run the Offer Calculations

#### Wholesale / Assignment Offer (sell to end buyer)
```
Max Offer = (ARV × 0.70) - Repairs - Assignment Fee
Default Assignment Fee: $10,000–$15,000

Example:
ARV: $200,000
Repairs: $35,000
Assignment Fee: $12,000

Max Wholesale Offer = ($200k × 0.70) - $35k - $12k
= $140k - $35k - $12k
= $93,000 Max

Offer Tiers:
  Aggressive (high prob of acceptance): $93,000 × 0.90 = $83,700 → round to $84,000
  Target (sweet spot):                  $93,000 × 0.80 = $74,400 → round to $74,000
  Conservative (max profit):            $93,000 × 0.70 = $65,100 → round to $65,000
```

#### Fix & Flip Offer (Jake keeps deal, flips)
```
Max Offer = (ARV × 0.72) - Repairs - Holding Costs - Closing Costs
Holding Costs: ~$2,000/month × [expected flip timeline in months]
Closing Costs: ~$5,000 (purchase) + $7,000 (sell) = $12,000

Example:
ARV: $200,000
Repairs: $30,000
Holding (4 months): $8,000
Closing: $12,000

Max F&F Offer = ($200k × 0.72) - $30k - $8k - $12k
= $144k - $50k
= $94,000 Max

Offer Tiers:
  Target: $94k × 0.85 = $79,900 → $80,000
  Conservative: $94k × 0.75 = $70,500 → $71,000
```

#### Buy & Hold Offer (rental property)
```
Max Offer = Monthly Rent × 100 (gross rent multiplier method)
           OR
           NOI / Target Cap Rate (income approach)

Example (GRM method):
Monthly Rent: $1,400
Max Offer = $1,400 × 100 = $140,000

Example (Cap Rate method):
Annual NOI = ($1,400 × 12) - $4,200 expenses = $12,600
Target Cap Rate: 8%
Max Offer = $12,600 / 0.08 = $157,500

Use the lower of the two as max offer.
B&H Offer Tier: Start at 85-90% of max offer
```

### Step 4 — Generate Offer Letter / LOI

**Letter of Intent Template:**
```
Date: [date]
To: [Seller Name]
Re: Property at [Address], [City, State, Zip]

Dear [Seller Name],

We are pleased to submit the following Letter of Intent for the purchase of the above-referenced property.

PURCHASE PRICE: $[offer amount]
EARNEST MONEY: $[1,000–2,500]
INSPECTION PERIOD: [10–14 business days]
CLOSE OF ESCROW: On or before [30–45 days from execution]
TITLE COMPANY: [Title Company Name, City]
FINANCING: All Cash / No Financing Contingency
CONDITION: Property purchased AS-IS, WHERE-IS
ASSIGNMENT: Buyer reserves the right to assign this contract

This letter is non-binding and subject to execution of a formal Purchase and Sale Agreement.

Please confirm your interest by [date, 48-72 hrs].

Sincerely,
Jake McKinney
RE Reset
[phone] | [email]
```

**Purchase & Sale Agreement:** Use your standard purchase contract (Texas REEI or equivalent). Fill in:
- Seller name(s) as shown on deed
- Property legal description
- Purchase price (offer amount from Step 3)
- Earnest money amount + title company
- Close date
- "AS-IS" language
- Assignment clause

### Step 5 — Stage for Delivery

**Auto-staging pipeline:**
1. Generate all 3 offer tiers
2. Pre-fill offer letter at Target tier
3. Save to `offers/[address]-[date]/` folder
4. Add to GHL pipeline at "Offer Submitted" stage
5. Flag for Jake review before sending (unless Jake sets "auto-send" mode for specific criteria)

```bash
# Log to GHL
curl -X POST "https://rest.gohighlevel.com/v1/opportunities" \
  -H "Authorization: Bearer GHL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Offer: [Address]",
    "pipelineId": "4YToLqGgxqlQMRmeXHRg",
    "stageId": "PROPOSAL_SENT_STAGE_ID",
    "contactId": "[seller_contact_id]",
    "monetaryValue": [offer_amount]
  }'
```

## Batch Offer Mode

When running offers on a scored lead list:

```
Input: CSV with columns → address, ARV, repairs, strategy
Output: CSV with columns → address, aggressive_offer, target_offer, conservative_offer, recommendation

Process:
1. For each row: run calculations above
2. Flag any leads where ARV confidence is low (comps >6mo old or <3 comps)
3. Output ranked list: highest spread → lowest spread
4. Top 10 = "Priority Offers" — submit first
```

## Offer Tracking

Track all offers in `mind/PROJECTS.md` or dedicated offer log:
```
Date | Address | Offer Amount | Strategy | Status | Notes
2026-03-24 | 1234 Oak St | $74,000 | Wholesale | Submitted | Seller wants $85k, countering
2026-03-24 | 5678 Elm Ave | $58,000 | Flip | Accepted | In contract
```

## Criteria Customization
Jake can adjust these defaults:
- **Wholesale margin:** Currently uses 70% rule (can go to 65-75% depending on market)
- **Assignment fee:** $10k–$15k default (adjust by deal size)
- **Repair contingency:** Add 10-15% buffer to all repair estimates
- **Target markets:** [Update with Jake's current focus markets]
- **Auto-send threshold:** Currently OFF — all offers require Jake review before sending

## Notes
- Never send an offer without Jake reviewing numbers on deals > $150k
- On lower-priced deals ($50k–$80k), Jake can pre-authorize auto-send for clean deals
- Track acceptance rates by offer tier to calibrate over time (if conservative offers always rejected, raise the band)
- All offers go in GHL pipeline — zero exceptions
