# Seller Disclosure Reviewer (#36)

## Description
Analyze seller disclosure documents and flag material defects, red flags, and negotiation leverage. Paste in or upload disclosure text and get a structured risk analysis with recommended follow-up questions and negotiation positions.

## Use When
- Reviewing a seller disclosure statement before or during due diligence
- Trying to identify hidden issues before making an offer
- Looking for price reduction leverage after inspection
- Training a new acquisitions team member on reading disclosures

## Inputs
- Full text of the seller disclosure / property condition report (paste or upload)
- Property type (SFR, duplex, commercial, land)
- State (disclosure requirements vary by state)
- Your role (buyer, agent, wholesaler)
- Current offer price (optional — for negotiation leverage context)

## Outputs
- **Red Flags** — items requiring immediate attention or investigation
- **Material Defects** — disclosed issues that affect value or habitability
- **Clean Items** — sections that appear clear
- **Follow-Up Questions** — what to ask the seller or inspect further
- **Negotiation Leverage** — how to use disclosed issues for price reduction
- **Risk Score** — Low / Medium / High / Deal-Breaker

## Steps
1. Receive disclosure document text
2. Parse section by section
3. Flag any "Yes" answers or disclosed issues
4. Classify each issue by severity
5. Estimate repair/remediation cost range where possible
6. Generate follow-up questions for each flagged item
7. Produce negotiation leverage summary
8. Output overall risk score

## Issue Classification System

### Deal-Breaker Level
- Active environmental contamination (mold, asbestos, underground tanks)
- Foundation issues not yet remediated
- Unpermitted additions that can't be permitted retroactively
- Active litigation or title disputes
- Flood zone issues without adequate disclosure

### High Risk
- Roof age over 15 years / known leaks
- HVAC system over 15 years / not functioning
- Plumbing — polybutylene, galvanized, or known leaks
- Electrical — knob-and-tube, no GFCI, non-compliant panel
- Water intrusion history (even if "repaired")
- Pest/termite history
- HOA violations or pending assessments

### Medium Risk
- Appliances at end of life
- Deferred maintenance (cosmetic)
- Previous insurance claims
- Sewer line age or backup history
- Neighbor disputes

### Low Risk
- Cosmetic items (paint, flooring, fixtures)
- Minor repairs clearly documented and fixed
- Age-appropriate wear on systems

## Example Prompts

**Standard review:**
> "Review this seller disclosure and flag all issues: [paste disclosure text]. Property is a 1987 SFR in Lubbock, TX. We're under contract at $175,000."

**Fast flag:**
> "Quick pass on this disclosure — just give me the red flags and any deal-breakers. I'm doing a walkthrough tomorrow."

**Negotiation mode:**
> "Based on this disclosure, what price reductions can I justify? Current offer is $210,000. Looking for legitimate repair credits I can request."

## Follow-Up Question Templates

For each flagged item, ask:
- "When was this issue first noticed?"
- "Was a licensed contractor used for the repair? Can you provide documentation?"
- "Has this issue recurred after repair?"
- "Are there any permits on file for this work?"
- "Has your insurance company been notified or filed a claim?"

## Common Disclosure Sections to Watch

| Section | What to Look For |
|---------|-----------------|
| Roof | Age, known leaks, repairs |
| Foundation | Cracks, settling, water intrusion |
| HVAC | Age, last service, known issues |
| Plumbing | Type, leaks, sewer backup |
| Electrical | Panel age, upgrades, code compliance |
| Water | Source, quality, drainage issues |
| Environmental | Mold, asbestos, lead paint, radon, UST |
| HOA | Fees, violations, pending litigation |
| Flood | Zone designation, history of flooding |
| Permits | Unpermitted work |

## Negotiation Leverage Calculator

After flagging issues, estimate:
- **Repair cost range** for each item
- **Total potential deduction** from offer price
- **Reasonable ask** (typically 50-75% of estimated repair costs as price reduction)
- **Concession alternatives** (closing cost credits, repair escrow, price reduction)

## Notes
- Disclosures are the seller's knowledge — absence of disclosure ≠ absence of issue
- Always get an independent inspection regardless of disclosure
- In "AS-IS" deals, disclosure review is even more critical
- Some states (TX, CA, NY) have specific required disclosure forms — reference accordingly
