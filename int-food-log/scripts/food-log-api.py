#!/usr/bin/env python3
"""
food-log-api.py — CalorieNinjas + Notion wrapper for the food-log skill
Usage: python3 food-log-api.py <command> [args]

Commands:
  lookup <query>          — Query CalorieNinjas for nutrition data
  log <json_entry>        — Write a food entry to Notion
  update <page_id> <json> — Update an existing Notion entry
  delete <page_id>        — Delete (archive) an entry
  daily                   — Get today's totals from Notion
  weekly                  — Get last 7 days totals from Notion
  recent <n>              — Get most recent n entries
"""

import sys
import json
import os
import re
import requests
from datetime import datetime, timedelta, date
import urllib.parse
import subprocess

# ─── Config ───────────────────────────────────────────────────────────────────

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../config/settings.json")

def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)

def load_secret(config: dict, config_key: str, env_key: str, op_item: str, op_field: str) -> str:
    """Load a credential from config, env, then 1Password. Never print the value."""
    if config.get(config_key):
        return config[config_key]
    if os.environ.get(env_key):
        return os.environ[env_key]
    try:
        result = subprocess.run(
            [
                "zsh",
                "-lc",
                f"source ~/.zshrc && op item get {json.dumps(op_item)} --vault Openclaw --fields {json.dumps(op_field)} --reveal",
            ],
            capture_output=True,
            text=True,
            timeout=15,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return ""

config = load_config()
NOTION_TOKEN = load_secret(config, "notion_token", "NOTION_API_KEY", "Notion API", "API Key")
NOTION_DB_ID = config["notion_database_id"]
CALORIE_API_KEY = config.get("calorie_ninjas_api_key", "")

NOTION_HEADERS = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Notion-Version": "2022-06-28",
    "Content-Type": "application/json"
}

CALORIE_HEADERS = {
    "X-Api-Key": CALORIE_API_KEY
}

# ─── API Ninjas Nutrition API ───────────────────────────────────────────────────

API_NINJAS_KEY = load_secret(config, "api_ninjas_key", "API_NINJAS_KEY", "API Ninjas", "credential")
USDA_API_KEY = load_secret(config, "usda_api_key", "USDA_API_KEY", "USDA FoodData Central API", "credential") or "DEMO_KEY"

# Common portion multipliers (grams per typical serving)
PORTION_MULTIPLIERS = {
    "egg": 50, "eggs": 50,
    "toast": 30, "bread": 30, "slice": 30,
    "coffee": 240, "cup": 240, "cups": 240,
    "butter": 14, "tbsp": 15, "tbsps": 15, "tsp": 5, "tsps": 5,
    "chicken": 85, "beef": 85, "steak": 170,
    "rice": 150, "pasta": 140,
    "apple": 180, "banana": 120,
    "salad": 150, "bowl": 250,
}

def split_food_items(query: str) -> list:
    """Split a multi-item food description into individual items."""
    query = query.lower().strip()
    
    # Common toppings/condiments that should be separate items
    toppings = ['butter', 'jam', 'cheese', 'sauce', 'dressing', 'syrup', 
                'cream', 'sugar', 'milk', 'oil', 'mayo', 'ketchup', 'mustard',
                'peanut butter', 'avocado', 'honey', 'salt', 'pepper']
    
    # Extract toppings first
    extracted_items = []
    remaining = query
    
    for topping in toppings:
        # Match "with butter", "and butter", or just "butter" at end
        patterns = [
            rf'\s+with\s+{topping}\b',
            rf'\s+and\s+{topping}\b',
            rf'\b{topping}\b',
        ]
        for pattern in patterns:
            match = re.search(pattern, remaining)
            if match:
                extracted_items.append(topping)
                remaining = remaining[:match.start()] + remaining[match.end():]
                remaining = re.sub(r'\s+', ' ', remaining).strip()
                # Clean up trailing/leading punctuation
                remaining = remaining.strip(',').strip()
                break
    
    # Split remaining by comma and 'and'
    main_items = [item.strip() for item in re.split(r',\s*|\s+and\s+', remaining) if item.strip()]
    
    # Filter out empty strings
    all_items = [item for item in main_items + extracted_items if item and item not in ['', 'with', 'and']]
    
    return all_items if all_items else [query]

