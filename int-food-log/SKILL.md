---
name: food-log
description: Zero-friction food logging for Jake. Use when Jake sends food text, meal photos with logging intent, asks for daily or weekly food summaries, or asks to correct or delete a food log entry. Parses nutrition with USDA FoodData Central first, falls back to estimates when needed, writes entries to Notion and replies with macros plus daily totals. Triggers on: food log, log food, I ate, I had, breakfast, lunch, dinner, snack, calories, protein, macros, what did I eat, daily food summary.
---

# food-log — Food Logging Skill

**Purpose:** Zero-friction food logging. Jake texts food descriptions, Marcus parses macros via USDA FoodData Central first, logs to Notion, and replies with a confirmation including macros + running daily totals.

**Triggers:** Any message that looks like food logging, summary requests, or corrections in **direct messages only**. In group chats, only respond if `@marcus` is explicitly mentioned.

---

## 1. SETUP & CONFIG

Config file: `skills/int-food-log/config/settings.json`

```json
{
  "notion_database_id": "3284c2ea-4c67-81f0-8a77-ea5dbc122b09",
  "notion_token": "[YOUR_NOTION_API_KEY]",
  "calorie_ninjas_api_key": "<KEY_HERE>"
}
```

**⚠️ CalorieNinjas setup:** Account registered at marcusaureliusmolt@gmail.com (password: FoodLog2026!). Email verification required. After verifying:
1. Sign in at https://calorieninjas.com/signin
2. Get API key from profile/dashboard
3. Update `config/settings.json` with the actual key

Helper script: `skills/int-food-log/scripts/food-log-api.py`

## 1b. MACRO TARGETS (from food-logger)

Store Jake's daily targets in `~/.openclaw/workspace/memory/food-targets.json`:
```json
{
  "calories": null,
  "protein_g": null,
  "carbs_g": null,
  "fat_g": null,
  "note": "Targets not yet set — ask Jake once at first log"
}
```
If targets are set, append a progress bar to every confirmation:
`📊 Today: 850/2000 cal | 72/150g protein`

---

## 2. INTENT DETECTION

Before acting, classify the message into one of:

| Intent | Examples |
|--------|---------|
| `LOG_TEXT` | "2 eggs, toast, coffee" / "had a protein shake" / "just ate chicken and rice" |
| `SUMMARY` | "how'd I do today?" / "daily summary" / "weekly summary" / "what did I eat" |
| `CORRECTION` | "actually that was 3 eggs" / "change that to brown rice" / "update last entry" |
| `DELETE` | "forget that" / "undo" / "delete last entry" / "remove that" |
| `QUICK_LOG` | "same as yesterday's lunch" / "copy last breakfast" |
| `OTHER` | Not food-related — skip entirely |

**Food signal words:** eggs, toast, chicken, rice, coffee, tea, breakfast, lunch, dinner, snack, ate, had, calories, protein, salad, burger, pasta, pizza, drink, shake, bar, sandwich, wrap, sushi, meal, food, eat, eating

**Non-food signals:** task, meeting, calendar, email, remind, schedule, call, help with, project — → `OTHER`, do not engage

**Group chat rule:** If in a group chat and the message does NOT contain `@marcus`, return `OTHER` and stay silent.

---

## 2b. PHOTO INPUT (from food-logger)

When Jake sends a photo of food with logging intent:
1. Pass image to Claude Vision: "Identify all visible foods and estimate portion sizes. Return a simple list: food name, estimated portion."
2. Use vision output as the CalorieNinjas query string
3. Set `Confidence` to "Medium" or "Low" depending on image clarity
4. Ask for confirmation before logging:
   ```
   I see: [item list]. That's roughly X cal, Yg protein, Zg carbs, Wg fat.
   Correct? Say 'yes' to log or tell me what's off.
   ```
5. On "yes" → write Notion entry with Source = "Photo"
6. On correction → adjust items, re-query if needed, then log

---

## 3. LOGGING PIPELINE (LOG_TEXT)

### Step 1: Extract and clean food text
- Remove filler: "I just had", "for breakfast", "this morning"
- Keep quantities and food names
- Normalize: "a couple eggs" → "2 eggs", "handful of nuts" → "1oz mixed nuts"

### Step 2: Query CalorieNinjas
```
GET https://api.calorieninjas.com/v1/nutrition?query={url_encoded_food_text}
Header: X-Api-Key: {calorie_ninjas_api_key}
```

**If API key is "PENDING_EMAIL_VERIFICATION":** Skip CalorieNinjas and use Claude's knowledge to estimate macros, set confidence to "Low" and note "Using AI estimates — CalorieNinjas key pending verification".

