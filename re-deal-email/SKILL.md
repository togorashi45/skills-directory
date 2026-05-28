# Skill: Deal Email Personalization Engine (#73)

## Description
Generates different deal pitches for flip buyers, landlord buyers, and builders from the same deal data. One deal, three angles — each speaking directly to what that buyer type cares about.

## When to Use
- Sending out a new wholesale deal to segmented buyer list
- Need to customize outreach by buyer strategy (flip vs. rental vs. build)
- Want higher response rates than generic "new deal" blasts
- After dispo-matchmaker has scored and segmented buyers

## How It Works

### Step 1 — Gather Deal Data
Collect the core deal facts:
- Address, city, market
- Property type, beds/baths, sqft, lot size
- Asking price, ARV, repair estimate
- Current condition (photos link if available)
- Special features: large lot, corner lot, zoning, ADU potential, etc.
- Comps (2-3 recent sales)

### Step 2 — Generate Buyer-Specific Pitches

#### FLIP BUYER Pitch
**What they care about:** Spread, repair scope, days on market, ARV confidence, quick close.

Template:
```
Subject: [Address] — $[spread]K spread, light rehab | [market]

Hey [Name],

Just locked up [address]:

💰 Asking: $[price]
📈 ARV: $[ARV] (backed by [X] comps within [radius])
🔨 Repairs: ~$[repairs] ([light/medium/heavy] — [quick scope summary])
📊 Profit Potential: $[spread] after all costs

Property is [vacant/occupied]. Can close in [timeline]. Clean title, no liens.

[One unique selling point for flippers — e.g., "Similar flips on this street have sold in under 30 DOM."]

Want the full package (photos, comps, SOW)? Reply "SEND" and I'll get it over.

— Jake
RE Reset
```

#### RENTAL / BRRRR BUYER Pitch
**What they care about:** Cash flow, rent-to-price ratio, tenant demand, all-in cost, refinance potential.

Template:
```
Subject: [Address] — Cash flows $[monthly_cf]/mo after BRRRR | [market]

Hey [Name],

Got a [beds/baths] at [address] that pencils great as a hold:

🏠 Asking: $[price]
🔧 All-in (purchase + repairs): ~$[total_cost]
💵 Market Rent: $[rent_range]/mo
📊 Monthly Cash Flow: ~$[cf] (after PITI + management)
🔄 BRRRR Refi Value: $[arv] → [LTV]% cash-out covers your basis

[Neighborhood context — schools, employers, vacancy rate, tenant demand.]

[One unique selling point for landlords — e.g., "Rents in this area have increased 8% YoY."]

Full financials available. Want me to send the rent comp analysis?

— Jake
RE Reset
```

#### BUILDER / DEVELOPER Pitch
**What they care about:** Lot value, zoning, buildable area, tear-down potential, entitlements, new-build comps.

Template:
```
Subject: [Address] — [lot_size] lot, [zoning] zoning | [market]

Hey [Name],

This one's more about the dirt than the house:

📍 [Address] — [lot_size] lot
🏗️ Zoning: [zoning] (allows [what it allows — e.g., duplex, ADU, multifamily])
💰 Asking: $[price]
🏘️ New-build comps: $[new_build_comp_range] in this area
📐 Buildable area: ~[sqft] (verify with city)

[Existing structure status — tear-down, salvageable, already vacant lot.]

[One unique selling point — e.g., "Adjacent lot also available, could combine for 4-unit build."]

Interested? I can send you the plat map and zoning docs.

— Jake
RE Reset
```

### Step 3 — Output Personalized Messages
For each buyer on the outreach list:
1. Identify buyer type from their profile (flip/rental/BRRRR/builder)
2. Select the matching template
3. Fill in deal-specific data
4. Add any buyer-specific personalization (reference their last deal, their market preference, etc.)
5. Queue for send via GHL or email

## Inputs
- Deal details (address, price, ARV, repairs, type, features)
- Buyer segments from buyer-list-manager or dispo-matchmaker output
- Buyer profiles: name, strategy, market focus, last deal closed

## Outputs
- **3 pitch versions** per deal (flip, rental, builder)
- **Personalized messages** for each scored buyer (using their segment's template)
- **Send-ready copy** for GHL email/SMS campaigns or manual outreach

## Integration with Other Skills
- **dispo-matchmaker** → provides scored buyer list with segments
- **buyer-list-manager** → provides buyer profiles and criteria
- **ai-disposition-bot** → handles buyer replies after personalized outreach

## Notes
- Never send all 3 versions to the same buyer. Match the pitch to their strategy.
- If a buyer does multiple strategies (flip AND rental), use the one that matches the deal better.
- Track which pitch version gets the best response rates per buyer type — use that data to improve templates.
- Always include a clear CTA — "Reply SEND" or "Want the package?" — don't leave it open-ended.
