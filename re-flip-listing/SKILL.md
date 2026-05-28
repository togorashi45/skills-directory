# Skill: Flip Listing Description Generator (#105)

## Description
Takes property specs + renovation highlights and generates polished MLS listing descriptions with neighborhood research. Turns "3/2 flip, new kitchen" into a listing that sells.

## When to Use
- Flip is complete and ready to list on MLS
- Need a listing description for Zillow, Realtor.com, social media
- Updating listing copy after price reduction or market repositioning
- Creating "coming soon" marketing copy for pre-market buzz

## How It Works

### Step 1 — Gather Property Details

**Hard facts:**
- Address, city, neighborhood/subdivision
- Property type, beds, baths, sqft, lot size
- Year built, stories, garage (attached/detached, car count)
- HOA (Y/N, amount, what's included)
- School district

**Renovation highlights:**
- What was done (kitchen, baths, flooring, paint, roof, HVAC, windows, etc.)
- Quality level (builder grade, mid-range, high-end)
- Specific upgrades worth calling out (quartz counters, LVP flooring, tankless water heater, etc.)
- Before/after transformation scope (full gut vs. cosmetic refresh)

**Listing details:**
- List price
- Target buyer profile (first-time, family, investor, downsizer)
- Showing instructions
- Key selling points (view, location, school proximity, walkability)

### Step 2 — Research Neighborhood

Before writing, gather context:
- **Walkability/drive score** (Walk Score API or manual)
- **Nearby amenities** (parks, schools, shopping, dining)
- **Neighborhood vibe** (family-friendly, trendy, quiet, up-and-coming)
- **Recent sales activity** (hot market, stable, appreciating)
- **Notable features** (trails, mountain views, historic district, new development nearby)

### Step 3 — Generate Listing Description

**Structure (250–400 words optimal):**

1. **Opening hook** — One compelling line that creates emotion or highlights the best feature
2. **Renovation story** — What was done, quality signals, transformation language
3. **Room-by-room highlights** — Only the standout features, not every room
4. **Outdoor/lot** — Yard, patio, garage, parking, views
5. **Neighborhood/lifestyle** — Where you'll eat, play, commute
6. **Call to action** — Urgency-appropriate close

**Example output:**

```
Completely reimagined 3-bed, 2-bath in Trailhead — everything is new, move-in ready, and priced to sell.

This 1,650 sqft home just received a top-to-bottom renovation with zero shortcuts. New kitchen with quartz countertops, soft-close shaker cabinets, stainless steel appliances, and a massive island with seating for four. Both bathrooms gutted and rebuilt with modern tile, new vanities, and updated fixtures.

Throughout the home: new LVP flooring, fresh interior paint, updated lighting, and new baseboards. The bones are solid too — new roof (2026), updated electrical panel, and brand-new HVAC system with smart thermostat.

The primary suite features a walk-in closet and en-suite bath with double sinks and a tiled walk-in shower. Two additional bedrooms offer ample space — great for a growing family, home office, or guest room.

Outside: a spacious backyard with a new fence, covered patio, and room for entertaining. Two-car attached garage with fresh epoxy floor. Quiet street, established neighborhood.

Located in Trailhead with easy access to trails, parks, and top-rated Thompson School District. Minutes from I-25, Old Town Fort Collins restaurants, and Loveland shopping. Low HOA covers community spaces.

Tour today — this one won't last at this price point.
```

### Writing Rules

**DO:**
- Lead with the best feature (new kitchen, view, location, price)
- Use specific language: "quartz counters" not "updated counters"
- Paint a lifestyle picture — help buyers see themselves living there
- Mention the renovation scope (signals quality and value)
- Include neighborhood context — buyers buy locations, not just houses
- Use short sentences and scannable structure

**DON'T:**
- Use ALL CAPS (looks spammy)
- Say "motivated seller" (signals desperation)
- Use "cozy" (buyers read it as "small")
- List every single upgrade — hit the highlights
- Use real estate clichés without substance ("charming" means nothing)
- Exceed 400 words — MLS has limits and attention spans are short
- Use "investor special" on a retail flip (mixed signals)

### MLS Compliance Notes
- Don't include financing terms or owner incentives in the description (check local MLS rules)
- Don't reference other listings or agents
- Don't include discriminatory language (Fair Housing Act)
- Include disclaimer if photos are virtually staged

## Inputs
- Property specs (beds, baths, sqft, lot, year, address)
- Renovation details and quality level
- List price and target buyer profile
- Neighborhood/location context
- Photos (for reference, not inclusion in copy)

## Outputs
- **MLS-ready listing description** (250–400 words)
- **Social media version** (shorter, more casual, 100–150 words)
- **Email/text version** (for buyer list outreach, 2–3 sentences)
- **Headline options** (3–5 variations for MLS headline field)

## Notes
- The listing description is NOT the most important part of selling a house — photos are. But bad copy can lose a buyer who was interested from the photos.
- Always customize for the target buyer. First-time buyers care about move-in ready + schools. Investors care about rent potential + cap rate. Downsizers care about low maintenance + single story.
- Refresh the description if the listing goes past 30 DOM — same copy seen repeatedly creates "stale" perception.
- Great photos + great copy + right price = fast sale. Copy alone can't fix bad photos or wrong price.