def clean_query_for_usda(item_text: str) -> str:
    """Clean up food description for better USDA matching."""
    # Remove quantities to get better matches
    cleaned = item_text
    
    # Remove numbers + units at start
    cleaned = re.sub(r'^\d+\s*(oz|g|lbs?|cups?|tbsps?|tsps?|slices?)\s*', '', cleaned)
    cleaned = re.sub(r'^\d+\s*', '', cleaned)  # Remove leading numbers
    
    # Handle common foods better
    replacements = {
        'black coffee': 'coffee brewed black no sugar',
        'coffee': 'coffee brewed',
        'eggs': 'egg whole raw',
        'egg': 'egg whole raw',
        'toast': 'bread toasted white',
        'butter': 'butter salted',
    }
    
    for key, val in replacements.items():
        if cleaned == key or cleaned.startswith(key + ' '):
            cleaned = val + cleaned[len(key):]
            break
    
    return cleaned.strip()

def estimate_portion(item_text: str) -> float:
    """Estimate portion size in grams for a single food item."""
    
    # Check for explicit quantities at start
    qty_match = re.match(r'^(\d+)\s*(eggs?|slices?|cups?|tbsps?|tsps?|oz|g)\s*', item_text.lower())
    if qty_match:
        qty = int(qty_match.group(1))
        unit = qty_match.group(2)
        multipliers = {
            'egg': 50, 'eggs': 50,
            'slice': 30, 'slices': 30,
            'cup': 240, 'cups': 240,
            'tbsp': 15, 'tbsps': 15,
            'tsp': 5, 'tsps': 5,
            'oz': 28, 'g': 1,
        }
        return qty * multipliers.get(unit, 100)
    
    # Check for plain number (like "2 eggs")
    qty_match = re.match(r'^(\d+)\s+', item_text.lower())
    if qty_match:
        qty = int(qty_match.group(1))
        # Detect food type
        if 'egg' in item_text:
            return qty * 50
        elif any(x in item_text for x in ['toast', 'bread', 'slice']):
            return qty * 30
        elif 'cup' in item_text or 'coffee' in item_text:
            return qty * 240
    
    # Check for keywords
    for keyword, grams in PORTION_MULTIPLIERS.items():
        if keyword in item_text.lower():
            return grams
    
    # Default
    return 100

def lookup_single_item(item_text: str) -> dict:
    """Query USDA FoodData Central for a single food item."""
    
    usda_query = clean_query_for_usda(item_text)
    url = f"https://api.nal.usda.gov/fdc/v1/foods/search?api_key={USDA_API_KEY}&query={urllib.parse.quote(usda_query)}&pageSize=1"
    
    resp = requests.get(url, timeout=10)
    
    if resp.status_code != 200:
        print(f"  USDA error: {resp.status_code} {resp.text[:100]}")
        return None
    
    data = resp.json()
    foods = data.get("foods", [])
    
    if not foods:
        return None
    
    food = foods[0]
    
    # Build nutrient map, preferring calories (kcal) over kilojoules
    nutrients = {}
    for n in food.get("foodNutrients", []):
        name = n["nutrientName"]
        value = n["value"]
        unit = n.get("foodNutrientUnitName", "")
        
        # For Energy, prefer kcal over kJ
        if name == "Energy":
            if unit.lower() in ["kcal", "cal", "calories"] or "cal" in unit.lower():
                nutrients[name] = value
            elif unit.lower() in ["kj", "kilojoules"] and name not in nutrients:
                # Skip kJ if we already have kcal
                pass
            else:
                nutrients[name] = value
        else:
            nutrients[name] = value
    
    name = food.get("description", item_text)
    portion_g = estimate_portion(item_text)
    scale = portion_g / 100.0
    
    # Get calories - prefer kcal, fallback to kJ/4.184
    energy_kcal = nutrients.get("Energy", 0)
    if energy_kcal > 1000:  # Likely kJ, convert to kcal
        energy_kcal = energy_kcal / 4.184
    
    return {
        "name": name,
        "calories": round(energy_kcal * scale),
        "protein_g": round(nutrients.get("Protein", 0) * scale, 1),
        "carbohydrates_total_g": round(nutrients.get("Carbohydrate, by difference", 0) * scale, 1),
        "fat_total_g": round(nutrients.get("Total lipid (fat)", 0) * scale, 1),
        "fiber_g": round(nutrients.get("Fiber, total dietary", 0) * scale, 1),
        "sugar_g": round(nutrients.get("Sugars, total including NLEA", 0) * scale, 1),
        "sodium_mg": round(nutrients.get("Sodium, Na", 0) * scale),
        "portion_g": portion_g
    }

