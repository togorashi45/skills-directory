# Meds Tracker Skill

Manage Jake's supplement, peptide, and medication schedule. Answers timing questions, logs compliance, and tracks supply status.

## Notion Database IDs
- **Meds & Supplements Tracker:** `3284c2ea-4c67-812a-8cf6-df2eb98c34dc`
- **Daily Meds Log:** `3284c2ea-4c67-818c-a15c-cdaed96f5b21`
- **Notion Token:** `[YOUR_NOTION_API_KEY]`
- **Notion-Version:** `2022-06-28`

## Timing Groups (Reference)

### AM (upon waking)
- LDN 4.5mg
- MetaShred 2 caps
- Urolithin A 500-1000mg
- NAC 600mg (first dose)
- BioActive B-Complex 1 cap
- DHEA 25-50mg

### With Meals (Breakfast / Lunch / Dinner)
- Metformin 500mg (all 3 meals)
- Berberine 500mg (breakfast + dinner)
- Two-Per-Day Multi 1 cap (breakfast + dinner)
- CoQ10 100-200mg (any fat-containing meal)
- Astaxanthin 4-8mg (any fat-containing meal)
- Omega-3 2000-3000mg EPA+DHA (any meal)
- Vitamin D3 5000 IU + K2 180-200mcg (any fat-containing meal)
- Zinc Balance 1 cap (any meal)

### Midday
- MetaShred 1 cap
- NAC 600mg (second dose)

### Night (before bed)
- HGH 2 IU (IM injection)
- Magnesium Glycinate 200-400mg
- Magnesium L-Threonate 144-200mg
- Apigenin 50mg
- GHK-Cu topical (apply to skin)

### Anytime (Daily)
- Tadalafil 5mg
- Creatine 5g

### Weekly Injections
- Testosterone Cypionate 50mg IM — Monday / Wednesday / Friday
- Retatrutide 1-4mg — Weekly (titrate over 8 weeks)

## Triggers & How to Handle Them

### "What do I take now?" / "What's due?"
1. Get current MST time
2. Map to timing group:
   - 5 AM–10 AM → AM group
   - 7 AM–10 AM → also Breakfast/With Meals
   - 11 AM–1 PM → Midday group
   - 12 PM–2 PM → also Lunch/With Meals
   - 5 PM–8 PM → Dinner/With Meals
   - 8 PM–11 PM → Night group
   - Anytime → always include Tadalafil, Creatine
3. Return the relevant group formatted cleanly

### "Log AM meds" / "Mark [group] done"
Use exec to call the Notion API and update today's Daily Meds Log.

**Find or create today's log entry:**
```bash
python3 << 'PYEOF'
import json, urllib.request
from datetime import datetime

TOKEN = "[YOUR_NOTION_API_KEY]"
LOG_DB = "3284c2ea-4c67-818c-a15c-cdaed96f5b21"
TODAY = datetime.now().strftime("%Y-%m-%d")

# Query for today's entry
query = {
    "filter": {
        "property": "Date",
        "title": {"equals": TODAY}
    }
}
req = urllib.request.Request(
    f"https://api.notion.com/v1/databases/{LOG_DB}/query",
    data=json.dumps(query).encode(),
    headers={"Authorization": f"Bearer {TOKEN}", "Notion-Version": "2022-06-28", "Content-Type": "application/json"},
    method="POST"
)
with urllib.request.urlopen(req) as resp:
    data = json.load(resp)

if data["results"]:
    page_id = data["results"][0]["id"]
    print(f"EXISTS:{page_id}")
else:
    # Create today's entry
    payload = {
        "parent": {"database_id": LOG_DB},
        "properties": {
            "Date": {"title": [{"text": {"content": TODAY}}]}
        }
    }
    req2 = urllib.request.Request(
        "https://api.notion.com/v1/pages",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Notion-Version": "2022-06-28", "Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req2) as resp2:
        created = json.load(resp2)
    print(f"CREATED:{created['id']}")
PYEOF
```

**Update a checkbox (replace FIELD_NAME and PAGE_ID):**
```bash
python3 -c "
import json, urllib.request
PAGE_ID = 'PAGE_ID_HERE'
FIELD = 'AM Done'  # or Breakfast Done, Midday Done, Dinner Done, Night Done, Weekly Injections Done
TOKEN = '[YOUR_NOTION_API_KEY]'
payload = {'properties': {FIELD: {'checkbox': True}}}
req = urllib.request.Request(
    f'https://api.notion.com/v1/pages/{PAGE_ID}',
    data=json.dumps(payload).encode(),
    headers={'Authorization': f'Bearer {TOKEN}', 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json'},
    method='PATCH'
)
urllib.request.urlopen(req)
print('Updated!')
"
```