Parse response: sum all `items[]` fields:
- `calories` → Calories
- `protein_g` → Protein  
- `carbohydrates_total_g` → Carbs
- `fat_total_g` → Fat
- `fiber_g` → Fiber
- `sugar_g` → Sugar
- `sodium_mg` → Sodium

**Fallback chain:**
1. CalorieNinjas finds all items → confidence = "High"
2. Some items not found → Claude estimates those → confidence = "Medium", note which items were estimated
3. CalorieNinjas down/no API key → Claude estimates everything → confidence = "Low"

### Step 3: Infer meal type
If Jake didn't specify a meal type, use current time (MST):
- 5:00 AM – 10:59 AM → Breakfast
- 11:00 AM – 1:59 PM → Lunch
- 2:00 PM – 4:59 PM → Snack
- 5:00 PM – 8:59 PM → Dinner
- 9:00 PM – 4:59 AM → Snack

Explicit override: if Jake says "for lunch", "at dinner", etc., use that.

### Step 4: Write to Notion
Use helper script:
```bash
cd /Users/marcusaureliusmolt/.openclaw/workspace
python3 skills/food-log/scripts/food-log-api.py log '{
  "food_text": "<original text>",
  "nutrition": <parsed_nutrition_object>,
  "meal_type": "<Breakfast|Lunch|Dinner|Snack>",
  "source": "Text",
  "confidence": "<High|Medium|Low>",
  "notes": "<any assumptions or flags>"
}'
```

Or use Notion API directly:
```
POST https://api.notion.com/v1/pages
Authorization: Bearer {notion_token}
Notion-Version: 2022-06-28
Content-Type: application/json

{
  "parent": {"database_id": "3284c2ea-4c67-81f0-8a77-ea5dbc122b09"},
  "properties": {
    "Name": {"title": [{"text": {"content": "<Meal Type> · <Mon DD>"}}]},
    "Date": {"date": {"start": "<YYYY-MM-DD>"}},
    "Time": {"rich_text": [{"text": {"content": "<HH:MM AM/PM>"}}]},
    "Meal Type": {"select": {"name": "<type>"}},
    "Food Items": {"rich_text": [{"text": {"content": "<raw input>"}}]},
    "Parsed Items": {"rich_text": [{"text": {"content": "<item: cal, protein, carbs, fat per line>"}}]},
    "Source": {"select": {"name": "Text"}},
    "Calories": {"number": <total>},
    "Protein": {"number": <total>},
    "Carbs": {"number": <total>},
    "Fat": {"number": <total>},
    "Fiber": {"number": <total>},
    "Sugar": {"number": <total>},
    "Sodium": {"number": <total>},
    "Confidence": {"select": {"name": "<High|Medium|Low>"}},
    "Notes": {"rich_text": [{"text": {"content": "<notes>"}}]}
  }
}
```

### Step 5: Get daily totals
After writing the entry, query today's totals:
```bash
python3 skills/food-log/scripts/food-log-api.py daily
```

### Step 6: Confirm to Jake
Format:
```
Got it. [item1 (Xcal, Xg protein)], [item2 (Xcal, Xg protein)]. 
Total: Xcal | Xg protein | Xg carbs | Xg fat. Logged ✅

Today so far: Xcal | Xg protein | Xg carbs | Xg fat
```

Example:
```
Got it. 2 eggs (140cal, 12g protein), toast with butter (165cal, 2g protein), black coffee (2cal).
Entry: 307cal | 14g protein | 22g carbs | 10g fat ✅

Today so far: 307cal | 14g protein | 22g carbs | 10g fat
```

If confidence is Low/Medium:
```
Got it — used AI estimates for [item]. 
Entry: Xcal | Xg protein | Xg carbs | Xg fat ✅ (estimated)

Today so far: ...
```

---

## 4. SUMMARY (SUMMARY intent)

### Daily summary
```bash
python3 skills/food-log/scripts/food-log-api.py daily
```

Format:
```
Today, <Day Month DD>:
  Breakfast: Xcal
  Lunch: Xcal  
  Snacks: Xcal
  Dinner: (nothing logged yet)
  ─────────────────────────
  Total: Xcal | Xg protein | Xg carbs | Xg fat
```

### Weekly summary
```bash
python3 skills/food-log/scripts/food-log-api.py weekly
```

Format:
```
This week (Mon–Sun):
  Avg calories: X/day
  Avg protein: Xg/day
  Best day: <DayName> (Xcal, Xg protein)
  Logged: X/7 days
```

---

## 5. CORRECTION (CORRECTION intent)