def lookup_api_ninjas(query: str) -> dict:
    """Query USDA FoodData Central for nutrition data, splitting multi-item queries."""
    
    items = split_food_items(query)
    all_items = []
    parsed_lines = []
    totals = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "fiber": 0, "sugar": 0, "sodium": 0}
    notes_parts = []
    
    for item_text in items:
        result = lookup_single_item(item_text)
        if result:
            all_items.append(result)
            parsed_lines.append(f"{result['name']}: {result['calories']} cal, {result['protein_g']}g protein, {result['carbohydrates_total_g']}g carbs, {result['fat_total_g']}g fat")
            
            # Map result keys to totals keys
            key_map = {
                'calories': 'calories',
                'protein_g': 'protein',
                'carbohydrates_total_g': 'carbs',
                'fat_total_g': 'fat',
                'fiber_g': 'fiber',
                'sugar_g': 'sugar',
                'sodium_mg': 'sodium'
            }
            for result_key, totals_key in key_map.items():
                if result_key in result:
                    totals[totals_key] += result[result_key]
            
            notes_parts.append(f"{item_text} (~{result['portion_g']}g)")
        else:
            notes_parts.append(f"{item_text} (not found in USDA)")
    
    if not all_items:
        return {"error": "No foods found", "items": [], "query": query}
    
    # Round totals
    for k in totals:
        totals[k] = round(totals[k], 1)
    
    return {
        "items": all_items,
        "parsed_lines": parsed_lines,
        "totals": totals,
        "confidence": "Medium",
        "notes": "USDA data: " + "; ".join(notes_parts)
    }

# ─── LLM Macro Estimation (Kimi K2.6 via Ollama) ───────────────────────────────

def lookup_nutrition(query: str) -> dict:
    """Estimate macros using LLM (Kimi K2.6 via Ollama)."""
    
    # First try USDA API for factual data
    usda_result = lookup_api_ninjas(query)
    if "error" not in usda_result and usda_result.get("items"):
        return usda_result
    
    # Fallback to LLM estimation
    prompt = f"""You are a nutrition database. Given a food description, estimate the nutritional content.

Food description: "{query}"

Return ONLY a JSON object in this exact format (no markdown, no explanation):
{{
  "items": [
    {{
      "name": "food item name",
      "calories": 0,
      "protein_g": 0.0,
      "carbohydrates_total_g": 0.0,
      "fat_total_g": 0.0,
      "fiber_g": 0.0,
      "sugar_g": 0.0,
      "sodium_mg": 0
    }}
  ],
  "notes": "any assumptions made"
}}

Be precise with portions. If portion is unclear, use standard serving sizes and note it."""

    try:
        # Try Ollama first (local Kimi K2.6)
        resp = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "kimi-k2.6",
                "prompt": prompt,
                "stream": False,
                "format": "json"
            },
            timeout=30
        )
        
        if resp.status_code == 200:
            data = resp.json()
            response_text = data.get("response", "")
        else:
            # Fallback: Z AI API (GLM/Kimi provider)
            # Try 1Password first, then env var
            api_key = load_secret(config, "z_ai_api_key", "Z_AI_API_KEY", "Z AI API", "credential")
            if not api_key:
                return {"error": "No LLM API key available (Z AI key not found)", "items": [], "query": query}
            
            resp = requests.post(
                "https://open.bigmodel.cn/api/paas/v4/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "glm-5.1",
                    "messages": [{"role": "user", "content": prompt}],
                    "response_format": {"type": "json_object"}
                },
                timeout=30
            )
            if resp.status_code == 200:
                data = resp.json()
                response_text = data["choices"][0]["message"]["content"]
            else:
                return {"error": f"Z AI API error: {resp.status_code} {resp.text[:200]}", "items": [], "query": query}
        
        parsed = json.loads(response_text)
        items = parsed.get("items", [])
        notes = parsed.get("notes", "")
        
        if not items:
            return {"error": "No items found", "items": [], "query": query}
        
        # Sum totals
        totals = {
            "calories": 0, "protein": 0, "carbs": 0, "fat": 0,
            "fiber": 0, "sugar": 0, "sodium": 0
        }
        parsed_lines = []
        
        for item in items:
            name = item.get("name", "unknown")
            cal = round(item.get("calories", 0))
            protein = round(item.get("protein_g", 0), 1)
            carbs = round(item.get("carbohydrates_total_g", 0), 1)
            fat = round(item.get("fat_total_g", 0), 1)
            fiber = round(item.get("fiber_g", 0), 1)
            sugar = round(item.get("sugar_g", 0), 1)
            sodium = round(item.get("sodium_mg", 0))
            
            totals["calories"] += cal
            totals["protein"] += protein
            totals["carbs"] += carbs
            totals["fat"] += fat
            totals["fiber"] += fiber
            totals["sugar"] += sugar
            totals["sodium"] += sodium
            
            parsed_lines.append(f"{name}: {cal} cal, {protein}g protein, {carbs}g carbs, {fat}g fat")
        
        # Round totals
        for k in totals:
            totals[k] = round(totals[k], 1)
        
        return {
            "items": items,
            "parsed_lines": parsed_lines,
            "totals": totals,
            "confidence": "Medium",
            "notes": notes
        }
        
    except Exception as e:
        return {"error": f"LLM estimation failed: {str(e)}", "items": [], "query": query}

