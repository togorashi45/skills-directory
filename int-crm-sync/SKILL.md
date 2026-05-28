# Skill: CRM Sync Manager (#47)

## Description
Sync and manage leads across multiple CRM platforms used by real estate investors — ClickUp, Podio, REI BlackBook, GHL (GoHighLevel), Airtable, or custom CRM. Use when leads are scattered across tools, data is duplicating, or you need a unified view of your pipeline.

**Triggers on:** CRM sync, lead sync, duplicate leads, update CRM, move leads, pipeline management, CRM cleanup, import contacts

## Inputs
- **Source CRM(s):** Where leads currently live (spreadsheet, GHL, ClickUp, Podio, etc.)
- **Destination CRM:** Where they need to go
- **Lead fields to sync:** Name, phone, email, address, status, source, notes, last contact
- **Sync direction:** One-way push, two-way, or one-time migration
- **Conflict rule:** Which system "wins" on duplicates

## Outputs
- Sync plan (step-by-step)
- Field mapping table
- Deduplication rules
- Import-ready CSV template
- Automation recommendations (Zapier/Make)
- Status report after sync

## Steps

### Step 1 — Audit Current State
Before syncing anything:
- What CRMs are in use and who uses each?
- Where does a lead first enter the system?
- Where does follow-up happen?
- What fields are critical vs. nice-to-have?

### Step 2 — Field Mapping
Map fields across systems:

| Standard Field | ClickUp | GHL | Podio | Airtable |
|----------------|---------|-----|-------|----------|
| First Name | Name (split) | First Name | first_name | First Name |
| Phone | Phone | Phone | phone | Phone |
| Email | Email | Email | email | Email |
| Property Address | Task name or custom | Contact.Address | address | Address |
| Lead Status | Status | Pipeline Stage | status | Status |
| Lead Source | Tag | Source | source | Source |
| Last Contact | Date field | Last Activity | last_activity | Last Contacted |
| Notes | Description | Notes | notes | Notes |

### Step 3 — Deduplication Strategy
Match leads on:
1. **Phone number** (most reliable for RE leads)
2. **Email** (secondary)
3. **Property address** (for property-based CRMs)

Conflict resolution:
- If both have records → keep the one with more notes/activity
- If phone matches but name differs → flag for human review
- If duplicate in same CRM → merge, keep oldest record ID

### Step 4 — Sync Methods

**Manual CSV Export/Import (one-time migration):**
1. Export from source as CSV
2. Map headers to destination format
3. Deduplicate (use Excel VLOOKUP or Google Sheets UNIQUE)
4. Import to destination
5. Tag all imported leads with "migrated-[date]"

**Zapier Automation (ongoing sync):**
- ClickUp → GHL: Use ClickUp "New Task" trigger → GHL "Create/Update Contact"
- GHL → ClickUp: GHL "Contact Status Change" → ClickUp "Update Task"
- Cost: ~$20-50/mo Zapier plan

**Make (Integromat) — more powerful:**
- Better for complex field mapping and multi-step flows
- Can handle conditional logic (only sync if status = "Hot Lead")
- Recommended for 2-way syncs

**Direct API (for developers):**
- ClickUp API: `https://api.clickup.com/api/v2`
- GHL API: `https://rest.gohighlevel.com/v1`
- Both support webhook events for real-time sync

### Step 5 — GHL-Specific Setup (Jake's Primary CRM)
Jake's GHL Location ID: `DvPsSxjsrKlytVdUevDK`

To sync a lead from ClickUp to GHL:
```bash
# Create/update contact in GHL
curl -X POST "https://rest.gohighlevel.com/v1/contacts/" \
  -H "Authorization: Bearer [GHL_API_KEY]" \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "John",
    "lastName": "Smith",
    "phone": "+15551234567",
    "email": "john@example.com",
    "address1": "123 Main St",
    "city": "Lubbock",
    "state": "TX",
    "postalCode": "79401",
    "tags": ["motivated-seller", "from-clickup"],
    "customField": {"source": "ClickUp Import"}
  }'
```

### Step 6 — ClickUp-Specific Setup
Jake's ClickUp Token: see TOOLS.md
Primary workspace: RSPUR (team_id: 8461113)

To push a lead to ClickUp list:
```bash
curl -X POST "https://api.clickup.com/api/v2/list/{LIST_ID}/task" \
  -H "Authorization: [YOUR_CLICKUP_API_TOKEN]" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Lead: John Smith - 123 Main St",
    "description": "Phone: 555-1234\nSource: Direct Mail",
    "status": "to do",
    "tags": ["motivated-seller"]
  }'
```

### Step 7 — Post-Sync Verification
After any sync:
- [ ] Spot-check 10 records manually
- [ ] Verify phone numbers formatted consistently (+1XXXXXXXXXX)
- [ ] Confirm status values mapped correctly
- [ ] Check that duplicates are resolved
- [ ] Test automation triggers if using Zapier/Make

## Example Prompts

**Migrate 200 leads from spreadsheet to GHL:**
> "I have 200 leads in a Google Sheet with columns: Name, Phone, Address, Status, Notes. Write me a step-by-step process to import them into GoHighLevel and tag them as 'Q1-Import'."

**Set up Zapier sync between ClickUp and GHL:**
> "Build a Zapier workflow that creates a GHL contact whenever I add a new task to my ClickUp 'Leads' list with status 'New Lead'."

**Deduplicate my GHL contacts:**
> "I have duplicate contacts in GHL — same person entered twice. What's the fastest way to find and merge duplicates?"

## Scripts

### csv-import-template.csv
Headers required for most RE CRMs:
```
first_name,last_name,phone,email,address,city,state,zip,status,source,notes,date_added
```

### field-mapping-worksheet.md
Use this before any migration:
```
SOURCE FIELD → DESTINATION FIELD → TRANSFORMATION NEEDED
(e.g., "Full Name" → "first_name + last_name" → split on space)
```

## Notes
- Always backup both CRMs before any sync or migration
- Tag imported leads with source + date so you can audit later
- Two-way syncs can create infinite loops — add a "synced" flag to prevent re-triggering
- GHL is Jake's primary sales CRM; ClickUp is for task/project management — they serve different purposes
