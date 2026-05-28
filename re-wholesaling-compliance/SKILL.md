# Wholesaling Regulatory Monitor

Monthly automated scan of real estate wholesaling regulations across all 50 U.S. states. Detects new legislation, law changes, enforcement actions, and regulatory trends. Outputs a structured change report comparing this month to last month.

## Prerequisites

- Python 3.10+
- OpenClaw skill runtime
- The following API keys configured (see Configuration):
  - `LEGISCAN_API_KEY` — **must obtain** (free at legiscan.com/legiscan)
  - `FIRECRAWL_API_KEY` — for web scraping (already in env)
  - Brave Search API — already configured in TOOLS.md
  - Notion API — already configured
  - Google Drive via `gog` CLI — already configured

## Configuration

Set environment variables before running:

```bash
export LEGISCAN_API_KEY="your_key_here"    # Get free at legiscan.com/legiscan
export FIRECRAWL_API_KEY="your_key"        # Already in env on Mac Mini
```

Brave Search key is in TOOLS.md: `BSAAwGvzLgZb3c9NVfKuCCsGiRvgWnD`  
Notion key is in TOOLS.md: `[YOUR_NOTION_API_KEY]`

## Usage

### Cron Schedule (Automated)
Runs on the 1st of every month at 6:00 AM MST:
```
0 6 1 * * cd /Users/marcusaureliusmolt/.openclaw/workspace && python skills/wholesaling-regulatory-monitor/scripts/run_scan.py
```

### Manual Trigger
```bash
cd /Users/marcusaureliusmolt/.openclaw/workspace
python skills/wholesaling-regulatory-monitor/scripts/run_scan.py
```

Or via OpenClaw:
```
/wholesaling-regulatory-monitor scan
```

## Data Sources

### 1. LegiScan API
- **URL:** https://api.legiscan.com
- **Free tier:** 30,000 calls/month (we use ~450/month)
- **Search terms run monthly:**
  - `wholesale real estate`
  - `real estate assignment`
  - `equitable interest`
  - `contract assignment`
  - `predatory wholesaler`
  - `unlicensed real estate`

### 2. Web Scraping (Monthly)
| URL | Purpose |
|-----|---------|
| https://resimpli.com/blog/wholesaling-laws-and-regulations/ | State-by-state overview |
| https://www.realestateskills.com/blog/wholesaling-real-estate-legal | Legal status |
| https://leoninepublicaffairs.com/new-state-laws-for-real-estate-wholesaling-in-2025/ | New 2025+ laws |
| https://www.landbuyersalliance.com/real-estate-wholesaling-laws | State law summaries |
| https://realestatebees.com/statistics/is-wholesaling-real-estate-legal/ | Legality data |

### 3. Brave Search News
Queries with `freshness=month`:
- `"wholesaling real estate law 2026"`
- `"real estate assignment regulation"`
- `"wholesaling ban [state]"` (per red/yellow state)
- `"predatory wholesaler legislation"`

### 4. Reddit (via reddit-scrapper skill)
- r/WholesaleRealestate
- r/realestateinvesting
- r/Flipping

Keywords flagged: `law`, `legal`, `illegal`, `regulation`, `banned`, `license`, `disclosure`, `fine`, `cease and desist`

### 5. State RE Commission Websites
Advisory bulletins from top 20 states: IL, KY, SC, OK, AZ, NY, MD, OH, CT, ND, TN, TX, FL, GA, CO, NC, MI, PA, VA, WI

## Output Format

**File:** `Regulatory-Change-Report-YYYY-MM.md`  
**Destinations:**
- Notion SOPs database (new page)
- Google Drive → Clawd Output folder
- Telegram summary → Jake (5 bullets, key changes only)
- `data/state-table.json` → consumed by Market Analysis skill

### Report Template

```markdown
# Regulatory Change Report — [MONTH YEAR]

**Generated:** [Date]  
**Compared to:** [Previous Month]  
**States Scanned:** 50  
**Changes Detected:** [N]  

---

## 1. Executive Summary
[2-3 sentences covering most important changes this month]

## 2. New Bills Introduced
| State | Bill # | Title | Summary | Status | Impact |
|-------|--------|-------|---------|--------|--------|

## 3. Bills That Advanced
[Bills that moved: Introduced → Committee → Passed → Signed]

## 4. Laws That Took Effect This Month
[Legislation that officially became effective this month]

## 5. Enforcement Actions
[Reported fines, cease-and-desist, AG actions]

## 6. Zone Changes
| State | Previous Zone | New Zone | Reason | Effective Date |
|-------|--------------|---------|--------|----------------|

## 7. States to Watch
[States with 2+ new bills trending toward restriction]

## 8. 50-State Status Table
[Full table — see baseline below]

## 9. Recommendations
[Specific market add/avoid recommendations]
```

