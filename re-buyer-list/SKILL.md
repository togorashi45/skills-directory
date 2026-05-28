# Skill: Buyer List Manager (#30)

## Description
Manage, segment, and maintain a high-quality cash buyer database. Organize buyers by buy-box preferences (price range, property type, location, condition tolerance), track deal history, and route wholesale deals to the right buyers instantly. Integrates with GHL CRM for lifecycle tracking.

## When to Use
- Adding new cash buyers to the database
- Segmenting buyers for a specific deal blast
- Updating buyer preferences after a deal
- Cleaning/deduplicating the buyer list
- Finding the best-fit buyer for a property under contract

## Inputs
- Buyer contact info (name, phone, email)
- Buy-box criteria: zip codes, price range, property types, condition (turnkey/cosmetic/full gut)
- Deal history (how many deals closed, avg price paid, timeline)
- Funding type: cash, hard money, private lender
- Close speed preference (5, 10, 14, 21 days)

## Outputs
- Segmented buyer profile record
- Matched buyer shortlist for a specific deal
- Buyer database export (CSV)
- GHL contact tag structure
- Dedup report

## Steps

### Step 1: Add/Update Buyer Profile
Collect these fields for every new buyer:
```
Name:
Company:
Phone:
Email:
Markets (zip codes or city/state):
Price Range: Min $ ___ / Max $ ___
Property Types: SFR / MF / Commercial / Land / MH
Condition Tolerance: Turnkey / Cosmetic / Full Gut / Any
Close Speed: ASAP / 5 days / 10 days / 14 days / 21+ days
Funding: Cash / Hard Money / Private
Last Active: [date of last deal or contact]
Notes:
```

### Step 2: Tag in GHL
Apply these standard tags in GHL:
- `buyer-active` / `buyer-inactive`
- `buyer-cash` / `buyer-hm` / `buyer-private`
- `market-[city]` or `zip-[zip]`
- `price-under-100k` / `price-100-200k` / `price-200-400k` / `price-400k-plus`
- `condition-any` / `condition-turnkey` / `condition-cosmetic` / `condition-gut`
- `speed-asap` / `speed-10d` / `speed-21d`

### Step 3: Match Deal to Buyers
When a property goes under contract, run this prompt:

```
I have a deal at [address] with these details:
- List price: $[X]
- ARV: $[Y]
- Condition: [turnkey/cosmetic/gut]
- Zip code: [zip]
- Close needed: [timeline]

From my buyer database, identify the top buyers who match:
1. Price range includes $[X]
2. Buys in [zip] or nearby market
3. Accepts [condition] condition
4. Can close in [timeline]

Output: ranked buyer shortlist with name, phone, and why they match.
```

### Step 4: Segment for Deal Blast
Generate a segmented contact list for a deal blast email/SMS:
```
Pull all buyers who match:
- Market: [city/zip]
- Max price: $[X]
- Condition: [gut/cosmetic/turnkey]
- Status: active (contacted in last 90 days)

Format as: Name | Phone | Email | Last Contact Date
```

### Step 5: Dedup and Clean
Run monthly: flag buyers with no contact in 180+ days as `buyer-inactive`. Archive buyers with bounced emails or disconnected phones.

## GHL Integration
- Create a "Buyer List" pipeline in GHL
- Stages: New Lead → Verified Buyer → Active Buyer → Inactive
- Use tags (Step 2) for smart list filtering
- Trigger automated follow-up sequence when a new buyer is added

## Buyer Profile Template (for quick capture)
```
NEW BUYER INTAKE
================
Name: 
Company: 
Phone: 
Email: 
Markets: 
Price Range: $____ – $____
Property Type: SFR / MF / Land / MH
Condition: Any / Turnkey / Cosmetic / Gut
Close Speed: ___ days
Funding: Cash / HML / Private
Referral Source: 
Notes: 
Date Added: 
```

## Example Prompts
- "Add this buyer to my list: [paste info]"
- "Find buyers for my deal at [address], $120k, gut rehab, needs to close in 10 days"
- "Who are my top 5 buyers in the [city] market?"
- "Segment my list for a deal blast on a $85k turnkey SFR in [zip]"
- "Flag all buyers I haven't contacted in 6+ months"

## Segmentation (from cash-buyer-list)

Segment buyers by activity:
- **Hot** — Bought or made offer in last 90 days, responsive
- **Warm** — Active 90-180 days ago, engagement dropped
- **Cold** — No activity 180+ days, needs reactivation
- **Type** — Rehabber, landlord, wholesaler, developer

### Reactivation Template
**Subject:** Got a deal for you — [Market]

> Hey [Name], it's been a minute. I've got a [property type] coming up in [area] — [quick 1-line deal summary].
> Fits your buy-box based on what you've told me before.
> Want the numbers? Reply or text me and I'll send the full breakdown.
> — [Your name]

### Buy-Box Matcher Checklist
When evaluating if a buyer fits a deal:
- [ ] Deal zip in their target market?
- [ ] Price within their range?
- [ ] Property type match?
- [ ] Rehab level within tolerance?
- [ ] Can they close in required timeframe?
- [ ] Cash/proof of funds confirmed or on file?

## Notes
- Keep buyer profiles current — stale lists kill deals
- Call new buyers within 24h of first contact to verify buy-box
- After each deal blast, update "Last Contacted" date in GHL
- The best buyer list is one you actively maintain, not just collect
