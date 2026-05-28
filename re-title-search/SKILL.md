# Title Search Automator — Skill #38

Pull preliminary title information from county records and public databases for real estate due diligence.

## Trigger Phrases
- "run a title search on [address]"
- "check title for [property]"
- "pull county records for [address]"
- "who owns [address]"
- "title search [address]"

## What This Skill Does
1. Looks up property ownership and basic title info from public records
2. Identifies current owner, deed history, and any flags
3. Outputs a structured title summary for due diligence

## Data Sources (Free / Public)
- **Texas**: https://propaccess.trueautomation.com (most TX counties)
- **Potter County Appraisal District**: https://www.pottercad.org
- **Randall County Appraisal District**: https://www.randallcad.org
- **ATTOM Data** (if API key available): property + deed history
- **County Clerk records** (search by owner name for deed transfers)
- **TX THECB / comptroller**: for tax liens

For counties outside TX, use the state's county assessor lookup.

## Process

### Step 1 — Identify County
Extract county from address. Default: Potter County (Amarillo, TX area).

### Step 2 — Look Up Appraisal District

```bash
# Use browser tool to navigate to county CAD site
# Search by address or owner name
# Extract: Owner name, legal description, assessed value, tax status
```

Use the `browser` tool to navigate and snapshot the appraisal district site.

Example:
```
browser navigate to https://propaccess.trueautomation.com/clientdb/?cid=12
Search for: [address]
Snapshot and extract: owner name, legal description, market value, tax year, delinquent taxes
```

### Step 3 — Deed History Check
Search county clerk records for deed transfers in the last 5–10 years.

### Step 4 — Flag Issues
Common red flags to note:
- Multiple owners (need all signatures)
- Recent transfer (potential chain of title issue)
- Tax delinquency
- Probate/estate listed as owner
- Trust or LLC ownership (need operating agreement)
- Out-of-state owner (harder to contact)

### Step 5 — Output Summary

```
PRELIMINARY TITLE SUMMARY
Property: {{address}}
Date Run: {{date}}
Source: {{county}} Appraisal District + County Clerk

OWNERSHIP
Current Owner(s): {{owner_name}}
Vesting: {{how title is held — joint tenancy, individual, trust, LLC}}
Acquired: {{date of last deed transfer}}
Prior Owner: {{previous owner}}

PROPERTY INFO
Legal Description: {{legal_desc}}
Parcel ID / Account #: {{parcel_id}}
Assessed Value: ${{assessed_value}}
Market Value: ${{market_value}}

TAX STATUS
Current Year Taxes: ${{annual_tax}}
Delinquent Taxes: {{yes/no — amount if yes}}

FLAGS / NOTES
{{list any issues found}}

RECOMMENDATION
{{Clear to proceed / Needs attorney review / Do not buy without resolving X}}
```

### Step 6 — Save & Deliver
Save summary as `.docx` and upload to Drive. Return link.

## Notes
- This is a **preliminary** search only — not a title commitment or title insurance
- Always recommend full title search through a title company before closing
- For Texas properties: check Texas Comptroller for franchise tax liens on LLCs
- Probate properties need specialized handling — flag immediately
- Mechanic's liens, HOA liens, and judgment liens won't show in CAD — need full search

## Limitations
- Free public data is often 6–12 months behind
- Doesn't catch all encumbrances, easements, or survey issues
- Cannot replace a licensed title search for closing

## Brand
Title summary formatted as professional RE Reset due diligence document. Dark Green header, clean table layout.