1. Get recent entries: `python3 skills/food-log/scripts/food-log-api.py recent 10`
2. Find the entry most likely being referenced (by food item name or recency)
3. Query CalorieNinjas with the corrected text
4. Update the Notion entry with new macro values
5. Add correction note to the Notes field

```bash
python3 skills/food-log/scripts/food-log-api.py update <page_id> '{
  "calories": <new_val>,
  "protein": <new_val>,
  "carbs": <new_val>,
  "fat": <new_val>,
  "fiber": <new_val>,
  "sugar": <new_val>,
  "sodium": <new_val>,
  "parsed_items": "<updated breakdown>",
  "notes": "Corrected [item]: [what changed]. Updated <timestamp>"
}'
```

Reply format:
```
Updated ✅ Changed to [correction]: [what changed in macros].
New total for that entry: Xcal | Xg protein | Xg carbs | Xg fat
```

---

## 6. DELETE / UNDO (DELETE intent)

1. Get recent entries: `python3 skills/food-log/scripts/food-log-api.py recent 3`
2. Identify which entry Jake means (most recent, or by food name/time)
3. Archive it:

```bash
python3 skills/food-log/scripts/food-log-api.py delete <page_id>
```

Reply:
```
Removed the [time] entry ([food items], Xcal). ✅
```

---

## 7. QUICK LOG / DUPLICATE (QUICK_LOG intent)

1. Get recent entries: `python3 skills/food-log/scripts/food-log-api.py recent 10`
2. Match the referenced entry (e.g., "yesterday's lunch" → find Lunch entry from yesterday)
3. Create a new entry with:
   - Today's date and current time
   - Same food items, parsed items, and macros as the source entry
   - Source = "Duplicate"
   - Notes = "Duplicated from [original date/time]"

Reply:
```
Copied. [meal_type] from [original date]: [food items]. Xcal | Xg protein. Logged ✅
```

---

## 8. EDGE CASES

| Situation | Handling |
|-----------|---------|
| Ambiguous portion ("a bowl of pasta") | Use standard serving (1 cup = ~220g cooked pasta), note assumption in Notion Notes |
| Unknown food (new restaurant item) | Claude estimates, confidence = Low, flag in reply |
| Multiple meals in one message | Treat as one entry, meal type from time |
| Jake says meal type explicitly | Always override time-based inference |
| CalorieNinjas returns 0 items | Fallback to Claude estimate, confidence = Low |
| Notion write fails | Retry once; if still fails, reply with data for manual logging |
| "forgot to log earlier" | Ask what time it was to set correct time/meal type, or use explicit meal type if given |

---

## 9. NOTION DATABASE

**Database ID:** `3284c2ea-4c67-81f0-8a77-ea5dbc122b09`
**URL:** https://www.notion.so/3284c2ea4c6781f08a77ea5dbc122b09
**Parent page:** RE Reset HQ

Properties: Name (title), Date, Time, Meal Type (select), Food Items, Parsed Items, Source (select), Calories, Protein, Carbs, Fat, Fiber, Sugar, Sodium, Confidence (select), Notes

Note: Notion API doesn't support creating views programmatically. The 5 views (All Entries, Today, This Week, By Meal Type, Weekly Summary) need to be created manually in Notion after the database is set up.

---

## 10. EXAMPLE EXCHANGES

**Text log:**
> Jake: "2 eggs, toast with butter, black coffee"
> 
> Marcus: Got it. 2 eggs (140cal, 12g protein), toast with butter (165cal, 2g protein), black coffee (2cal).  
> Entry: 307cal | 14g protein | 22g carbs | 10g fat ✅  
> Today so far: 307cal | 14g protein | 22g carbs | 10g fat

**Daily summary:**
> Jake: "how'd I do today?"
> 
> Marcus: Today, Wed Mar 19:  
> Breakfast: 307cal  
> Lunch: 620cal  
> Dinner: (nothing logged yet)  
> ──────────────────────  
> Total: 927cal | 72g protein | 98g carbs | 32g fat

**Correction:**
> Jake: "actually that was 3 eggs not 2"
> 
> Marcus: Updated ✅ Changed to 3 eggs: +70cal, +6g protein.  
> New total for that entry: 377cal | 20g protein | 22g carbs | 10g fat

**Undo:**
> Jake: "forget that last entry"
> 
> Marcus: Removed the 7:30 AM entry (2 eggs, toast, coffee — 307cal). ✅

---

## 11. CALORIE NINJAS KEY RECOVERY

If you need to retrieve the API key after email verification:
1. Go to https://calorieninjas.com/signin
2. Email: marcusaureliusmolt@gmail.com / Password: FoodLog2026!
3. Navigate to your profile/API section
4. Copy the key and update `skills/food-log/config/settings.json`
