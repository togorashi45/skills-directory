# AI Lease Analyzer

Analyze lease agreements for risks, obligations, and negotiation leverage. Upload a lease, get a full breakdown of what's in your favor, what's dangerous, and what to negotiate.

## When to Use

- Reviewing a lease before signing (tenant or landlord side)
- Evaluating an existing lease during due diligence on a rental acquisition
- Comparing multiple lease agreements across a portfolio
- Identifying unfavorable clauses that need renegotiation
- Checking lease compliance during property management

## What It Does

1. **Extracts** all key terms (rent, term, options, escalation, deposits, etc.)
2. **Flags** risky clauses (auto-renewal, personal guarantees, vague maintenance, unilateral changes)
3. **Scores** the lease on a 0-100 favorability scale (tenant vs. landlord perspective)
4. **Identifies** missing clauses that should be there (rent escalation, late fees, sublease, etc.)
5. **Generates** a negotiation priority list ranked by impact
6. **Compares** leases side by side for portfolio decisions

## Inputs

| Input | Required | Description |
|-------|----------|-------------|
| lease_document | Yes | The lease text (paste, file, or Drive link) |
| perspective | Yes | "tenant" or "landlord" (changes risk scoring) |
| property_address | No | Property for context (rent comps, market rates) |
| compare_leases | No | Additional leases for side-by-side comparison |
| focus_area | No | Specific clause to deep-dive (maintenance, escalation, termination, etc.) |
| output_format | No | markdown, table, ghl-note, pdf |

## Key Terms Extracted

### Financial Terms
- Base rent amount and frequency
- Security deposit amount and conditions for return
- Rent escalation schedule (fixed, CPI, market, percentage)
- Late fee structure and grace period
- Utilities responsibility (who pays what)
- CAM charges / NNN pass-throughs
- Percentage rent (retail leases)
- Additional rent (parking, storage, amenities)

### Term and Options
- Lease start and end date
- Lease term length
- Renewal options (number, term, rent reset method)
- Termination rights (early termination, break clauses)
- Expansion options
- Contraction rights
- Right of first refusal on adjacent space

### Use and Occupancy
- Permitted use clause
- Exclusive use provisions
- Operating hours restrictions
- Signage rights
- Parking allocation
- Storage rights
- Sublease / assignment rights
- Change of ownership provisions

### Maintenance and Repairs
- Landlord responsibilities (structural, common areas, HVAC, roof)
- Tenant responsibilities (interior, fixtures, minor repairs)
- Capital improvement obligations
- Restoration obligations at end of term
- Alteration approval process
- Maintenance cost thresholds (who pays above $X)

### Default and Remedies
- Default definitions (monetary, non-monetary)
- Cure periods (how long to fix a default)
- Landlord remedies (termination, re-entry, specific performance)
- Tenant remedies (rent abatement, termination, damages)
- Force majeure provisions
- Indemnification and hold harmless
- Insurance requirements
- Waiver of jury trial / subrogation

## Risk Scoring

### Tenant Perspective (higher = better for tenant)
- **Green (70-100)**: Favorable terms. Strong renewal rights, capped escalations, landlord bears major repair costs, broad permitted use, sublease allowed.
- **Yellow (40-69)**: Mixed. Some risky clauses but manageable. Watch escalation terms, maintenance splits, default cure periods.
- **Red (0-39)**: Dangerous. Auto-renewal without cap, personal guarantee, vague maintenance obligations, short cure periods, no early termination.

### Landlord Perspective (higher = better for landlord)
- **Green (70-100)**: Strong protections. Tenant bears most costs, strict default provisions, no sublease without consent, personal guarantee, annual escalations.
- **Yellow (40-69)**: Balanced. Some tenant-friendly concessions but overall acceptable. Review renewal options and termination rights.
- **Red (0-39)**: Overly tenant-friendly. No escalations, broad sublease rights, long cure periods, tenant improvement allowances with no amortization.

## Risk Flags

### High Risk (Deal-Breaker Worthy)
- Personal guarantee with no cap or sunset
- Auto-renewal with no termination right
- Triple net with no CAM cap
- Tenant responsible for structural repairs
- No rent escalation for 5+ years
- Broad indemnification without mutual hold harmless
- Waiver of all tenant remedies

