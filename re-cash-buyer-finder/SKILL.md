# Skill: Cash Buyer Finder (#31)

## Description
Identify and source active cash buyers from public deed records, auction platforms, REI groups, and online communities. Build a warm pipeline of buyers who are actively purchasing in your target markets — without spending money on lists.

## When to Use
- Starting or expanding a wholesale operation
- Entering a new market with no buyer relationships
- Supplementing existing buyer list with fresh contacts
- Finding buyers for a hard-to-move deal type (land, MH, commercial)

## Inputs
- Target market (city, state, or zip codes)
- Property type you wholesale (SFR, MF, land, MH)
- Price range of your deals
- Time period to search (last 3, 6, or 12 months)

## Outputs
- List of cash buyer names + entity names
- Property addresses purchased (for context/outreach)
- Contact research workflow
- Outreach message templates

## Steps

### Step 1: Pull Cash Deed Records (Free Method)
1. Go to your county assessor or clerk of courts website
2. Search deeds recorded in last 90 days
3. Filter for: Grantor = individual/LLC, no mortgage recorded (cash = no lien at closing)
4. Export or manually log: Buyer Name/LLC, Property Address, Sale Price, Date

**Prompt to organize raw data:**
```
I pulled these deed records from [county] county showing cash purchases in the last 90 days:
[paste records]

Organize into a table with: Buyer Name, Entity (if LLC), Address Purchased, Sale Price, Date.
Flag any buyers who appear more than once (repeat buyers = hot leads).
```

### Step 2: Research Buyer Contact Info
For each buyer found:
1. Search the LLC name on your state's Secretary of State website → registered agent name + address
2. Search on LinkedIn, Facebook, BiggerPockets for the individual name
3. Use a skip trace tool (BatchSkipTracing, PropStream) on the buyer's mailing address
4. Search Google: "[Buyer Name] real estate investor [city]"

**Prompt:**
```
I found this cash buyer in [county] deed records: [Name/LLC], purchased [address] for $[X] on [date].
How do I find their contact info? Give me a step-by-step research workflow.
```

### Step 3: Find Buyers on Auction Platforms
Check these platforms weekly for active buyers in your market:
- **Hubzu, Auction.com, XOME, Homie** — log who wins auctions
- **Real estate investor Facebook groups** — post "I have deals in [market], looking for buyers"
- **BiggerPockets marketplace** — search active investors in your market
- **REI meetup groups** (meetup.com) — attend and collect business cards

### Step 4: Source from REI Networks
```
Post this in local REI Facebook groups / BiggerPockets:

"Hey investors — I regularly wholesale [SFR / MF / land] in [market].
If you're actively buying in [zip codes], I'd love to add you to my VIP buyer list.
What's your buy box? DM me or drop your info below."
```

### Step 5: Verify and Add to Buyer List
Before adding to your database, verify each buyer with a quick call:
```
"Hey [Name], this is [You] — I found your name on a recent purchase at [address].
I wholesale [property type] in [market] and wanted to see if you'd be interested
in getting deal alerts from me. What does your buy box look like right now?"
```

### Step 6: Systematize With PropStream or BatchLeads
If you have PropStream or BatchLeads:
- Filter "Cash Transactions" in target market
- Last 6 months, SFR, price range $50k–$300k
- Export buyer list → skip trace → load into GHL

## Free Research Sources
| Source | What You Find |
|--------|--------------|
| County Clerk of Courts | Cash deed records |
| Secretary of State | LLC owner / registered agent |
| BiggerPockets | Investor profiles, forums |
| Facebook Groups | Active local buyers |
| LinkedIn | Professional investor profiles |
| Auction.com Winner Lists | Repeat cash buyers |
| REI Meetups | Face-to-face introductions |

## Outreach Message Templates

**Cold text to new buyer:**
```
Hey [Name], this is [You] with [Company]. Found your name on a recent cash purchase at [address].
I wholesale [property type] in [market] — would love to add you to my buyer list.
What's your current buy box? 
```

**Email follow-up:**
```
Subject: Wholesale deals in [Market] — are you buying?

Hi [Name],

I came across your recent purchase at [address] — nice acquisition.

I regularly find off-market [property type] deals in [market] ranging from $[X]–$[X].

If you're actively buying, I'd love to send you our next deal before it goes to the full list.

What does your buy box look like?

[Signature]
```

## Example Prompts
- "I'm entering the [city] market — help me find cash buyers using county records"
- "How do I find who's been buying in zip code [12345] in the last 6 months?"
- "Write an outreach message for a cash buyer I found on a deed record"
- "What Facebook groups should I join to find buyers in [state]?"

## Notes
- Focus on repeat buyers first — they close fast and reliably
- LLC names often hide the real buyer; always find the human behind it
- Attend local REI meetups monthly — relationships are your best buyer source
- Update your buyer database every time you close a deal (add the end buyer)
