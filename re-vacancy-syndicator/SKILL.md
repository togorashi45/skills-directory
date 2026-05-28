# Vacancy Syndicator — Skill #165

## Description
Distribute a rental vacancy to all major listing platforms in one workflow. Takes a property profile and generates platform-optimized listings for Zillow, Apartments.com, Facebook Marketplace, Craigslist, Furnished Finder (MTR), and Airbnb (STR). Eliminates manual re-entry across platforms and ensures consistent, professional listing copy everywhere.

> **Related:** Skill #163 (Market Rent Analyzer) for pricing. Skill #164 (Self-Showing Coordinator) for prospect access and follow-up after the listing goes live.

## When to Use
- Listing a vacant unit for the first time
- Re-listing after a tenant departure
- Syndicating a BRRRR or flip-to-rent property
- Updating a listing across platforms after a price drop
- Creating a mid-term rental (MTR) listing on Furnished Finder

## Inputs
- Property address (or city/neighborhood if address-sensitive)
- Beds / baths / square footage
- Property type: SFR, duplex, triplex, condo, apartment
- Available date
- Monthly rent (from Skill #163 if not yet priced)
- Lease type: long-term (12-month), month-to-month, mid-term (1–6 months), short-term
- Amenities: garage, W/D in-unit, W/D hookups, yard, pets allowed, A/C, heat type, parking
- Condition / description highlights (what makes this unit stand out)
- Photos available: Y/N (remind owner if no photos — listings without photos get 60–80% fewer inquiries)
- Pet policy and deposit
- Utilities included: which ones (water, gas, electric, trash)
- Application link or contact method
- Self-showing link (from Skill #164) if available

## Outputs
- Platform-specific listing copy for each target channel
- Character count validation (Craigslist, Facebook have limits)
- Headline variants (3 options per platform)
- Photo guidelines and recommended shot list
- Syndication checklist (mark off as each goes live)
- Price drop calendar (if unit sits past 14 days)

## Steps

### 1. Gather Inputs
Confirm all required inputs. Pricing must be set before syndication. If not priced, run Skill #163 first.

### 2. Generate Core Listing Copy

Build the master listing first. All platforms pull from this:

```
[PROPERTY TYPE] FOR RENT — [Beds]bd/[Baths]ba | [City, State]
Available: [Date] | $[Rent]/mo

[2–3 sentence hook: lead with the best feature, not the address]

HIGHLIGHTS:
• [Sqft] sq ft | [Property type]
• [Top amenity 1]
• [Top amenity 2]
• [Top amenity 3]
• Pets: [Allowed/Not allowed — if allowed: breeds/weight limit/deposit]
• Utilities: [List included / All tenant-paid]
• Parking: [Street/Garage/Driveway]
• Lease: [12-month / MTR / MTM]

ABOUT THE AREA:
[2 sentences: walkability, proximity to major employers, shopping, schools]

HOW TO APPLY:
Schedule a self-showing: [link]
Apply online: [link]
Questions: [contact name + phone/email]

No section 8. [Or: Section 8 welcome.] Credit and income verification required.
[Security deposit: $X | App fee: $X]
```

**Hook formula (lead sentence):** Open with the best physical feature + location context. Examples:
- "Spacious 3-bed SFR with a fully fenced yard in a quiet neighborhood — 10 minutes from [major employer]."
- "Freshly updated 2-bed/1-bath near [walkable area] — new kitchen, in-unit W/D, and a 1-car garage."
- "Mid-term furnished rental available now — perfect for traveling professionals and corporate relocation."

### 3. Platform-Specific Versions

**ZILLOW / TRULIA (via Zillow Rental Manager)**
- Character limit: ~2,000 characters for description
- No HTML — plain text only
- Lead with rent and availability
- Include: beds, baths, sqft, amenities, pets, utilities, application link
- Photos: 8–20 recommended; first photo = hero shot
- Post at: https://www.zillow.com/rental-manager/

```
[PROPERTY TYPE] — [Beds]bd/[Baths]ba — [Sqft] sq ft
Available [Date] | $[Rent]/month

[2-sentence hook]

Includes: [amenities as comma list]
Pets: [policy]
Utilities: [policy]
Lease: [type]

Schedule showing: [link]
Apply: [link]
```

**APARTMENTS.COM / COSTAR GROUP (covers Apartments.com, ApartmentList, ApartmentFinder)**
- Character limit: 4,000 characters
- Supports amenity checkboxes (fill those in separately in the platform UI)
- Description supplements the form fields — avoid repeating what's in checkboxes
- Focus description on narrative: neighborhood, lifestyle, unit highlights

**FACEBOOK MARKETPLACE**
- Character limit: 2,000 characters (enforced hard limit)
- First photo is most important — FB shows it as thumbnail in feed
- Post in: Facebook Marketplace → Rentals category; also post in local RE/rental groups
- Do NOT include full address until prospect messages you (security risk for vacant units)
- Use neighborhood or cross-streets instead: "Near [Intersection] in [Neighborhood]"

```
[Beds]bd/[Baths]ba [Property Type] — $[Rent]/mo — [City, State]
Available [Date]

[Hook sentence]

Key features:
- [Sqft] sq ft
- [Amenity 1]
- [Amenity 2]
- [Amenity 3]
- Pets: [policy]
- Utilities: [policy]

Self-showing available — message me for instructions.
[Application link if comfortable sharing]
```

**CRAIGSLIST**
- Character limit: None enforced, but keep under 1,500 characters — long posts look spammy
- HTML allowed but basic only (no CSS)
- Category: Housing → Apts/Housing for Rent
- Include location pin but NOT full address in body (use cross streets)
- Renew every 48 hours — Craigslist posts expire fast

```
[Beds]bd/[Baths]ba [Property Type] — $[Rent]/mo — [City]

[Hook sentence]

Features:
- [Sqft] sq ft | Available [Date]
- [Amenities as bullets]
- Pets: [policy] | Security deposit: $[amount]
- Utilities: [policy]

Self-showing: [link]
Apply: [link]
[Contact name + phone]
```

**FURNISHED FINDER (Mid-Term Rentals — 1–6 months)**
Use only for MTR listings. Furnished Finder's audience is traveling nurses, corporate relo, insurance displacement.

- Pricing: 1.5–2.5x LTR rate depending on furnishing quality
- Must include: "Furnished" status, all utilities included (or which ones), Wi-Fi, kitchen equipment list
- Audience: traveling nurses (most common), corporate travelers, relocation clients
- Platform: https://www.furnishedfinder.com — create an account, list manually

```
FURNISHED [Property Type] — [Beds]bd/[Baths]ba | Available [Date]
$[Rent]/mo | 30-day minimum | [City, State]

[Hook — lead with furnished status and ideal tenant type]

WHAT'S INCLUDED:
- Fully furnished (beds, couch, dining set, full kitchen)
- Utilities included: [list all or specify which]
- High-speed Wi-Fi
- W/D [in-unit / in-building]
- [Additional amenity]

IDEAL FOR: Traveling nurses, corporate relocation, insurance housing needs

Min stay: 30 days | Max stay: 180 days
Pets: [policy]

Message to book or for more info.
```

**AIRBNB / VRBO (Short-Term Rentals — less than 30 days)**
Only applicable if property is STR-legal in the jurisdiction. Verify local ordinances before listing.

- Set up listing through Airbnb host dashboard: https://www.airbnb.com/host/homes
- Photos are critical — Airbnb listings with professional photos earn 40% more bookings
- Pricing: dynamic (use Airbnb Smart Pricing or PriceLabs)
- Description: focus on experience, not specs
- House rules: pets, parties, smoking, check-in/out times
- Note: STR analysis belongs in Skill #163 (STR note section)

### 4. Photo Guidelines

If no photos exist, generate a shot list for the owner:

```
RECOMMENDED PHOTOS — [Address]
================================
MUST HAVE:
1. Hero exterior shot (front of property, daytime, clean)
2. Living room (widest angle, natural light)
3. Kitchen (full view showing appliances + counters)
4. Primary bedroom (full room, natural light)
5. Bathroom(s)
6. Any major amenity (garage, yard, deck, W/D)

GOOD TO HAVE:
7. Secondary bedrooms
8. Dining area
9. Storage/closets
10. Neighborhood shot (park, street, nearby amenity)

TIPS:
- Shoot during day, all lights on, windows open
- Declutter completely — no personal items visible
- Landscape mode (horizontal) only — portrait crops poorly in listings
- 10–20 photos = 60% more inquiries vs. fewer than 5
- Do NOT use dark, blurry, or wide-angle fisheye shots
```

### 5. Syndication Checklist

```
SYNDICATION CHECKLIST — [Address]
=====================================
[ ] Zillow Rental Manager — posted [date]
[ ] Apartments.com — posted [date]
[ ] Facebook Marketplace — posted [date]
[ ] Craigslist — posted [date] (renew every 48h)
[ ] Furnished Finder — [N/A or posted date] (MTR only)
[ ] Airbnb/VRBO — [N/A or posted date] (STR only)
[ ] Local Facebook Groups — posted [date]
[ ] Property website or Linktree — updated [date]

Active since: [date]
Days on market: [tracking start]
```

### 6. Price Drop Calendar

If unit has not received a qualified application within:

| Days on Market | Action                                                      |
|----------------|-------------------------------------------------------------|
| 7 days         | Check: Are showings happening? If no showings = price issue |
| 14 days        | Drop price $50–100 or improve listing photos/copy           |
| 21 days        | Drop price $100–150 and refresh all platform listings       |
| 30+ days       | Consider MTR conversion or concessions (1st month discount) |

Note: Days-on-market benchmarks by price point from Skill #163 (Conservative = 7-14 days, Market Rate = 14-21 days).

### 7. Output Summary Block

```
VACANCY SYNDICATION SUMMARY
=============================
Property:    [Address] — [Beds]bd/[Baths]ba | [Sqft] sqft
Rent:        $[Rent]/mo | Available: [Date]
Lease Type:  [Long-term / MTR / STR]

PLATFORMS LIVE:
✅ Zillow         — posted [date]
✅ Apartments.com — posted [date]
✅ Facebook       — posted [date]
✅ Craigslist     — posted [date] (renew [date])
⬜ Furnished Finder — [N/A / pending]
⬜ Airbnb         — [N/A / pending]

SHOWING LINK: [self-showing URL]
APPLICATION:  [application link]
CONTACT:      [PM name + phone]

Price review: If no application by [date + 14 days] → drop $[X]/mo
```

## Rules of Thumb
- Zillow and Facebook drive the most inbound for most markets. Do those first.
- Craigslist still works in secondary/tertiary markets — do not skip it.
- Photos beat copy every time. One great photo outperforms five paragraphs.
- First listing within 24 hours of unit becoming available = 30–50% faster lease-up.
- Renew Craigslist every 48 hours — unlisted posts disappear from search fast.
- If showing 5+ times with zero applications: it is not a marketing problem, it is a price or condition problem.
- Mid-term listing on Furnished Finder costs nothing ($0 to list) — always worth doing for 30+ day vacancies.