# ─── Notion writes ─────────────────────────────────────────────────────────────

def infer_meal_type(hour: int) -> str:
    """Infer meal type from hour of day (24h)."""
    if 5 <= hour < 11:
        return "Breakfast"
    elif 11 <= hour < 14:
        return "Lunch"
    elif 14 <= hour < 17:
        return "Snack"
    elif 17 <= hour < 21:
        return "Dinner"
    else:
        return "Snack"

def create_entry(food_text: str, nutrition: dict, meal_type: str = None, 
                  source: str = "Text", confidence: str = "High", notes: str = "") -> dict:
    """Create a new food log entry in Notion."""
    now = datetime.now()
    hour = now.hour
    
    if not meal_type:
        meal_type = infer_meal_type(hour)
    
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%I:%M %p")
    entry_name = f"{meal_type} · {now.strftime('%b %-d')}"
    
    totals = nutrition.get("totals", {})
    parsed_lines = nutrition.get("parsed_lines", [])
    parsed_text = "\n".join(parsed_lines)
    
    page = {
        "parent": {"database_id": NOTION_DB_ID},
        "properties": {
            "Name": {"title": [{"text": {"content": entry_name}}]},
            "Date": {"date": {"start": date_str}},
            "Time": {"rich_text": [{"text": {"content": time_str}}]},
            "Meal Type": {"select": {"name": meal_type}},
            "Food Items": {"rich_text": [{"text": {"content": food_text}}]},
            "Parsed Items": {"rich_text": [{"text": {"content": parsed_text}}]},
            "Source": {"select": {"name": source}},
            "Confidence": {"select": {"name": confidence}},
            "Calories": {"number": totals.get("calories", 0)},
            "Protein": {"number": totals.get("protein", 0)},
            "Carbs": {"number": totals.get("carbs", 0)},
            "Fat": {"number": totals.get("fat", 0)},
            "Fiber": {"number": totals.get("fiber", 0)},
            "Sugar": {"number": totals.get("sugar", 0)},
            "Sodium": {"number": totals.get("sodium", 0)},
        }
    }
    
    if notes:
        page["properties"]["Notes"] = {"rich_text": [{"text": {"content": notes}}]}
    
    resp = requests.post("https://api.notion.com/v1/pages", 
                         headers=NOTION_HEADERS, json=page, timeout=10)
    
    if resp.status_code != 200:
        return {"error": f"Notion write failed: {resp.status_code} {resp.text}"}
    
    data = resp.json()
    return {"ok": True, "page_id": data["id"], "entry_name": entry_name, 
            "meal_type": meal_type, "time": time_str, "totals": totals}

