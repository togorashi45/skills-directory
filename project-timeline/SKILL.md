# Skill: Project Timeline Generator (#53)

## Description
Generates a structured, Gantt-style rehab project timeline from a Scope of Work (SOW), crew size, and start date. Sequences trades in the correct order, identifies the critical path, and outputs a week-by-week schedule that contractors and PMs can actually use.

## Inputs
- **SOW** (required): Scope of Work — list of all work items (demo, framing, plumbing, electrical, HVAC, drywall, paint, flooring, trim, cabinets, fixtures, punch list)
- **Start Date** (required): First day of work (format: MM/DD/YYYY)
- **Crew Size** (optional): Number of crews / workers available simultaneously. Default: 1 crew
- **Property Type** (optional): SFR / duplex / multifamily — affects scope complexity defaults
- **Budget** (optional): Total rehab budget — used to flag if timeline scope seems mismatched

## Outputs
- Week-by-week project timeline (Phase → Start Week → Duration → End Week)
- Critical path callout (which delays cascade the whole project)
- Trade sequencing list with dependencies (what must be done before what)
- Total estimated project duration in weeks
- Key milestone list: rough-in inspections, drywall hang, punch list, final walkthrough

## Steps

### Step 1: Parse the SOW
Extract all work items from the SOW. Categorize each into a trade phase:
- Demo & Structural
- Rough-in (plumbing, electrical, HVAC, framing)
- Inspections (rough-in must pass before drywall)
- Drywall (hang, tape, mud, sand)
- Paint (primer + finish coats)
- Flooring
- Cabinets & Counters
- Fixtures & Trim (plumbing fixtures, lighting, hardware, doors)
- Final Inspections
- Punch List & Clean

### Step 2: Estimate Phase Durations
Use these defaults per SFR (1,200–1,800 sqft, 1 crew). Scale up by 20% per 500 sqft above 1,800:

| Phase                     | Duration     |
|---------------------------|--------------|
| Demo & Structural         | 1–3 days     |
| Rough-in (all trades)     | 5–10 days    |
| Rough-in Inspections      | 1–3 days (wait) |
| Drywall                   | 4–7 days     |
| Paint                     | 3–5 days     |
| Flooring                  | 2–4 days     |
| Cabinets & Counters       | 2–3 days     |
| Fixtures & Trim           | 3–5 days     |
| Final Inspections         | 1–2 days     |
| Punch List & Clean        | 2–3 days     |

Adjust based on actual SOW scope (e.g., full gut = longer demo, cosmetic flip = skip rough-in).

### Step 3: Sequence Trades (Critical Path)
Standard sequence (hard dependencies):
1. Demo must complete before structural
2. Structural before rough-in
3. Rough-in before inspections
4. Inspections must pass before drywall
5. Drywall before paint
6. Paint before flooring
7. Flooring before cabinets
8. Cabinets before counters
9. Counters + paint complete before fixtures/trim
10. All trades complete before punch list
11. Punch list before final inspection

### Step 4: Build the Timeline Table
Map each phase to calendar weeks from start date. Flag:
- **Critical path items** (any delay pushes the end date)
- **Float items** (can slip without affecting end date)
- **Permit hold points** (work stops until inspection passes)

### Step 5: Output Format
Present as:
- Summary: Total weeks, projected completion date
- Timeline table: Phase | Start | End | Duration | Dependencies | Critical?
- Critical path narrative (2–3 sentences)
- Key milestones with dates
- Flags/risks (e.g., "HVAC lead time 3 weeks — order now")

## Example Prompt
```
SOW: Full gut rehab — demo all flooring and drywall, replace plumbing and electrical throughout, new HVAC, frame out 2nd bedroom, drywall, paint, LVP flooring throughout, new kitchen cabinets and counters, 2 bath fixtures, trim and hardware throughout.
Start date: 04/14/2026
Crew: 1 GC with subs
Property: SFR 1,400 sqft
```

Expected output: ~12–14 week timeline with rough-in inspection at Week 4, drywall start Week 5, completion Week 13.

## Scripts
- `scripts/trade-sequencer.md` — trade dependency rules reference
- `scripts/duration-defaults.md` — duration lookup table by scope type

## Notes
- This skill generates planning timelines, not binding contracts
- Permit timelines vary wildly by jurisdiction — flag permit-heavy scopes and remind user to check local timelines
- Always ask if there are known supply chain delays (HVAC, windows, cabinets) — these are the most common timeline killers
- For Matt Hoover's flips: he typically runs 1–2 crews, SFR, light-to-medium rehab. Use 1 crew as default.
