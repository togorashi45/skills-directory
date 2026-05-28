# Skill: Permit Tracker (#54)

## Description
Identifies required permits by work type and jurisdiction, generates a permit checklist, tracks inspection milestones, and flags what work is permit-required vs. contractor-optional. Prevents costly stop-work orders and failed final inspections.

## Inputs
- **Scope of Work** (required): List of all planned work items
- **Property Address or Jurisdiction** (required): City/county determines permit requirements
- **Property Type** (required): SFR / duplex / multifamily / commercial
- **Work Type** (required): Cosmetic / light rehab / heavy rehab / full gut / new construction / addition

## Outputs
- Permit checklist: which permits are required for this scope
- Trade-by-trade permit requirements (plumbing, electrical, HVAC, structural, demo)
- Inspection milestone list with sequencing (what gets inspected, in what order)
- Permit cost estimates (ballpark ranges by permit type)
- Risk flags (unpermitted work items, potential stop-work triggers)
- Jurisdiction research checklist (what to verify with the local building department)

## Steps

### Step 1: Classify Work Scope
Categorize the SOW into permit-triggering categories:

| Work Type                        | Typically Permit Required? |
|----------------------------------|---------------------------|
| Demo (structural walls)          | Yes — demo permit         |
| Demo (cosmetic only)             | Usually no                |
| Electrical panel replacement     | Yes — electrical permit   |
| New circuits / rewire            | Yes — electrical permit   |
| Outlet/switch replacement        | Usually no                |
| Plumbing — reroute / new lines   | Yes — plumbing permit     |
| Water heater replacement         | Yes (most jurisdictions)  |
| Fixture replacement (like-for-like) | Usually no             |
| HVAC replacement (full system)   | Yes — mechanical permit   |
| HVAC duct work only              | Often yes                 |
| Framing / structural changes     | Yes — building permit     |
| Roof replacement                 | Yes (most jurisdictions)  |
| Windows (replacement, same size) | Usually no                |
| Windows (resize opening)         | Yes — building permit     |
| Additions / ADU / conversions    | Yes — building + zoning   |
| Cosmetic (paint, flooring, cabinets) | No                    |

### Step 2: Build Permit List
For each permit-triggering item:
- Permit type
- Issuing authority (building dept, fire marshal, etc.)
- Application method (online / in-person)
- Typical turnaround time
- Rough cost range (varies by jurisdiction — flag for local verification)
- Required documentation (plans, licensed contractor required, etc.)

### Step 3: Map Inspection Milestones
Standard inspection sequence for full rehab:

1. **Demo inspection** (if demo permit pulled) — before framing
2. **Framing rough-in** — after framing, before insulation
3. **Plumbing rough-in** — before drywall
4. **Electrical rough-in** — before drywall
5. **HVAC rough-in** — before drywall
6. **Insulation inspection** (in some jurisdictions)
7. **Drywall** can begin only after all rough-ins approved
8. **Final plumbing** — after fixtures installed
9. **Final electrical** — after all devices installed
10. **Final HVAC / mechanical**
11. **Final building inspection** — full walkthrough, issues CO if needed

### Step 4: Flag Risks
- **Unpermitted work**: any SOW item that should be permitted but wasn't mentioned — flag it
- **Licensed contractor requirements**: some jurisdictions require licensed electricians/plumbers only
- **HOA restrictions**: flag if property might be in HOA (different approval layer)
- **Zoning flags**: additions, ADUs, garage conversions often need zoning review before building permit
- **Historic district**: any special requirements

### Step 5: Output Format
Present as:
- Permit summary table: Permit Type | Required | Issuing Authority | Est. Cost | Est. Timeline
- Inspection milestone list with sequencing
- Risk flags section
- Local jurisdiction research checklist (what to verify in person / online)
- Sample permit application questions to prepare

## Example Prompt
```
SOW: Full gut rehab. Demo all walls in kitchen, replace electrical panel and rewire throughout, new plumbing throughout, replace HVAC system, add bedroom in basement.
Address: 4521 Maple St, Dallas TX 75201
Property type: SFR
```

Expected output: Building permit, electrical permit, plumbing permit, mechanical permit, demo permit — all required. Basement bedroom may require egress window permit. Inspection sequence mapped out.

## Scripts
- `scripts/permit-checklist.md` — work type → permit required reference table
- `scripts/inspection-milestones.md` — standard inspection sequence by work type

## Notes
- Permit requirements vary by jurisdiction. This skill generates a strong starting checklist but always verify with the local building department.
- Texas cities (Dallas, Fort Worth, Tarrant County) have specific lookup portals — include links when jurisdiction is known.
- Dallas Building Inspection: https://www.dallascityhall.com/departments/sustainabledevelopment/buildinginspection
- Fort Worth Development: https://www.fortworthtexas.gov/departments/development-services
- Tarrant County: most cities have independent building departments — verify by city
- Never recommend skipping permits on structural or MEP work. The liability risk outweighs the cost savings.
