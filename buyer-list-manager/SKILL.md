# Buyer List Manager

Build, organize, and activate your cash buyer list. The most valuable asset in wholesale is your buyer list. This skill manages it end to end.

## When to Use

- Building a buyer list from scratch
- Adding new buyers from networking, closings, or inbound
- Segmenting buyers by area, budget, property type, or buy box
- Blasting a new deal to the right buyers fast
- Tracking buyer activity and deal history
- Cleaning a stale list (removing inactive, updating contacts)

## What It Does

1. **Adds** buyers with structured profiles (name, contact, buy box, proof of funds, close speed)
2. **Segments** by criteria (ZIP, property type, price range, close speed, financing type)
3. **Scores** buyers by reliability and track record
4. **Matches** deals to buyers automatically
5. **Blasts** deal alerts to matching buyers
6. **Tracks** buyer engagement and deal outcomes
7. **Cleans** list periodically (verify contacts, remove inactive)

## Buyer Profile Schema

```
BUYER PROFILE
- Name / Company
- Phone (primary)
- Email
- Type: Cash | Hard Money | Conventional | Creative
- Price Range: $ min - $ max
- Areas: ZIP codes or neighborhoods
- Property Type: SFR | Multi | Commercial | Land | Mixed
- Strategy: Flip | Hold | Wholesale | BRRRR | Development
- Close Speed: 3 days | 7 days | 14 days | 30+ days
- Proof of Funds: Yes | No | Pending
- POF Document: [link]
- Avg Deal Size: $ amount
- Deals Closed: # (with you)
- Last Active: date
- Source: Networking | Deal | Inbound | Referral | Driving4Dollars | Online
- Rating: A (repeat buyer) | B (closed 1+) | C (verified, no deals) | D (unverified)
- Notes: free text
- Tags: [any custom tags]
```

## Inputs

| Input | Required | Description |
|-------|----------|-------------|
| action | Yes | add, segment, match, blast, score, clean, report |
| buyer_data | For add | Buyer profile fields |
| property | For match/blast | Property address, price, type, area |
| segment_criteria | For segment | Filters to apply |
| message_template | For blast | Deal alert message (or use default) |
| output_format | No | markdown, table, csv, ghl-contacts, vcf |

## Workflow

### Add Buyer
1. Collect buyer profile data (name, phone, email, buy box)
2. Validate: phone format, email format, no duplicates
3. Assign initial rating (D if unverified, C if POF provided)
4. Tag with source
5. Add to master list + GHL contacts (if integrated)
6. Confirm addition with summary

### Segment
1. Ask for criteria (or use defaults: area + price range)
2. Filter buyer list
3. Return count + list of matching buyers
4. Optionally export segment as CSV or GHL list

### Match (Deal-to-Buyer)
1. Input: property address, price, type, area, ARV, repair estimate
2. Auto-filter buyers by:
   - Area match (ZIP or neighborhood)
   - Price range (within buyer's range)
   - Property type match
   - Close speed (if time-sensitive deal)
3. Rank matches by: rating (A first), then deal history, then close speed
4. Output: ranked list of matching buyers with contact info and match reason

### Blast (Deal Alert)
1. Input: property details
2. Auto-match to relevant buyers
3. Generate deal alert message using template:
   ```
   NEW DEAL - {address}
   Price: ${price} | ARV: ${arv} | Repair: ${repair}
   Type: {type} | Area: {area}
   Close: {close_speed} | Assignment: ${fee}
   
   {1-2 line description of upside}
   
   Reply YES for details and photos.
   ```
4. Send via SMS (preferred) or email
5. Track: sent count, delivery rate, reply rate, viewing count

### Score Buyers
1. Review deal history with each buyer
2. Update ratings:
   - A: Closed 2+ deals with you, fast closer, no flaking
   - B: Closed 1 deal, reliable
   - C: Verified buyer (POF on file), no deals yet
   - D: Unverified, no POF, hasn't responded to 3+ deals
3. Flag: D-rated buyers who haven't responded in 90 days (stale)

### Clean List
1. Identify stale buyers (no activity 90+ days)
2. Verify phone numbers (carrier lookup or SMS ping)
3. Flag invalid numbers
4. Mark inactive buyers (option: remove or archive)
5. Report: X verified, Y invalid, Z stale, W removed

### Report
1. Summary stats: total buyers, by rating, by area, by type
2. Top 10 most active buyers
3. Areas with fewest buyers (need recruitment)
4. Deals closed by buyer
5. Response rate by buyer

## Buyer List Building Tactics

### Quick Start (Build List in 7 Days)
1. **Day 1-2**: Pull contacts from phone, email, GHL. Add anyone who's ever asked about a deal.
2. **Day 3**: Post on Facebook RE groups: "Building my cash buyer list for Dallas. Drop your info below or DM me."
3. **Day 4**: Attend 1 local REIA meeting. Collect 5-10 contacts.
4. **Day 5**: Pull buyers from closed deals (title company, closing attorney).
5. **Day 6**: Search "we buy houses" + your market. Call 10. Add the real ones.
6. **Day 7**: Clean and organize. Send welcome message to all new adds.

### Ongoing Recruitment
- Every closed deal: add the buyer
- Every REIA: add 3-5 contacts
- Every "we buy houses" sign: call and add
- Every wholesaler you co-wholesale with: add their end buyers
- Facebook group posts: add commenters who ask about deals
- MLS: track cash purchases in your farm areas, mail the buyer

## GHL Integration

- Master buyer list as GHL contacts with custom fields
- Tags: buyer-A, buyer-B, buyer-C, buyer-D, buyer-cash, buyer-hml, buyer-creative
- Pipeline: Buyer Engagement (New Lead → Verified → Active Buyer → Repeat Buyer)
- Blast via GHL SMS or email campaigns
- Workflow: New buyer added → auto-send welcome text → ask for POF and buy box

## Integration Points

- **GHL**: Contact management, SMS blast, pipeline tracking
- **ClickUp**: Follow-up tasks, recruitment tasks
- **Google Drive**: POF documents, buyer agreements
- **Supabase**: Buyer data for analytics and matching queries
- **SMS**: Deal blast delivery (via GHL or Twilio)
- **Realtor.com / Zillow**: Match deal to buyer buy box by area

## Rules

- Never share buyer list with other wholesalers (your list is your competitive advantage)
- Always get permission before adding to SMS list (TCPA compliance)
- POF expires. Request updated POF every 6 months.
- Rate every buyer after each deal interaction
- Archive, don't delete. Old buyers come back.
- Keep personal notes. "Prefers text, not call" or "Only wants south Dallas" is gold.
- Default blast is SMS. Email is backup. Call is for A-rated buyers only.
- Track blast metrics. If response rate drops below 5%, your message or list needs work.

## Examples

**Input:** "Add buyer: Mike Johnson, 214-555-1234, cash, $100K-$250K, South Dallas SFR, flip, 7-day close, has POF"
**Output:** Buyer added. Rating: C (verified, POF on file). Segment: South Dallas Cash Flippers (12 buyers in this segment). Added to GHL.

**Input:** "Match deal: 123 Oak Ave, Dallas 75216, $95K, SFR, ARV $165K, repair $25K"
**Output:** 8 matching buyers found. Ranked by rating and deal history. Top match: Mike Johnson (A-rated, 4 deals closed, 7-day close). Blast ready for 8 buyers.

**Input:** "Blast the Oak Ave deal to matching buyers"
**Output:** Deal alert sent to 8 buyers via SMS. 6 delivered, 2 pending. Template used: NEW DEAL format. Tracking: reply rate, viewing count.