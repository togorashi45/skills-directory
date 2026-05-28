# Skill: POA Expiration Tracker (#117)

## Description
Track Power of Attorney (POA) expiration dates across all subject-to, seller-finance, and creative finance deals where Jake holds signing authority for the seller. Prevents the gap where a POA expires mid-deal, leaving no one authorized to sign on behalf of the seller. Use when managing a sub-to portfolio or any deal structure requiring ongoing seller authorization.

**Triggers on:** POA expiration, power of attorney tracker, sub-to authorization, seller signing authority, POA renewal, POA alert, durable power of attorney

## Inputs
- **Property address:** One or multiple properties
- **Seller name(s):** Full legal names on the POA
- **POA type:** Durable, Limited, Springing, or General
- **Execution date:** When POA was signed
- **Expiration date:** When POA expires (or "durable" = no expiration in most states)
- **Notarized:** Yes/No
- **State filed:** State where POA was executed and recorded
- **Scope:** What the POA authorizes (mortgage payments, refinancing, property management, sale)
- **Storage location:** Where the original document is (e.g., Google Drive folder ID or physical location)

## Outputs
- Portfolio POA status table (all properties with expiration status)
- Alerts: 90-day, 30-day, and 7-day warnings before expiration
- Renewal action plan: steps to get POA renewed with seller
- POA scope gap analysis: what actions are covered vs. not covered
- Renewal checklist and notarization guide

## Steps

### Step 1 — Build POA Registry
Create tracking record for each sub-to or creative finance deal:
```
Property: [address]
Seller: [name]
POA type: [durable/limited/general]
Executed: [date]
Expires: [date or "Durable - no expiration"]
Notarized: [yes/no]
State: [state]
Scope: [list of authorized actions]
Drive: [folder link]
Status: [Active / Expiring Soon / Expired / Not Required]
```

### Step 2 — Calculate Expiration Windows
Run status check prompt:
```
Today is [date]. Review the following POA records and flag:
- RED: Expired or expiring within 30 days
- YELLOW: Expiring within 31-90 days
- GREEN: Active, expires in 90+ days
- DURABLE: No expiration (confirm state still recognizes)

[Paste POA registry data]

For each RED or YELLOW: generate a renewal action plan with deadline and next steps.
```

### Step 3 — Durable POA Notes by State
Key considerations to check per state:
- Most states: Durable POA survives incapacity and has no expiration date
- Some states require re-execution after a set period (e.g., Florida = no automatic expiration, but can be challenged)
- If seller has died: POA terminates immediately — Jake needs probate authorization instead
- If seller is now incapacitated: Durable POA remains valid; Spring POA activates
- Always confirm with title company before relying on POA for sale/refinance

### Step 4 — Renewal Process
When POA is expiring or renewal is needed:
```
POA Renewal Checklist:
[ ] Contact seller to schedule signing appointment
[ ] Prepare updated POA document (use same attorney or template as original)
[ ] Confirm current seller address and contact info
[ ] Schedule notary (mobile notary if seller can't travel)
[ ] Have seller sign in presence of notary
[ ] Get notary stamp and witness signatures per state requirements
[ ] Record with county clerk (if original was recorded)
[ ] Scan and upload to Google Drive property folder
[ ] Update POA registry with new execution and expiration dates
[ ] Confirm with title company that new POA is acceptable
```

### Step 5 — Alert Schedule
Set reminders via cron or calendar:
- 90 days before expiration: "POA Renewal — [address] — 90-day warning"
- 30 days before expiration: "POA Renewal — [address] — URGENT 30-day warning"
- 7 days before expiration: "POA CRITICAL — [address] — expires in 7 days"
- Day of expiration: "POA EXPIRED — [address] — all signing authority lost"

## Example Prompts

**Portfolio status check:**
> "Run a POA expiration check on my sub-to portfolio. Today is [date]. [Paste registry data]. Flag anything expiring in the next 90 days."

**Single property:**
> "The POA on 456 Oak Ave was executed on 2024-01-15 and is a 2-year limited POA. When does it expire? What's the renewal process in Texas?"

**Scope check:**
> "My POA on 789 Elm St authorizes mortgage payments and property management. Does it authorize me to refinance? What language would I need to add?"

**Seller is unresponsive:**
> "The POA on 321 Pine Rd expires in 45 days. Seller has not responded to calls or texts. What are my options? What happens if it expires before renewal?"

## Scripts

### poa-registry-template.md
```
# POA Registry — [Date]
| Property | Seller | Type | Executed | Expires | Status | Drive |
|----------|--------|------|----------|---------|--------|-------|
| 123 Main | J. Smith | Durable | 2023-06-01 | None | Green | [link] |
| 456 Oak  | M. Jones | Limited | 2024-01-15 | 2026-01-15 | Yellow | [link] |
```

### alert-cron-setup.md
To create cron reminders in OpenClaw:
```
For each expiring POA, create a cron job:
- 90-day alert: systemEvent payload
- 30-day alert: systemEvent payload (HIGH priority)
- 7-day alert: systemEvent payload (CRITICAL)

Text: "POA EXPIRING: [address] — [seller name] — expires [date]. Renewal checklist: [link]"
```

## Notes
- Never rely on an expired POA. Title companies will reject it. Lenders will reject it.
- Keep originals in a fireproof safe or bank safe deposit box. Digital copies in Google Drive.
- If seller is difficult to reach: build renewal into the original deal — include a provision that seller must cooperate with POA renewal as part of purchase agreement
- For deals with multiple sellers (married couple): need POA from both
- Mobile notary cost: $75-$150. Worth scheduling proactively vs. scrambling at deadline.
- In some states, recording the POA with the county creates a public record — title companies prefer this

## Related Skills
- `escrow-change-alert` — escrow monitoring for sub-to properties
- `seller-portal` — seller-facing communication portal
- `tc-creative-finance` — transaction coordinator for creative finance deals
- `sub-to-deal-analyzer` — deal analysis for subject-to acquisitions