### "What's my compliance this week?"
Query Daily Meds Log for last 7 days, read Compliance % field from each entry, average them.

```bash
python3 << 'PYEOF'
import json, urllib.request
from datetime import datetime, timedelta

TOKEN = "[YOUR_NOTION_API_KEY]"
LOG_DB = "3284c2ea-4c67-818c-a15c-cdaed96f5b21"

# Get last 7 days of entries
req = urllib.request.Request(
    f"https://api.notion.com/v1/databases/{LOG_DB}/query",
    data=json.dumps({"page_size": 7}).encode(),
    headers={"Authorization": f"Bearer {TOKEN}", "Notion-Version": "2022-06-28", "Content-Type": "application/json"},
    method="POST"
)
with urllib.request.urlopen(req) as resp:
    data = json.load(resp)

results = data.get("results", [])
total = 0
count = 0
for r in results:
    props = r.get("properties", {})
    compliance = props.get("Compliance %", {}).get("formula", {}).get("number")
    if compliance is not None:
        total += compliance
        count += 1
        date = props.get("Date", {}).get("title", [{}])[0].get("text", {}).get("content", "?")
        print(f"  {date}: {compliance}%")

if count:
    print(f"\nWeekly Average: {round(total/count)}%")
else:
    print("No log entries found this week.")
PYEOF
```

### "When's my next Test Cyp injection?"
Test Cyp is Mon/Wed/Fri. Calculate next occurrence from today's date.

```python
from datetime import datetime, timedelta
today = datetime.now()
day = today.weekday()  # 0=Mon, 2=Wed, 4=Fri
injection_days = [0, 2, 4]
for i in range(1, 8):
    next_day = (today + timedelta(days=i)).weekday()
    if next_day in injection_days:
        next_date = today + timedelta(days=i)
        print(f"Next Test Cyp injection: {next_date.strftime('%A, %B %d')}")
        break
```

### "I'm running low on [supplement]"
Search Meds & Supplements Tracker for the item and update Supply Status to "Running Low".

```bash
python3 << 'PYEOF'
import json, urllib.request, sys

TOKEN = "[YOUR_NOTION_API_KEY]"
TRACKER_DB = "3284c2ea-4c67-812a-8cf6-df2eb98c34dc"
ITEM_NAME = sys.argv[1] if len(sys.argv) > 1 else ""

# Search for item
query = {"filter": {"property": "Name", "title": {"contains": ITEM_NAME}}}
req = urllib.request.Request(
    f"https://api.notion.com/v1/databases/{TRACKER_DB}/query",
    data=json.dumps(query).encode(),
    headers={"Authorization": f"Bearer {TOKEN}", "Notion-Version": "2022-06-28", "Content-Type": "application/json"},
    method="POST"
)
with urllib.request.urlopen(req) as resp:
    data = json.load(resp)

for r in data.get("results", []):
    page_id = r["id"]
    name = r["properties"]["Name"]["title"][0]["text"]["content"]
    payload = {"properties": {"Supply Status": {"select": {"name": "Running Low"}}}}
    req2 = urllib.request.Request(
        f"https://api.notion.com/v1/pages/{page_id}",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Notion-Version": "2022-06-28", "Content-Type": "application/json"},
        method="PATCH"
    )
    urllib.request.urlopen(req2)
    print(f"Updated {name} → Running Low")
PYEOF
```

## Cron Reminder Scripts

Cron jobs live at `/Users/marcusaureliusmolt/.openclaw/workspace/skills/meds-tracker/reminders/`

Scripts use the OpenClaw CLI to message Jake via Telegram using claude-haiku-4-5 (cheap).

## Notes
- Always confirm with Jake before marking any injection as done (high-stakes)
- Retatrutide dose increases weekly: Week 1: 1mg, Week 2: 1.5mg, Week 3: 2mg, Week 4: 2.5mg, Week 5: 3mg, Week 6: 3.5mg, Week 7: 4mg, Week 8+: 4mg
- Test Cyp rotation: track injection sites (left/right glute/quad, alternate)
- HGH: rotate injection sites to avoid lipodystrophy