## Monthly Scan Workflow

1. **Load previous snapshot** from `data/snapshots/snapshot-YYYY-MM.json`
2. **Run LegiScan searches** — 6 terms across all 50 states
3. **Scrape 5 web sources** via Firecrawl
4. **Run Brave Search** — 5 news queries with monthly freshness filter
5. **Scan Reddit** via reddit-scrapper skill — flag keyword hits
6. **Scrape state RE commission** advisory pages (top 20 states)
7. **Aggregate all signals** into current month's state objects
8. **Run diff engine** — compare to previous snapshot, flag changes
9. **Generate report** using template above
10. **Save current snapshot** as `data/snapshots/snapshot-YYYY-MM.json`
11. **Update `data/state-table.json`** with current zone statuses
12. **Push to Notion** — create new page in SOPs database
13. **Upload to Drive** — Clawd Output folder via `gog`
14. **Send Telegram summary** to Jake with 5-bullet change summary

## File Structure

```
skills/wholesaling-regulatory-monitor/
├── SKILL.md                        ← This file
├── scripts/
│   ├── run_scan.py                 ← Main entrypoint
│   ├── legiscan_client.py          ← LegiScan API wrapper
│   ├── web_scraper.py              ← Firecrawl scraping
│   ├── reddit_scanner.py           ← Reddit scan integration
│   ├── brave_search.py             ← Brave Search news queries
│   ├── diff_engine.py              ← Snapshot comparison
│   └── report_generator.py        ← Report builder + delivery
├── data/
│   ├── state-table.json            ← Current 50-state status (live)
│   └── snapshots/                  ← Monthly snapshots for diff
│       └── snapshot-YYYY-MM.json
└── templates/
    └── report-template.md
```

## 50-State Baseline (as of March 2026)

### 🔴 RED ZONE — Avoid or Double Close Only

| State | Key Law | Summary |
|-------|---------|---------|
| Illinois | SB 1872 | License required for >1 deal/year |
| Kentucky | HB 62 | License required to market equitable interest |
| South Carolina | AG enforcement | Unlicensed wholesaling effectively banned |
| Oklahoma | Predatory RE Wholesaler Prohibition Act + SB 1075 | Active enforcement |
| Arizona | RE Dept enforcement | License required to market properties |
| New York | AG + RE law | Attorney-only closings, heavy enforcement |

### 🟡 YELLOW ZONE — Disclosure Required / Proceed with Caution

| State | Key Law | Summary | Effective |
|-------|---------|---------|-----------|
| Maryland | HB 124 / SB 160 | Written disclosure mandatory | Active |
| Ohio | SB 155 | Bold-faced disclosure + cancellation rights | Active |
| Connecticut | HB 7287 | Registration required | July 2026 |
| North Dakota | 2025 legislation | New disclosure regulation | 2025 |
| Tennessee | 2025 law | Rules clarified, disclosure required | 2025 |

### 🟢 GREEN ZONE — Legal, Minimal Restrictions

Texas, Florida, Georgia, Colorado, North Carolina, Michigan, Pennsylvania, Virginia, Wisconsin, Missouri, Kansas, Alabama, California, Arkansas, Indiana, Iowa, Louisiana, Maine, Massachusetts, Minnesota, Mississippi, Montana, Nebraska, Nevada, New Hampshire, New Jersey, New Mexico, Oregon, Rhode Island, Vermont, Washington, West Virginia, Wyoming, Alaska, Hawaii, Idaho, Delaware, Utah, South Dakota

*All remaining states are presumed Green pending first full scan.*

## Market Analysis Integration

This skill's output (`data/state-table.json`) is consumed by the Market Analysis skill as a regulatory filter layer:
- **RED states** → auto-filtered from market targets
- **YELLOW states** → disclosure warning added to market analysis
- **GREEN states** → no restriction flag

No manual updates required — filter refreshes every 1st of the month automatically.

---

*Skill maintained by Marcus | RE Reset AI Ops*  
*PRD: content/wholesaling-regulatory-monitor-prd.md*
