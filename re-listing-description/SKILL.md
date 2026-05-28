# Skill: Listing Description Generator (#65)

## Description
Generate compelling, MLS-ready listing descriptions for real estate properties. Produces professional descriptions optimized for both human buyers and online search — covering key features, location highlights, and emotional hooks that move properties faster.

**Use when:** You need to write or improve a property listing description for MLS, Zillow, investor blast emails, or marketing packages.

## Inputs
- Property address (city, state, zip)
- Property type (SFR, duplex, condo, land, commercial)
- Beds / baths / sqft / lot size
- Year built
- Key features (renovated kitchen, new roof, pool, garage, etc.)
- Condition (turnkey, value-add, as-is)
- Target buyer (retail buyer, investor, flipper, landlord)
- ARV and/or asking price (optional)
- Any unique selling points or story behind the property

## Outputs
- Short MLS description (250–500 characters for tight MLS fields)
- Full listing description (300–600 words)
- Investor-focused description variant (lead with numbers: ARV, rent potential, cap rate)
- 3 headline options

## Steps

### Step 1 — Gather Property Details
Ask the user for the inputs listed above. Minimum required: address, type, beds/baths, key features, target buyer.

### Step 2 — Write Descriptions
Use the prompts below.

**Prompt — Full Listing Description:**
```
You are a real estate copywriter writing a listing description for [PROPERTY TYPE] at [ADDRESS].

Property details:
- [BEDS] bed / [BATHS] bath / [SQFT] sqft / [LOT] lot
- Year built: [YEAR]
- Key features: [FEATURES]
- Condition: [CONDITION]
- Target buyer: [TARGET BUYER]
- Price/ARV: [PRICE]

Write a compelling listing description (300–600 words) that:
1. Opens with a strong hook (emotional or benefit-driven)
2. Highlights the top 3–5 features in natural language (not bullet lists)
3. Describes the neighborhood/location appeal briefly
4. Ends with a clear call to action (schedule showing, submit offer, etc.)
5. Tone: professional but warm. Avoid clichés like "cozy," "charming," "nestled," or "boasts."
6. If target buyer is investor, lead with ROI potential and numbers.
```

**Prompt — Short MLS Description (250–500 chars):**
```
Compress the listing description into 250–500 characters maximum for MLS input. Hit the top 2 features and end with a CTA. No filler words.
```

**Prompt — Investor Blast Description:**
```
Rewrite the description for a cash buyer / investor audience. Lead with: ARV, current condition, renovation potential, estimated rent, and assignment/purchase price. Keep it under 200 words. Tone: deal-focused, direct, professional.
```

**Prompt — Headlines:**
```
Write 3 listing headline options for this property. Each should be under 10 words, benefit-driven, and make a buyer want to click. Avoid generic phrases.
```

### Step 3 — Review & Deliver
Present all outputs. Ask if the user wants to adjust tone, emphasize different features, or create platform-specific variations (Zillow, Facebook Marketplace, Craigslist).

## Example Prompts
- "Write a listing description for a 3/2 SFR in Lubbock, TX — just renovated, ARV $185k, targeting retail buyer"
- "Give me an investor blast for a duplex we're wholesaling at $120k, rents for $1,800/mo"
- "Write MLS description for a vacant lot in Amarillo — 0.5 acres, zoned R1, asking $28k"

## SEO Keywords to Inject (when applicable)
- "[City] homes for sale"
- "move-in ready [city]"
- "investment property [city]"
- "no HOA [city]"
- "cash flow rental [city]"

## Character Count Helper
```bash
echo -n "Your description text here" | wc -c
```

## Headline Styles to Vary
- Benefit-led: "3BR Income Property — Tenants in Place, Cash Flowing"
- Feature-led: "Fully Renovated Ranch with New Everything — Just Move In"
- Curiosity: "Why Are Investors Calling This the Best Buy on the Block?"

## Notes
- Always avoid fair housing violation language (don't reference demographics, schools by name for steering purposes, religion, etc.)
- For investor descriptions, include a disclaimer if sending via regulated channels: "All figures are estimates. Buyer to verify."
- Character count varies by MLS system — confirm with local MLS before submitting short description
