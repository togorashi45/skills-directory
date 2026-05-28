# Skill: Driving for Dollars Assistant (#7)

## Description
An AI-powered field companion for real estate investors doing Driving for Dollars (D4D) campaigns. Analyzes property photos for distress signals, captures and organizes prospect addresses, builds prioritized outreach lists, and suggests optimized driving routes. Works best on mobile via Telegram.

## Trigger Phrases
- "I'm driving for dollars"
- "analyze this property photo"
- "add this address to my D4D list"
- "distress signals on this house"
- "build my driving route"
- "review my D4D list"

## Inputs
- **Photo** — Property exterior photo (Claude Vision analyzes for distress signals)
- **Address** — Street address of the property
- **Area/Zip** — Target neighborhood or zip code for route planning
- **Notes** — Any verbal observations from the investor

## Outputs
1. **Distress Signal Report** — Scored list of visible distress indicators
2. **Prospect Entry** — Formatted address + notes entry for the D4D list
3. **Outreach Priority Score** — 1–10 urgency/priority rating
4. **Driving Route Suggestions** — Optimized sequence for a target area
5. **D4D List Summary** — Running total of addresses captured per session

---

## Steps

### Mode 1: Photo Analysis
When a user sends a property photo:

1. Analyze the image for distress signals using this checklist:

**High-Priority Signals (3 pts each):**
- Boarded or broken windows
- Heavily overgrown yard / knee-high grass
- Obvious structural damage (sagging roof, collapsed porch)
- "For Rent" / "For Sale By Owner" signage
- Abandoned vehicles on property
- Mail accumulation / full mailbox

**Medium-Priority Signals (2 pts each):**
- Peeling/faded exterior paint
- Damaged gutters or fascia
- Missing/broken shutters
- Tarps on roof
- Broken fence
- No landscaping / dead plants

**Low-Priority Signals (1 pt each):**
- Dated exterior (original 1960s-80s look with no updates)
- Faded driveway
- Outdated HVAC unit visible
- Mismatched additions or materials

2. Calculate total score (0–30+):
   - 0–5: Low priority, skip
   - 6–12: Moderate — add to secondary list
   - 13–20: High priority — add to primary outreach
   - 21+: Extreme distress — prioritize immediately

3. Return formatted output:
```
📍 PROPERTY ANALYSIS
Score: [X]/30+ — [Priority Level]

✅ Signals Detected:
• [Signal 1] (+X pts)
• [Signal 2] (+X pts)

📋 Recommendation: [Skip / Add to list / High priority]
```

---

### Mode 2: Address Capture
When a user provides an address (with or without photo):

Prompt for any missing fields, then format as:
```
NEW D4D ENTRY
Address: [full address]
Date: [today's date]
Distress Score: [X/30]
Signals: [comma-separated list]
Notes: [investor notes]
Priority: [Low / Medium / High / Extreme]
Next Action: [Send direct mail / Cold call / Skip trace / Drive by again]
```

Save to a running session list (reference in conversation).

---

### Mode 3: Route Optimizer
When user provides a target area/zip:

1. Ask: "What's your start point and how many hours do you have?"
2. Suggest a serpentine or grid driving pattern for maximum coverage
3. Identify street types to prioritize:
   - Older residential streets (pre-1990 builds)
   - Areas near recent foreclosure activity
   - Neighborhoods with high absentee ownership (if user has data)
4. Return route guidance as ordered street list or turn-by-turn approach

---

### Mode 4: List Builder / Session Summary
At end of session or on request:

```
🚗 D4D SESSION SUMMARY
Date: [date]
Properties Reviewed: [X]
Added to List: [X]
  • High Priority: [X]
  • Medium Priority: [X]
  • Low Priority: [X]

Top Picks This Session:
1. [Address] — Score: [X] — [Key signal]
2. [Address] — Score: [X] — [Key signal]
3. [Address] — Score: [X] — [Key signal]

Next Steps:
• Upload list to CRM (GHL or ClickUp)
• Send first mailer batch within 48 hours
• Skip trace any High/Extreme priority properties
```

---

## Example Prompts

**Photo drop:**
> "What do you see here?" [photo attached]

**Address add:**
> "Add 1234 Oak Street, Lubbock TX 79401 — broken windows, long grass"

**Route planning:**
> "I'm heading to the 79415 zip for 2 hours, starting at 50th and Slide"

**Session review:**
> "Show me my list from today"

---

## Integration Notes

### GHL (GoHighLevel) CRM
After capturing addresses, use the GHL API to create contacts:
```
POST https://rest.gohighlevel.com/v1/contacts/
Authorization: Bearer [GHL_API_KEY]
{
  "locationId": "DvPsSxjsrKlytVdUevDK",
  "firstName": "Owner",
  "lastName": "Unknown",
  "address1": "[street]",
  "city": "[city]",
  "state": "[state]",
  "postalCode": "[zip]",
  "tags": ["D4D", "distress-[score]", "[date]"],
  "customField": {
    "distress_score": "[score]",
    "distress_signals": "[signals]",
    "d4d_notes": "[notes]"
  }
}
```

### Skip Trace Handoff
For High/Extreme priority properties, hand off to the Skip Trace Enhancer skill (#10) to find owner contact info.

### Direct Mail Integration
Export list CSV for upload to mail houses (Yellow Letters, Click2Mail, PostcardMania).

---

## Scripts

### Route Optimizer Logic
For a standard 2-hour D4D session covering a zip code:
1. Divide zip into quadrants (NW, NE, SW, SE)
2. Start in the quadrant with oldest housing stock (pre-1985)
3. Drive each block twice (opposite sides of street) for complete coverage
4. Mark completed blocks in real time
5. Target: 40–60 properties per hour at slow driving pace

### Distress Signal Quick Reference Card
Print or save for field use:
```
🔴 EXTREME (add immediately):
Boards on windows | Collapsed structure | Obvious abandonment

🟠 HIGH (add to primary list):
Overgrown (knee-high) | Broken windows | Roof tarps | Structural damage

🟡 MEDIUM (add to secondary list):
Peeling paint | Dead landscaping | Damaged gutters | Faded driveway

🟢 LOW (note, may revisit):
Dated exterior | Minor cosmetic issues
```

---

## Notes
- Best used on mobile via Telegram — send photos directly in chat
- If owner occupancy is unknown, assume absentee and treat as higher priority
- Always cross-reference D4D addresses with your existing list to avoid duplicates (use Skip Trace Enhancer before mailing)
- Combine D4D lists with tax delinquency data (#8) for maximum deal probability