def update_entry(page_id: str, updates: dict) -> dict:
    """Update an existing Notion entry."""
    properties = {}
    
    if "calories" in updates:
        properties["Calories"] = {"number": updates["calories"]}
    if "protein" in updates:
        properties["Protein"] = {"number": updates["protein"]}
    if "carbs" in updates:
        properties["Carbs"] = {"number": updates["carbs"]}
    if "fat" in updates:
        properties["Fat"] = {"number": updates["fat"]}
    if "fiber" in updates:
        properties["Fiber"] = {"number": updates["fiber"]}
    if "sugar" in updates:
        properties["Sugar"] = {"number": updates["sugar"]}
    if "sodium" in updates:
        properties["Sodium"] = {"number": updates["sodium"]}
    if "parsed_items" in updates:
        properties["Parsed Items"] = {"rich_text": [{"text": {"content": updates["parsed_items"]}}]}
    if "notes" in updates:
        properties["Notes"] = {"rich_text": [{"text": {"content": updates["notes"]}}]}
    if "food_items" in updates:
        properties["Food Items"] = {"rich_text": [{"text": {"content": updates["food_items"]}}]}
    
    resp = requests.patch(f"https://api.notion.com/v1/pages/{page_id}",
                          headers=NOTION_HEADERS, json={"properties": properties}, timeout=10)
    
    if resp.status_code != 200:
        return {"error": f"Notion update failed: {resp.status_code}"}
    
    return {"ok": True, "page_id": page_id}

def delete_entry(page_id: str) -> dict:
    """Archive (soft-delete) an entry in Notion."""
    resp = requests.patch(f"https://api.notion.com/v1/pages/{page_id}",
                          headers=NOTION_HEADERS, json={"archived": True}, timeout=10)
    
    if resp.status_code != 200:
        return {"error": f"Notion delete failed: {resp.status_code}"}
    
    return {"ok": True}

# ─── Notion queries ────────────────────────────────────────────────────────────

def query_entries(filter_obj: dict, sorts: list = None) -> list:
    """Query the Notion food log database."""
    body = {"filter": filter_obj}
    if sorts:
        body["sorts"] = sorts
    
    resp = requests.post(f"https://api.notion.com/v1/databases/{NOTION_DB_ID}/query",
                         headers=NOTION_HEADERS, json=body, timeout=10)
    
    if resp.status_code != 200:
        return []
    
    return resp.json().get("results", [])

def get_daily_totals(target_date: str = None) -> dict:
    """Get totals for a given date (default: today)."""
    if not target_date:
        target_date = date.today().isoformat()
    
    entries = query_entries(
        {"property": "Date", "date": {"equals": target_date}},
        [{"property": "Date", "direction": "ascending"}]
    )
    
    if not entries:
        return {"date": target_date, "entries": [], "totals": {
            "calories": 0, "protein": 0, "carbs": 0, "fat": 0,
            "fiber": 0, "sugar": 0, "sodium": 0
        }, "by_meal": {}}
    
    totals = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0,
              "fiber": 0, "sugar": 0, "sodium": 0}
    by_meal = {}
    entry_list = []
    
    for e in entries:
        props = e.get("properties", {})
        
        def get_num(key):
            v = props.get(key, {})
            return v.get("number") or 0
        
        def get_text(key):
            items = props.get(key, {}).get("rich_text", [])
            return items[0]["plain_text"] if items else ""
        
        def get_select(key):
            s = props.get(key, {}).get("select")
            return s["name"] if s else ""
        
        def get_title():
            items = props.get("Name", {}).get("title", [])
            return items[0]["plain_text"] if items else ""
        
        cal = get_num("Calories")
        protein = get_num("Protein")
        carbs = get_num("Carbs")
        fat = get_num("Fat")
        meal_type = get_select("Meal Type")
        time_val = get_text("Time")
        food_items = get_text("Food Items")
        
        totals["calories"] += cal
        totals["protein"] += protein
        totals["carbs"] += carbs
        totals["fat"] += fat
        totals["fiber"] += get_num("Fiber")
        totals["sugar"] += get_num("Sugar")
        totals["sodium"] += get_num("Sodium")
        
        if meal_type not in by_meal:
            by_meal[meal_type] = {"calories": 0, "protein": 0}
        by_meal[meal_type]["calories"] += cal
        by_meal[meal_type]["protein"] += protein
        
        entry_list.append({
            "id": e["id"],
            "name": get_title(),
            "meal_type": meal_type,
            "time": time_val,
            "food_items": food_items,
            "calories": cal,
            "protein": protein
        })
    
    return {"date": target_date, "entries": entry_list, "totals": totals, "by_meal": by_meal}

