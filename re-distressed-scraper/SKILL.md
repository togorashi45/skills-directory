# Skill: Daily Distressed Property Scraper (#2)
**ID:** distressed-property-scraper  
**Category:** Lead Gen  
**Description:** Automatically scrape and aggregate distressed property listings daily from multiple sources (Zillow pre-foreclosures, county records, tax delinquency lists, FSBO sites). Delivers fresh leads every morning.

---

## When to Use
Trigger on: "find distressed properties", "scrape leads today", "pull pre-foreclosures", "distressed property list", "daily lead pull", "run the scraper"

---

## What This Skill Does
1. Scrapes configured sources for new distressed listings (pre-foreclosure, REO, tax lien, vacant)
2. Deduplicates against previous runs (no repeat leads)
3. Scores each lead by distress level (equity, days delinquent, vacancy signals)
4. Delivers morning summary to Telegram + saves to Notion/ClickUp
5. Schedules via cron at 7 AM daily

---

## Data Sources
| Source | Type | Method |
|--------|------|--------|
| Zillow | Pre-foreclosure, FSBO | web_fetch / Firecrawl |
| Redfin | Price cuts, days on market | web_fetch |
| PropStream API | Tax delinquency, liens | API |
| County Recorder | Lis Pendens, NOD | web scrape |
| ListSource / ATTOM | Absentee owners, vacants | API |
| Craigslist | FSBO, "motivated seller" | web_fetch |

---

## Workflow

```
7 AM CRON TRIGGER
  ↓
SCRAPE SOURCES: Run each source in parallel
  ↓
NORMALIZE: Standardize address, owner, price, distress type
  ↓
DEDUPLICATE: Compare against leads_seen.json
  ↓
SCORE: Equity %, days delinquent, vacancy signals → score 1-100
  ↓
FILTER: Score > 60 → "Hot Leads", Score 40-60 → "Warm Leads"
  ↓
SAVE: Append to Notion Lead Gen DB + local leads_YYYY-MM-DD.csv
  ↓
NOTIFY: Telegram summary "🏚️ 14 new distressed leads today — 3 hot"
```

---

## Lead Scoring Model
```
Equity % (>40%):     +30 points
Tax delinquent:      +25 points
Vacant/abandoned:    +20 points
Absentee owner:      +15 points
Price reduction:     +10 points
Days on market >90:  +10 points
Lis Pendens filed:   +30 points
```

---

## Cron Setup
```json
{
  "schedule": {"kind": "cron", "expr": "0 7 * * *", "tz": "America/Denver"},
  "payload": {"kind": "agentTurn", "message": "Run distressed property scraper for today. Pull leads, score, save to Notion, send Telegram summary."}
}
```

---

## Output Format
```
🏚️ Daily Distressed Lead Report — March 20, 2026
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔴 HOT (score 70+): 3 leads
  • 4521 Cedar Ln, Denver — Tax delinquent 18mo, 45% equity, vacant
  • 891 Park St, Aurora — Lis Pendens filed, absentee owner
  • 2234 Elm Ave, Lakewood — Price cut 3x, 120 DOM, FSBO

🟡 WARM (score 40-69): 11 leads
  [list continues...]

Total new leads: 14 | Skipped (seen): 47
```

---

## Scripts
- `scripts/distressed_scraper.py` — Main scraper orchestrator
- `scripts/lead_scorer.py` — Scoring engine
- `data/leads_seen.json` — Deduplication registry

---

## Notes
- Firecrawl API key in env: `$FIRECRAWL_API_KEY`
- Respect robots.txt and scraping delays
- PropStream/ATTOM require paid API access (credentials in TOOLS.md when available)
- Store raw scrapes in `data/raw/` for audit trail