### Medium Risk (Negotiate)
- CAM charges without audit right
- Short cure periods (3-5 days for monetary default)
- Vague maintenance responsibilities ("as needed" language)
- Renewal rent at "fair market value" without formula
- Sublease allowed only with landlord consent (unreasonably withheld?)
- Late fees below or above market (5-10% is typical)

### Low Risk (Nice to Fix)
- Operating hours restrictions for office/retail
- Signage size limits
- Parking ratio below market
- Storage limitations
- Guest restrictions
- Noise / nuisance clauses

## Missing Clause Detection

Checks for commonly omitted but important clauses:
- Rent escalation schedule
- Late fee structure
- Sublease / assignment rights
- Holdover provisions
- Casualty / condemnation
- Force majeure
- Estoppel certificate obligation
- Subordination / non-disturbance
- Attorneys' fees provision
- Notice provisions
- Governing law
- Amendment process

## Output Format

### Lease Analysis Report
```
LEASE ANALYSIS: 123 Main St, Unit 4
Perspective: Tenant
Overall Score: 58/100 (YELLOW - mixed terms, negotiate key items)

KEY TERMS
- Rent: $2,500/mo | Term: 36 months | Deposit: $5,000
- Escalation: 3% annual fixed | Utilities: Tenant pays all
- Sublease: With landlord consent | Parking: 2 spaces included

RISK FLAGS (3 high, 4 medium, 2 low)
🔴 HIGH: Personal guarantee - no cap, no sunset (Clause 12)
🔴 HIGH: Tenant responsible for HVAC replacement (Clause 8.3)
🔴 HIGH: Auto-renewal for 12 months with 30-day termination (Clause 3.2)
🟡 MED: CAM charges with no audit right (Clause 6.1)
🟡 MED: Cure period only 5 days for monetary default (Clause 11.1)
🟡 MED: Renewal rent at "fair market value" (Clause 2.4)
🟡 MED: No holdover rate specified (missing)
🟢 LOW: Signage limited to 2 sq ft (Clause 9.1)
🟢 LOW: No guest parking provision (missing)

MISSING CLAUSES (4)
- Force majeure
- Casualty / condemnation
- Attorneys' fees
- Estoppel certificate obligation

NEGOTIATION PRIORITIES (ranked by impact)
1. Cap personal guarantee at 6 months rent, sunset after 18 months
2. Add CAM audit right and cap annual increase at 5%
3. Extend monetary cure period to 10 days
4. Define renewal rent formula (lesser of 3% increase or CPI)
5. Add holdover rate at 150% of last month's rent
6. Add force majeure clause
```

## Portfolio Comparison Mode

When comparing multiple leases:
- Side-by-side term comparison table
- Score each lease independently
- Highlight the most favorable lease per term
- Flag outlier terms (much higher rent, much shorter term, etc.)
- Recommend which leases to renegotiate first

## GHL Integration

- Store lease analysis as a note on the property contact
- Tag: lease-analyzed, lease-risk-high, lease-risk-medium, lease-risk-low
- Create follow-up task for flagged negotiations
- Pipeline trigger: auto-analyze when lease document is uploaded to GHL

## Integration Points

- **GHL**: Contact notes, tags, task creation
- **Google Drive**: Link to original lease document
- **ClickUp**: Negotiation tasks from flagged items
- **Supabase**: Lease term data for portfolio analytics
- **Market data**: Compare lease terms against local market rates

## Rules

- Always identify which perspective the analysis is for
- Quote specific clause numbers when flagging risks
- Provide specific negotiation language, not just "negotiate this"
- Distinguish between residential and commercial lease norms
- Note state-specific requirements (some states have statutory caps on deposits, notice periods, etc.)
- Never provide legal advice. State: "This is analysis, not legal advice. Have an attorney review before signing."

## Examples

**Input:** "Analyze this lease for 456 Oak Ave from the tenant perspective." [lease text attached]
**Output:** Full analysis with score 52/100. 2 high-risk flags (personal guarantee, triple net no cap). 3 medium-risk items. 5 negotiation priorities with suggested language. 3 missing clauses identified.

**Input:** "Compare these 4 leases across my portfolio. Which ones should I renegotiate?" [4 lease documents]
**Output:** Comparison table across 15 key terms. Lease C scores lowest (38/100 landlord perspective) due to no escalations and broad sublease rights. Recommend renegotiating Lease C and D first. Specific terms to target for each.