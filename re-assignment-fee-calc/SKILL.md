# Skill: Assignment Fee Calculator (#34)

## Description
Calculate the optimal assignment fee on wholesale deals — maximizing your spread while keeping the deal attractive enough to close fast. Accounts for deal type, buyer competition, market conditions, and risk factors. Includes fee structuring for double closes and co-wholesale splits.

## When to Use
- Setting your assignment fee before marketing a deal
- Negotiating fee splits with co-wholesalers
- Deciding between assignment vs. double close
- Defending your fee when a buyer pushes back
- Structuring a deal where the spread is thin

## Inputs
- Contract price (your purchase price with the seller)
- ARV (After Repair Value)
- Estimated rehab cost
- Target buyer exit strategy (flip / hold)
- Market conditions (hot / normal / slow)
- Deal type (standard assignment / co-wholesale / double close)
- Your minimum acceptable fee

## Outputs
- Recommended assignment fee
- Buyer's total entry cost
- Buyer's projected profit
- Fee justification script
- Co-wholesale split calculation
- Double close cost estimate

## Steps

### Step 1: Run the Core Calculation
**Formula:**
```
ARV × Buyer's Target Return % – Rehab – Buyer Profit Margin = Max Entry Price
Max Entry Price – Your Contract Price = Max Assignment Fee

Example:
ARV:              $200,000
× 70% (flipper rule):  $140,000
– Rehab:           -$30,000
= MAO:             $110,000  ← max buyer will pay

Your Contract:      $95,000
Max Assignment Fee: $15,000
```

**Prompt:**
```
Calculate my assignment fee:
ARV: $[Y]
Estimated Rehab: $[Z]
My contract price: $[W]
Target buyer: [flipper at 70% / landlord at 8% cap / both]

What is the maximum assignment fee I can charge while leaving a meaningful profit for the buyer?
Also give me: conservative fee (leaves buyer 20%+ profit), aggressive fee (leaves buyer minimum viable margin).
```

### Step 2: Landlord Buyer Calculation
For buy-and-hold buyers, use cap rate / cash flow instead of 70% rule:
```
Calculate the max entry price for a landlord buyer:
Property: [address], [bed/bath], [sqft]
Market Rent: $[R]/month
Vacancy (8%): -$[V]/month
Op Expenses (40% of rent): -$[E]/month
NOI: $[NOI]/month = $[NOI × 12]/year

Target Cap Rate: 8%
Max Property Value = Annual NOI ÷ Cap Rate = $[X]
Subtract Rehab: $[X – Z]
That's the landlord's max price.

My Contract: $[W]
Landlord Assignment Fee: $[max – W]
```

### Step 3: Set Your Fee Strategically
Use these guidelines to price your assignment:

| Market Condition | Typical Fee Range |
|-----------------|-------------------|
| Hot market (multiple buyers) | $10,000–$30,000+ |
| Normal market | $5,000–$15,000 |
| Slow market | $3,000–$8,000 |
| Thin deal | $2,500–$5,000 |
| Entry-level deal (<$100k ARV) | $3,000–$8,000 |
| Mid-market deal ($150–300k ARV) | $8,000–$20,000 |
| High-end deal ($400k+ ARV) | $15,000–$40,000+ |

**Prompt:**
```
Given:
ARV: $[Y]
Rehab: $[Z]
My contract: $[W]
Market: [hot/normal/slow]

What is a fair and defensible assignment fee?
What is the maximum I could ask and still move this in [7/10/14] days?
What's my minimum to make this worth my time?
```

### Step 4: Co-Wholesale Split Calculation
When splitting a deal with another wholesaler:
```
Standard splits:
- Finder (has the deal) / Distributor (has the buyer): 50/50 or 60/40
- Finder keeps more if deal is strong and buyer list is easy to find
- Distributor keeps more if deal is tight and they have a specific hard-to-find buyer

Total Assignment Fee: $[A]
My Split (%): [X]%
My Take: $[A × X%]
Partner Take: $[A × (1-X)%]

Document the split in a co-wholesale agreement before marketing.
```

**Prompt:**
```
I have a deal under contract at $[W], ARV $[Y], rehab $[Z].
A co-wholesaler has a buyer willing to pay $[B] (assignment of $[B-W]).
They want a 50/50 split.

Is this fair? What would be a reasonable split structure?
How do we document this to protect both parties?
```

### Step 5: Double Close Analysis
When your fee is large or you want to hide the spread:
```
Double close adds costs:
- Two sets of closing costs (estimate 1-3% each)
- Short-term funding (transactional funding): 1-2% of A-B price
- Additional title/escrow fees

Is a double close worth it?

Your fee: $[A]
Double close costs (est.): $[A × 4%] = $[C]
Net fee after double close: $[A – C]

If fee > $20k or seller/buyer are sensitive to the spread → double close
If fee < $10k or trusted buyer → standard assignment saves costs
```

### Step 6: Fee Defense Script
When a buyer pushes back on your fee:
```
"I hear you — let me break it down. You're getting in at $[entry].
ARV is $[Y]. Rehab is $[Z]. That puts your all-in at $[total], 
leaving you $[spread] — a [%] return. 

My fee reflects the cost of finding, negotiating, and contracting this deal off-market.
You couldn't get this property on the MLS at this price.

If the numbers work for you, we're good. 
If they don't, I need to move to my next buyer — I have [X] days on this contract."
```

## Quick Reference Cheat Sheet
```
Standard Flipper MAO: ARV × 0.70 – Rehab
Standard Landlord MAO: (Annual Rent × 0.60 / 0.08) – Rehab [8% cap]
Your Assignment Fee: Buyer's MAO – Your Contract Price
Minimum Deal: $3,000 fee (less = not worth your time)
Sweet Spot: $8,000–$15,000 on most mid-market SFR deals
Double Close Trigger: Fee > $20,000 or sensitive parties
```

## Example Prompts
- "Calculate my assignment fee: ARV $180k, rehab $25k, my contract $115k"
- "Is $12,000 too much to ask on a deal with $40k buyer profit?"
- "How do I split a $15k fee with a co-wholesaler who brought the buyer?"
- "Should I double close or assign? My fee is $22,000."
- "Write me a script to defend my $10k assignment fee to a buyer who's pushing back"

## Notes
- Never reveal your contract price to the buyer — assign, don't disclose
- Always document co-wholesale splits in writing before marketing
- Thin fees ($2–3k) are fine if volume is high; don't grind every deal for max spread
- Build fee flexibility into your seller negotiation — buy lower to leave room to move
- Track your average fee per deal — it's your most important business metric
