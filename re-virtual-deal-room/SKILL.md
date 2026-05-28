# Skill: Virtual Deal Room (#104)

## Description
Create organized virtual deal rooms for wholesale and JV deals. Packages all deal documents, photos, financials, and due diligence into a clean, shareable folder structure for JV partners, private lenders, and end buyers.

## When to Use
- Wholesaling a deal to end buyers and need a professional package
- Bringing in a JV partner or private lender who needs full deal access
- Closing a deal and need to organize all documents in one place
- Building credibility with sophisticated buyers or investors

## Deal Room Structure

```
[Deal Name] — [Address]/
├── 00_DEAL_SUMMARY.pdf          # One-page deal overview
├── 01_Financials/
│   ├── deal_analysis.xlsx       # Full pro forma
│   ├── repair_estimate.pdf      # Contractor bid or estimate
│   └── comps_report.pdf         # ARV comps from PropStream/MLS
├── 02_Photos/
│   ├── exterior/
│   ├── interior/
│   └── neighborhood/
├── 03_Documents/
│   ├── purchase_contract.pdf    # Contract with seller
│   ├── title_prelim.pdf         # Preliminary title report
│   ├── deed.pdf                 # Current deed
│   └── disclosures.pdf          # Any known issues disclosure
├── 04_Due_Diligence/
│   ├── property_info_sheet.pdf  # Square footage, lot, year built, zoning
│   ├── tax_history.pdf          # Tax assessment history
│   ├── permit_history.pdf       # Permit pulls (or note: none found)
│   └── neighborhood_report.pdf  # Crime, schools, walkability
└── 05_Next_Steps/
    ├── how_to_proceed.md        # Instructions for buyer/partner
    └── contact_sheet.md         # Key contacts (title, PM, Jake)
```

## How to Build a Deal Room

### Step 1 — Create Folder in Google Drive
```bash
# Using gog CLI
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com \
  gog drive mkdir "Deal Room — [Address]" --parent [DEALS_FOLDER_ID] --no-input
```

Or create via Drive API:
```bash
curl -X POST "https://www.googleapis.com/drive/v3/files" \
  -H "Authorization: Bearer [ACCESS_TOKEN]" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Deal Room — 1234 Oak St",
    "mimeType": "application/vnd.google-apps.folder",
    "parents": ["[DEALS_PARENT_FOLDER_ID]"]
  }'
```

### Step 2 — Generate the Deal Summary (00_DEAL_SUMMARY)
One-page deal tear sheet. Include:
```
DEAL OVERVIEW
Property: [address, city, state, zip]
Property Type: [SFR / Duplex / Multifamily]
Year Built: [year]
Sq Ft: [sqft] | Bed/Bath: [X/X]
Lot Size: [sqft or acres]

FINANCIAL SNAPSHOT
Asking Price: $[price]
ARV: $[ARV]
Estimated Repairs: $[low]–$[high]
Net Spread (ARV - Price - Repairs): $[spread]
Max Offer for Flipper (70% Rule): $[calc]
Gross Yield (if rental): [%] | Cap Rate: [%]

THE OPPORTUNITY
[2-3 sentences describing why this deal makes sense — location, demand, upside]

PHOTOS
[Link to photo folder]

NEXT STEPS
To move forward: [instructions — sign contract, send EMD, contact info]
Questions: Jake — [phone] | [email]
```

### Step 3 — Upload Financials
If deal analysis is in Excel, upload directly. If building from scratch, use this template:

**Pro Forma Fields (deal_analysis.xlsx)**
- Purchase Price
- Closing Costs (buyer side, ~1%)
- Repair Budget (itemized: roof, HVAC, plumbing, kitchen, bath, flooring, paint, landscaping)
- Total All-In Cost
- ARV
- Flip Profit Estimate (ARV - All-In)
- Flip ROI %
- Hold Analysis (if renting): Monthly Rent, NOI, Cap Rate, Cash-on-Cash
- Break-even Rent (covers PITI at X% down, 30yr)

### Step 4 — Set Sharing Permissions
```bash
# Share with a specific buyer/partner (editor or viewer)
curl -X POST "https://www.googleapis.com/drive/v3/files/[FOLDER_ID]/permissions" \
  -H "Authorization: Bearer [ACCESS_TOKEN]" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "reader",
    "type": "user",
    "emailAddress": "buyer@email.com"
  }'

# Share with anyone who has the link (for blast to buyer list)
curl -X POST "https://www.googleapis.com/drive/v3/files/[FOLDER_ID]/permissions" \
  -H "Authorization: Bearer [ACCESS_TOKEN]" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "reader",
    "type": "anyone"
  }'
```

### Step 5 — Generate Shareable Link
```bash
curl "https://www.googleapis.com/drive/v3/files/[FOLDER_ID]?fields=webViewLink" \
  -H "Authorization: Bearer [ACCESS_TOKEN]"
```

## Deal Room Email Template
```
Subject: Deal Package — [Address] | $[price] | $[ARV] ARV

Hey [Name],

Full deal package is ready for you:

📁 Deal Room: [Drive link]

Inside you'll find:
✅ One-page deal summary
✅ Full financials + pro forma
✅ Photos (inside + out)
✅ Purchase contract
✅ Comps report

Quick numbers:
- Asking: $[price]
- ARV: $[ARV]  
- Repairs: $[repair range]
- Potential spread: $[spread]

I have [X] other buyers looking at this. If you want to lock it, I need:
1. Signed assignment contract
2. $[EMD amount] earnest money to escrow at [title company]

Let me know if you have questions — happy to hop on a call.

— Jake
RE Reset | [phone]
```

## JV Deal Room Additions
For JV partner deals, add a `06_JV_Structure/` folder with:
- JV agreement draft (Jake 40% / Partner 60% typical structure)
- Capital contribution tracker
- Profit split summary
- Wire instructions for closings

## Notes
- Keep deal room active until closing + 30 days, then archive
- For HML/private lender requests, they'll want everything in 03_Documents + full financials
- Standardize naming: "Deal Room — [Street Address] — [City]"
- Log each new deal room in `mind/PROJECTS.md` with the Drive link and deal stage