def get_weekly_summary() -> dict:
    """Get summary for the past 7 days."""
    today = date.today()
    week_ago = (today - timedelta(days=6)).isoformat()
    today_str = today.isoformat()
    
    entries = query_entries(
        {"and": [
            {"property": "Date", "date": {"on_or_after": week_ago}},
            {"property": "Date", "date": {"on_or_before": today_str}}
        ]},
        [{"property": "Date", "direction": "ascending"}]
    )
    
    days = {}
    for e in entries:
        props = e.get("properties", {})
        d = props.get("Date", {}).get("date", {})
        date_val = d.get("start", "") if d else ""
        if not date_val:
            continue
        
        cal = (props.get("Calories", {}).get("number") or 0)
        protein = (props.get("Protein", {}).get("number") or 0)
        carbs = (props.get("Carbs", {}).get("number") or 0)
        fat = (props.get("Fat", {}).get("number") or 0)
        
        if date_val not in days:
            days[date_val] = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "entries": 0}
        days[date_val]["calories"] += cal
        days[date_val]["protein"] += protein
        days[date_val]["carbs"] += carbs
        days[date_val]["fat"] += fat
        days[date_val]["entries"] += 1
    
    if not days:
        return {"days": {}, "averages": {}, "days_logged": 0}
    
    avg_cal = round(sum(d["calories"] for d in days.values()) / len(days))
    avg_protein = round(sum(d["protein"] for d in days.values()) / len(days), 1)
    
    best_day = max(days.items(), key=lambda x: x[1]["protein"])
    
    return {
        "days": days,
        "days_logged": len(days),
        "averages": {"calories": avg_cal, "protein": avg_protein},
        "best_day": {"date": best_day[0], "data": best_day[1]}
    }

def get_recent_entries(n: int = 5) -> list:
    """Get the most recent n entries."""
    today = date.today().isoformat()
    week_ago = (date.today() - timedelta(days=30)).isoformat()
    
    entries = query_entries(
        {"property": "Date", "date": {"on_or_after": week_ago}},
        [{"property": "Date", "direction": "descending"}]
    )
    
    result = []
    for e in entries[:n]:
        props = e.get("properties", {})
        
        def get_text(key):
            items = props.get(key, {}).get("rich_text", [])
            return items[0]["plain_text"] if items else ""
        
        def get_select(key):
            s = props.get(key, {}).get("select")
            return s["name"] if s else ""
        
        def get_title():
            items = props.get("Name", {}).get("title", [])
            return items[0]["plain_text"] if items else ""
        
        d = props.get("Date", {}).get("date", {})
        result.append({
            "id": e["id"],
            "name": get_title(),
            "date": d.get("start", "") if d else "",
            "time": get_text("Time"),
            "meal_type": get_select("Meal Type"),
            "food_items": get_text("Food Items"),
            "calories": props.get("Calories", {}).get("number") or 0,
            "protein": props.get("Protein", {}).get("number") or 0
        })
    
    return result

# ─── CLI entrypoint ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    cmd = sys.argv[1]
    
    if cmd == "lookup":
        query = " ".join(sys.argv[2:])
        result = lookup_nutrition(query)
        print(json.dumps(result, indent=2))
    
    elif cmd == "log":
        data = json.loads(sys.argv[2])
        food_text = data["food_text"]
        nutrition = data["nutrition"]
        meal_type = data.get("meal_type")
        source = data.get("source", "Text")
        confidence = data.get("confidence", "High")
        notes = data.get("notes", "")
        result = create_entry(food_text, nutrition, meal_type, source, confidence, notes)
        print(json.dumps(result, indent=2))
    
    elif cmd == "update":
        page_id = sys.argv[2]
        updates = json.loads(sys.argv[3])
        result = update_entry(page_id, updates)
        print(json.dumps(result, indent=2))
    
    elif cmd == "delete":
        page_id = sys.argv[2]
        result = delete_entry(page_id)
        print(json.dumps(result, indent=2))
    
    elif cmd == "daily":
        target = sys.argv[2] if len(sys.argv) > 2 else None
        result = get_daily_totals(target)
        print(json.dumps(result, indent=2))
    
    elif cmd == "weekly":
        result = get_weekly_summary()
        print(json.dumps(result, indent=2))
    
    elif cmd == "recent":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
        result = get_recent_entries(n)
        print(json.dumps(result, indent=2))
    
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)
