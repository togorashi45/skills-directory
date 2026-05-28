# Document Organizer

Organize, categorize, and track all property-related documents across your portfolio. Never lose a contract, inspection report, or title doc again.

## When to Use

- You have documents scattered across email, Drive, desktop, and paper
- You need to find a specific document for a property fast
- You're preparing for closing and need to verify all docs are present
- You want a single source of truth for every property's document history
- An auditor, lender, or partner asks for documentation

## What It Does

1. **Categorizes** every document by type, property, and deal stage
2. **Tracks** document status (draft, signed, filed, expired)
3. **Alerts** on expiring docs (insurance, leases, permits, warranties)
4. **Audits** deal files for completeness before closing
5. **Searches** across all properties for specific doc types
6. **Generates** document checklists per deal stage

## Document Categories

### Pre-Deal
- Purchase agreement
- Assignment contract
- LOI
- Proof of funds
- Seller disclosure
- Title search / title commitment
- Earnest money receipt

### Due Diligence
- Inspection report (general, roof, HVAC, foundation, pest)
- Appraisal
- Survey
- Environmental assessment
- Zoning verification
- Lease audits (for rental properties)
- Rent roll

### Financing
- Loan application
- Loan estimate / LE
- Closing disclosure / CD
- Lender correspondence
- Insurance binder
- Appraisal (lender copy)

### Closing
- Settlement statement (HUD-1 / Closing Disclosure)
- Deed
- Bill of sale (for personal property)
- Affidavit of title
- Transfer tax declarations
- Recording confirmations

### Post-Close / Operations
- Insurance policies
- Lease agreements
- Maintenance records
- Permit documents
- Warranty docs
- Tax records
- HOA docs

## Inputs

| Input | Required | Description |
|-------|----------|-------------|
| property_address | Yes | Property to organize docs for |
| document_type | No | Filter by category (purchase, inspection, closing, etc.) |
| deal_stage | No | Current stage (pre-deal, dd, financing, closing, operations) |
| action | No | organize, audit, search, checklist, expire-check |
| source | No | Where docs currently live (email, drive, desktop, paper, ghl) |
| output_format | No | markdown, table, csv, ghl-note |

## Workflow

### Organize (default action)
1. Ask for property address
2. Ask where docs currently exist (email attachments, Drive folders, GHL, desktop, paper)
3. List all found documents with current location
4. Propose folder structure:
   ```
   {Property Address}/
   ├── 01_Pre-Deal/
   ├── 02_Due-Diligence/
   ├── 03_Financing/
   ├── 04_Closing/
   └── 05_Operations/
   ```
5. Create tracking table with columns: Doc Name, Category, Status, Date, Location, Expiration, Notes
6. Output organized inventory

### Audit
1. Ask for property address and deal stage
2. Pull the standard checklist for that stage
3. Compare against docs on file
4. Flag: MISSING (not found), DRAFT (not signed), EXPIRING (within 30 days), EXPIRED, COMPLETE
5. Output gap report with action items

### Search
1. Ask for search criteria (doc type, date range, keyword, property)
2. Search across all tracked documents
3. Return matches with location and status

### Checklist
1. Ask for deal type (wholesale, flip, rental, sub-to, creative finance)
2. Generate complete document checklist for that deal type
3. Include required vs. optional markers
4. Include typical timeline (when each doc is needed)

### Expire Check
1. Scan all tracked documents for expiration dates
2. Flag anything expiring in next 30/60/90 days
3. Output priority list: insurance renewals, lease expirations, permit expirations, warranty expirations

## Deal-Specific Checklists

### Wholesale
- Purchase agreement (signed)
- Assignment contract (signed)
- Proof of funds
- Seller disclosure
- Title commitment
- Earnest money receipt
- Assignment fee agreement
- Closing instructions

### Fix & Flip
- Purchase agreement
- Inspection reports (all)
- Rehab scope of work
- Contractor agreements
- Permit docs
- Loan docs (hard money or conventional)
- Insurance binder (vacant + rehab)
- Closing disclosure
- Deed
- Warranty docs (post-rehab)

### Rental / MTR
- Purchase agreement
- Inspection reports
- Lease agreement(s)
- Insurance (landlord policy)
- Rent roll
- HOA docs (if applicable)
- Move-in inspection
- Tenant screening records
- Security deposit receipt

### Subject To
- Purchase agreement (sub-to addendum)
- Warranty deed
- Existing mortgage statement
- Insurance (landlord + original lender compliant)
- Closing disclosure
- Authorization to release info
- Power of attorney (if used)
- Trust docs (if using land trust)

### Creative Finance
- Purchase agreement (with creative terms)
- Promissory note (seller financing)
- Deed of trust / mortgage
- Wrap mortgage docs (if applicable)
- Insurance binder
- Closing disclosure
- Payment schedule
- Late fee / default provisions doc

## Output Format

### Document Inventory Table
```
Property: 123 Main St, Dallas TX 75201
Deal Type: Wholesale
Stage: Pre-Closing

| # | Document | Category | Status | Date | Location | Expires |
|---|----------|----------|--------|------|----------|---------|
| 1 | Purchase Agreement | Pre-Deal | Signed | 2026-03-15 | Drive/01_Pre-Deal | - |
| 2 | Inspection Report | DD | Missing | - | - | - |
| 3 | Title Commitment | DD | Draft | 2026-03-20 | Email | - |
| 4 | Insurance Binder | Financing | Expiring | 2026-04-01 | GHL | 2026-04-30 |

GAPS: 2 documents missing, 1 expiring, 1 unsigned
ACTION: Schedule inspection, renew insurance, get title signed
```

## GHL Integration

When GHL credentials are available:
- Store document records as custom fields on the opportunity/contact
- Tag contacts with doc-status tags (docs-complete, docs-missing, docs-expiring)
- Pipeline stage triggers: auto-audit when deal moves to new stage
- Notification: alert when docs are expiring or missing for active deals

## Integration Points

- **GHL**: Document status on contacts/opportunities
- **Google Drive**: Organized folder structure with consistent naming
- **ClickUp**: Doc-related tasks (sign this, file that, renew this)
- **Supabase**: Document tracking table for portfolio-level queries
- **Calendar**: Expiration reminders and deadline alerts

## Rules

- Every document gets a standard filename: `{Property}_{DocType}_{Date}.{ext}`
  - Example: `123MainSt_PurchaseAgreement_20260315.pdf`
- Status values: Missing, Draft, Signed, Filed, Expiring, Expired, Complete
- Archive old versions, never delete
- Paper docs: note as "physical" location, recommend scanning
- If a doc might not apply to this deal type, mark as N/A (not missing)

## Examples

**Input:** "Organize docs for 456 Oak Ave, Fort Worth. I have stuff in email and Drive."
**Output:** Found 8 documents across email and Drive. Organized into 5 categories. 2 gaps identified (inspection report missing, insurance expiring). Folder structure created in Drive. Tracking table generated.

**Input:** "Audit the deal file for 789 Elm St before closing."
**Output:** Deal file audit for 789 Elm St. 10 of 12 required documents found. Missing: (1) Seller disclosure, (2) Transfer tax declaration. Expiring: Insurance binder expires 2026-04-15. Action items created.

**Input:** "What docs do I need for a subject-to deal?"
**Output:** 8 required documents for subject-to with timeline and descriptions. Plus 4 optional docs that protect you.