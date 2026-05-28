---
name: contractor-finder-scorer
description: Find, evaluate, and score contractors for real estate rehab projects. Use when someone needs help finding contractors, comparing bids, checking contractor quality, scoring subcontractors (GC, electricians, plumbers, HVAC, roofers, etc.), or managing contractor vetting workflows. Triggers on: find a contractor, contractor comparison, score contractors, contractor bids, which contractor should I use, how to vet a contractor, contractor review, subcontractor.
---

# Contractor Finder & Scorer

Evaluate and score contractors for real estate rehab work.

## What This Skill Does

1. **Score existing bids** — Compare multiple contractor bids on apples-to-apples basis
2. **Create a vetting checklist** — For evaluating a new contractor before hiring
3. **Build a contractor database entry** — Structured record for tracking preferred vendors
4. **Red flag detection** — Flag warning signs in bids or contractor behavior

## Contractor Scoring Rubric (100 points)

Score each contractor across these dimensions:

| Dimension | Points | What to Check |
|-----------|--------|---------------|
| **License & Insurance** | 20 | Valid state license, general liability ≥$1M, workers comp |
| **References** | 20 | 3+ verifiable references, similar project types, recent work |
| **Bid Completeness** | 15 | Scope clarity, material specs, payment schedule, timeline |
| **Price Reasonableness** | 15 | Compare to market; too low = red flag, too high without justification = red flag |
| **Communication** | 10 | Response time, professionalism, clarity of answers |
| **Experience in Scope** | 10 | Specific to this work type (roofing, electrical, etc.) |
| **Timeline Realism** | 10 | Deadline feasible? Buffer built in? |

**Scoring:** 85–100 = Hire, 70–84 = Acceptable with monitoring, <70 = Pass

## Bid Comparison Template

When comparing multiple bids, produce a table:

```
BID COMPARISON — [Project Address] — [Scope: Kitchen Remodel]

Contractor      License  Ins  Refs  Price     Timeline  Score  Rec
──────────────────────────────────────────────────────────────────
ABC Renovations ✅       ✅   3     $18,500   4 wks     88     ✅ HIRE
Bob's Builders  ✅       ✅   1     $14,200   3 wks     71     ⚠️ RISK
Cheap Fix LLC   ❌       ❌   0     $9,800    2 wks     32     ❌ PASS

Recommendation: ABC Renovations. Higher price justified by experience and references.
Bob's Builders: underbid likely means scope gaps or cut corners.
```

## Red Flags — Reject or Proceed with Caution

**Hard stops (reject):**
- No license in required trade
- No general liability insurance
- Requests >50% upfront
- No written contract / "handshake deal"
- Can start immediately when others are 2-4 weeks out

**Yellow flags (proceed with caution):**
- References in different scope type
- Vague material specs ("standard materials")
- No itemized bid — just a single lump sum
- New business (< 2 years)
- No physical address / unlicensed business name

## Vetting Checklist (New Contractor)

Send or ask these before hiring:

- [ ] State contractor license number (verify online at state licensing board)
- [ ] Certificate of insurance — GL ≥$1M, Workers Comp current
- [ ] 3 references from similar projects in last 12 months
- [ ] Itemized bid with material specs
- [ ] Payment schedule tied to milestones (not time)
- [ ] Start date and completion date in writing
- [ ] Lien waiver process — partial waivers at each draw, final at completion

## Payment Schedule Best Practice

Never pay more than:
- **10% mobilization** upfront (or $1,000 max in most states)
- **Draw schedule** tied to inspected milestones
- **10% retainage** held until punch list complete and final lien waiver signed

## Contractor Database Entry Format

When logging a contractor to TOOLS.md or a vendor list:

```
## [Contractor Name]
- Trade: General / Roofing / Electrical / Plumbing / HVAC / Painting / Flooring
- License #: [XX-XXXXXX]
- Phone: [XXX-XXX-XXXX]
- Email: [email]
- Score: [XX/100]
- Last Used: [Project Address, Date]
- Notes: [Quality, speed, communication rating]
- Status: Preferred / Acceptable / Do Not Use
```
