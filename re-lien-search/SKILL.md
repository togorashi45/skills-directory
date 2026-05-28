# Lien Search — Skill #39

Search for liens, judgments, tax debts, and encumbrances on properties and individuals for real estate due diligence.

## Trigger Phrases
- "run a lien search on [address/owner]"
- "check for liens on [property]"
- "any judgments against [owner name]"
- "what liens are on [address]"
- "lien search [address]"

## What This Skill Does
1. Searches multiple public databases for liens and encumbrances
2. Identifies tax liens, judgment liens, mechanic's liens, HOA liens
3. Outputs a structured lien report

## Lien Types to Search
- **Property Tax Liens** — delinquent county/city property taxes (auto-senior lien in TX)
- **Federal Tax Liens** (IRS) — filed against owner, follow the person
- **State Tax Liens** — TX Comptroller liens
- **Judgment Liens** — court judgments attached to property
- **Mechanic's Liens** — contractor/sub-contractor claims
- **HOA Liens** — homeowner association assessments
- **Mortgage/Deed of Trust** — existing financing (not technically a lien but encumbrance)
- **Lis Pendens** — pending litigation affecting title

## Data Sources

### Property Tax Liens
- County Appraisal District (CAD) website — delinquent tax status
- Potter County: https://www.pottercad.org
- Randall County: https://www.randallcad.org
- Texas: https://propaccess.trueautomation.com

### Federal Tax Liens (IRS)
- PACER (federal court records) — requires account
- County Clerk UCC/lien filings — IRS files locally
- Search by owner name at county clerk

### Texas State Tax Liens
- TX Comptroller: https://comptroller.texas.gov/taxes/franchise/
- Search by entity name for franchise tax liens on LLCs

### Judgment Liens
- County District Court records (search by defendant name)
- Texas Online: https://www.txcourts.gov
- Local county clerk: search "judgment" + owner name

### Mechanic's Liens
- County Clerk records — search by property address or owner
- TX mechanic's liens must be filed with county clerk

### HOA Liens
- Contact HOA directly or check with title company
- Some TX counties have online HOA lien records

### UCC Filings (commercial)
- TX SOS UCC Search: https://www.sos.state.tx.us/ucc/

## Process

### Step 1 — Identify Property and Owner
Get property address and current owner name (from Title Search Automator output or CAD lookup).

### Step 2 — Run Searches

```bash
# For each source, use browser tool to navigate and search
# Document findings in structured format
```

Order of searches:
1. CAD site → delinquent taxes
2. County Clerk → mechanic's liens by address
3. County Clerk → judgment liens by owner name
4. TX Comptroller → franchise tax liens (if LLC owner)
5. Federal lien index (county clerk filing)

### Step 3 — Output Lien Report

```
LIEN SEARCH REPORT
Property: {{address}}
Owner: {{owner_name}}
Date Run: {{date}}
Searched By: Marcus (RE Reset)

PROPERTY TAX STATUS
County Taxes Current: {{yes/no}}
Delinquent Amount: ${{amount or "None"}}
Tax Year: {{year}}

FEDERAL TAX LIENS
IRS Liens Found: {{yes/no}}
Details: {{lien amount, filing date, or "None found"}}

STATE TAX LIENS
TX Franchise Tax Lien: {{yes/no — if owner is LLC}}
Details: {{or "N/A — individual owner"}}

JUDGMENT LIENS
Judgments Against Owner: {{yes/no}}
Details: {{case #, amount, date, or "None found"}}

MECHANIC'S LIENS
Mechanic's Liens on Property: {{yes/no}}
Details: {{claimant, amount, date, or "None found"}}

HOA LIENS
HOA: {{yes/no — if in HOA}}
HOA Lien Status: {{current/delinquent amount or "No HOA"}}

UCC FILINGS (if commercial)
UCC Liens: {{yes/no}}
Details: {{or "N/A"}}

EXISTING MORTGAGES / DEEDS OF TRUST
Lender: {{name or "None"}}
Approximate Balance: {{if available or "Unknown — pull payoff"}}
Recorded: {{date}}

SUMMARY
Total Known Liens: ${{estimated total}}
Critical Issues: {{list or "None identified"}}
Recommendation: {{Clear to proceed / Negotiate lien payoff / Needs attorney / Do not proceed}}

DISCLAIMER: This is a preliminary lien search from public records only. It does not 
constitute a title commitment. Always obtain title insurance before closing.
```

### Step 4 — Save & Deliver
Save as `.docx` → upload to Drive → return link.

## Notes
- **TX property tax liens are super-priority** — they trump everything, including mortgages
- IRS tax liens follow the *person*, not just the property — must search by owner name
- Mechanic's liens in TX have strict filing deadlines; older ones may be expired
- Lis pendens = active lawsuit affecting the property — major red flag, get attorney review
- Always cross-reference with title company before closing — this is a preliminary screen only
- For subject-to deals: pull mortgage payoff statement separately

## Brand
Professional RE Reset due diligence format. Dark Green header, clean table layout. Flag critical issues in Terracotta (#C65E2C).
