---
name: marketplace-monitor
description: Monitor Facebook Marketplace, Craigslist, Zillow FSBO, and other listing platforms for off-market real estate deals, For Sale By Owner properties, and wholesale opportunities. Use when sourcing deals outside the MLS, finding motivated sellers, or building a pipeline of off-market inventory. Outputs filtered leads with seller contact info and deal potential assessment.
---

# Marketplace Monitor

Systematically monitor online marketplaces for real estate opportunities including FSBO listings, wholesale deals, motivated sellers, and off-market inventory.

## When to Use

- Daily lead sourcing routine
- Building off-market deal pipeline
- Finding wholesale opportunities
- Sourcing rental properties
- Identifying motivated sellers outside MLS

## Platforms to Monitor

### Primary Platforms
1. **Facebook Marketplace** - FSBO, rental listings, motivated sellers
2. **Craigslist** - FSBO, rental scams to avoid, wholesale posts
3. **Zillow FSBO** - Direct owner listings
4. **FSBO.com** - Dedicated FSBO platform
5. **ForSaleByOwner.com** - National FSBO site

### Secondary Platforms
6. **Offerpad** - iBuyer listings, price drops
7. **Opendoor** - iBuyer inventory
8. **Auction.com** - Auction listings
9. **Hubzu** - Bank-owned auctions
10. **XOME** - Auction platform

### Niche Platforms
11. **LandWatch** - Land and rural properties
12. **LoopNet** - Commercial opportunities
13. **Apartments.com** - Rental arbitrage opportunities

## Search Criteria by Strategy

### Wholesale Strategy
- Keywords: "motivated seller," "cash only," "as-is," "investor special," "needs work," "handyman special," "fixer upper"
- Price: Below 70% of estimated ARV
- Days listed: 7+ (indicates lack of retail interest)
- Condition: Explicitly mentions repairs needed

### Rental Strategy
- Keywords: "investor special," "rental ready," "turnkey," "cash flow"
- Price: Meets 1% rule or better (monthly rent = 1%+ of purchase price)
- Location: Target neighborhoods with strong rental demand

### Flip Strategy
- Keywords: "fixer upper," "renovation needed," "cosmetic only," "great bones"
- Price: 60-75% of ARV minus rehab estimate
- Days listed: Any (fresh listings = less competition)

### Creative Finance Strategy
- Keywords: "flexible terms," "owner finance," "take over payments," "assume loan"
- Equity: Low equity or underwater properties
- Motivation: High motivation indicators in description

## Daily Monitoring Workflow

### Step 1: Platform Scan (30 minutes)
1. Facebook Marketplace - Set filters: Real Estate, For Sale, [Your City], Last 24 hours
2. Craigslist - Housing > Real Estate For Sale, search "owner" + "for sale by owner"
3. Zillow FSBO - Filter by zip codes, sort by Newest
4. Check saved searches for new matches

### Step 2: Lead Capture (15 minutes)
For each promising listing, capture:
- Platform and listing URL
- Property address
- Asking price
- Days on market
- Key details from description
- Seller contact method
- Photos (if available)

### Step 3: Quick Qualify (15 minutes)
Apply Lead Auto-Qualifier framework to each captured lead:
- Estimate motivation from description
- Research property (Zillow, county records)
- Estimate ARV and equity position
- Assign preliminary score

### Step 4: Outreach Queue (10 minutes)
Add qualified leads to outreach queue:
- Hot leads (score 70+): Same-day contact
- Warm leads (score 50-69): Next-day contact
- Cold leads (score 30-49): Weekly batch outreach

## Listing Red Flags (Auto-Disqualify)

- No photos or only 1-2 photos
- Price too good to be true (likely scam)
- Seller requests wire transfer or unusual payment
- Listing requires "application fee" to view
- Vague location ("near downtown" without address)
- Multiple duplicate listings across platforms
- Seller claims to be "out of country" or "overseas"
- Requests communication outside platform immediately

## Listing Green Flags (Priority)

- Detailed description with specific issues disclosed
- Multiple photos showing condition
- Explicit motivation mentioned (relocation, divorce, inherited)
- Listed for 14+ days without price drops
- Seller open to creative terms
- Property located in target neighborhood
- Price below comparable sales

## Outreach Templates

### Initial Contact - FSBO
```
Hi [Name], I saw your listing for [Address] on [Platform]. I'm a local real estate investor looking to buy another property in [Area]. Do you have a few minutes to chat about your property? I'd love to learn more about your timeline and see if we might be a fit. Thanks! - [Your Name]
```

### Follow-Up - No Response (3 days)
```
Hi [Name], following up on my message about [Address]. I buy houses as-is for cash and can close quickly. If you're still looking to sell, I'd love to make you an offer. Are you available for a quick call this week?
```

## Automation Opportunities

### IFTTT/ Zapier Triggers
- New Craigslist post matching criteria → Add to Google Sheet
- Zillow price drop alert → Notify via email
- Facebook Marketplace new listing → Send to CRM

### Scraping Tools
- **Instant Data Scraper** (Chrome) - Export Craigslist/FB Marketplace results
- **Apify** - Automated scraping with scheduling
- **ParseHub** - Point-and-click web scraping

## Tracking Spreadsheet Columns

| Date Found | Platform | Address | Price | Est. ARV | Score | Status | Contact Date | Notes |
|------------|----------|---------|-------|----------|-------|--------|--------------|-------|

## Key Performance Indicators

- Listings reviewed per week: 50+
- Leads captured per week: 10-20
- Qualified leads per week: 3-5
- Appointments set per month: 2-4
- Contracts signed per quarter: 1-2

## Scripts

### Listing Parser (scripts/listing-parser.md)
Standard format for extracting key info from marketplace listings across platforms.

### Deal Flag Criteria (scripts/deal-flag-criteria.md)
Automated criteria for flagging high-potential listings based on keywords and metrics.
