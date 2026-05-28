# Driving for Dollars Route Optimizer — Skill #7

**Skill ID:** d4d-route-optimizer  
**Version:** 1.0  
**Category:** Lead Gen  
**RE Reset Skill #7**

## Description

Plan efficient D4D (Driving for Dollars) routes, log distressed properties on the fly, and auto-queue skip tracing for flagged addresses. Maximizes coverage, minimizes fuel, and turns neighborhood scouting into a structured lead pipeline.

**Use when:** You want to plan a D4D run, log properties spotted while driving, or review/export your D4D lead list.  
**Triggers on:** "driving for dollars", "D4D route", "plan my route", "I'm going driving today", "log a property", "add to D4D list", "drove around and found", "D4D leads"

---

## Inputs

| Input | Format | Required |
|-------|--------|----------|
| Target area | City/zip/neighborhood or bounding address | Yes |
| Route start address | Your starting point | Optional (defaults to home base) |
| Route duration | Time available in hours (e.g., 2h) | Optional (defaults to 1h) |
| Property flag | Address + distress indicators | Yes (for logging mode) |
| Export format | CSV / Notion / ClickUp | Optional (defaults to CSV) |

---

## What This Skill Does

### Mode 1: Route Planning
1. Accepts target area + time budget
2. Generates an optimized driving route through high-equity/distressed neighborhoods
3. Prioritizes streets with older housing stock (pre-1990), dense ownership
4. Returns turn-by-turn waypoints OR a Google Maps / Waze link

### Mode 2: Live Property Logging
1. Accepts quick property descriptions via voice or text
2. Extracts: address, distress signals observed (boarded windows, overgrown, code violations visible, etc.)
3. Assigns a distress score (1–5)
4. Queues for skip trace enrichment

### Mode 3: Lead Review & Export
1. Summarizes all D4D leads logged in the current or past session
2. Exports to CSV or pushes to Notion/ClickUp lead database
3. Flags top leads for immediate skip trace

---

## Distress Signals Scoring

| Signal | Points |
|--------|--------|
| Boarded windows/doors | 3 |
| Overgrown lawn / neglect | 2 |
| Peeling paint / structural damage | 2 |
| For-Rent sign + obvious disrepair | 2 |
| Overflowing mail / newspapers | 2 |
| Blue tarp on roof | 3 |
| No car in driveway for weeks | 1 |
| "Posted" / condemned notice | 4 |
| Fire damage | 4 |
| Estate/yard sale signs | 2 |

**Score 1–3:** Mild — add to cold list  
**Score 4–6:** Moderate — add to warm list + skip trace  
**Score 7+:** Hot — immediate skip trace + outreach

---

## Execution

### Route Planning Mode

**Step 1: Gather inputs**
```
Ask: "What area are you targeting today? How long do you have?"
```

**Step 2: Generate route**

Use Google Maps Directions API or provide manual waypoint list:
```python
# Route optimization via Google Maps API
import requests

GMAPS_KEY = "YOUR_GOOGLE_MAPS_API_KEY"
origin = "user_start_address"
target_area = "target_neighborhood"

# Generate 8-12 waypoints through the target area
waypoints = generate_grid_waypoints(target_area, count=10)

url = f"https://maps.googleapis.com/maps/api/directions/json"
params = {
    "origin": origin,
    "destination": origin,  # loop back
    "waypoints": "optimize:true|" + "|".join(waypoints),
    "key": GMAPS_KEY
}
response = requests.get(url, params=params)
```

**Alternative (no API key):** Generate a Google Maps URL manually:
```
https://www.google.com/maps/dir/[start]/[waypoint1]/[waypoint2]/[waypoint3]/[start]
```

**Step 3: Return route + tips**
- Estimated drive time and distance
- Key streets to hit
- Google Maps link (opens on phone)
- Reminder: Look for distress signals, don't just drive fast

---

### Property Logging Mode

**Step 1: Parse the property input**

User says: "Log 4521 Oak Ave — boarded windows, overgrown, looks abandoned"

Extract:
```json
{
  "address": "4521 Oak Ave",
  "city": "[current target area]",
  "distress_signals": ["boarded windows", "overgrown", "abandoned"],
  "distress_score": 7,
  "tier": "HOT",
  "logged_at": "2026-03-20T14:30:00",
  "status": "Needs skip trace"
}
```

**Step 2: Store to session log**
Append to `~/d4d-session-[date].csv` or active Notion database.

**Step 3: Auto-flag high-score leads**
If score ≥ 7: "🔥 Hot lead flagged — queued for skip trace."

---

### Export Mode

Generate CSV with columns:
```
address, city, state, zip, distress_signals, distress_score, tier, date_logged, skip_trace_status, notes
```

Push to Notion Lead Database or ClickUp:
- **Notion:** Add to RE Reset Lead Pipeline database
- **ClickUp:** Create task in Lead Gen list with address as title

---

## Output Format

### Route Output
```
🗺️ D4D Route — [Target Area] | ~[X] miles | Est. [Y] minutes

Waypoints:
1. [Street Name] — older housing, 70s construction
2. [Street Name] — high vacancy signals
3. [Street Name] — known distressed block
...

📱 Open in Google Maps: [URL]

💡 Tips for today:
- Drive slow (10–15 mph)
- Note any signs of estate situations
- Look for overgrown + dark windows combo
```

### Lead Log Output
```
📍 LOGGED: 4521 Oak Ave
Distress: Boarded windows, overgrown, abandoned
Score: 7/10 🔥 HOT
Status: Queued for skip trace
Session total: 4 leads logged
```

### Session Summary
```
📋 D4D SESSION SUMMARY — March 20, 2026
Area: East Lubbock
Duration: 1h 45min
Leads logged: 12

🔥 HOT (7+): 3 leads
⚠️ WARM (4-6): 5 leads  
❄️ COLD (1-3): 4 leads

Next step: Run skip trace on 3 hot leads
Export: ~/d4d-session-2026-03-20.csv
```

---

## Integration Map

| Connects To | How |
|-------------|-----|
| Skip Trace Bot (#1) | Auto-queue hot leads for skip trace |
| Skip Trace Enricher (#1) | Enrich logged addresses with owner contact |
| Lead Data Stack (#9) | Push all D4D leads to central database |
| Distressed Property Scraper | Cross-reference flagged addresses |
| Daily MLS Feed (#14) | Check if any D4D leads are listed |

---

## Quick Start

```
Marcus, I'm going driving for dollars in East Lubbock today. I have 2 hours. 
Starting from 1234 Main St, Lubbock TX.
```

```
Marcus, log a property: 901 Cedar Ave, overgrown, blue tarp on roof, no cars for weeks.
```

```
Marcus, export my D4D leads from today to CSV.
```

---

## Notes

- Google Maps API key needed for automated route optimization; manual URL fallback always available
- For iOS: "Driving for Dollars" app (DealMachine) can supplement this skill
- Session logs stored in `~/d4d-sessions/` by default
- Distress scoring is subjective — trust your gut and adjust scores as needed
