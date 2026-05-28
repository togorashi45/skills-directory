---
name: upwork-applicant-review
description: Pull all applicants from a Upwork job posting, score and rank them with AI, and export to Google Sheets. Use when Jake posts a job on Upwork and wants to review + rank applicants. Triggers on: review upwork applicants, rank upwork proposals, who applied on Upwork, process Upwork candidates.
---

# Upwork Applicant Review — SOP

## Overview
Upwork blocks automated scrapers and Playwright-based login. The only reliable method is **browser control via the OpenClaw browser tool** (CDP-based, uses Jake's existing logged-in Chrome session). This skill documents the exact repeatable workflow.

## Prerequisites
- Jake must have Chrome open and be logged into Upwork at upwork.com
- Need the job posting URL or job ID (format: `~022035964562123780338`)
- OpenRouter API key in TOOLS.md for AI scoring
- GOG CLI configured for jake@rspur.com (for Drive upload)

## Step 1 — Connect to Browser

```
browser action=status
```

If not running, browser action=start will launch it. Verify `cdpReady: true`.

## Step 2 — Navigate to Proposals Page

```
browser action=navigate url=https://www.upwork.com/ab/applicants/[JOB_ID]/applicants targetId=[targetId]
```

Replace `[JOB_ID]` with the numeric ID from the job URL (e.g. `2035964562123780338`).

Take a screenshot to confirm the proposals page loaded.

## Step 3 — Extract All Applicants via JavaScript

Use `browser action=act` with `kind=evaluate` to extract all visible applicant data from the DOM in one shot:

```javascript
() => {
  const rows = document.querySelectorAll('tr');
  const data = [];
  rows.forEach(row => {
    const cells = row.querySelectorAll('td');
    if(cells.length >= 3) {
      data.push(Array.from(cells).map(c => c.innerText.trim().substring(0,400)));
    }
  });
  return JSON.stringify(data.slice(0,50));
}
```

Each row contains 4 cells:
- **Cell 0:** Name, location, title, response time
- **Cell 1:** JSS %, completed jobs, total hours, total earnings
- **Cell 2:** Skills list
- **Cell 3:** Rate + cover letter text

## Step 4 — Load More Applicants

Upwork paginates with a "Show more" button. Click it and re-run the JS extraction, filtering out already-captured names:

```
browser action=act request={"kind": "click", "selector": "button:has-text('Show more')"}
```

Repeat until "Show more" button disappears or you have all applicants (check total count at top of page).

## Step 5 — Parse & Structure the Data

For each row, extract:

```python
{
  "name": str,           # e.g. "Christa D."
  "title": str,          # headline
  "rate": float,         # hourly rate in $
  "jss": int or None,    # job success score (0-100), None if no history
  "jobs": int,           # completed jobs count
  "earnings": str,       # e.g. "$300K+", "$7K+", "$0"
  "skills": str,         # comma-separated skill list
  "cover": str,          # cover letter text (first 400 chars)
  "country": str         # location
}
```

## Step 6 — Score Each Applicant (0-100)

Run `rank_applicants.py` or apply this scoring rubric:

### Scoring Rubric

| Category | Max | Criteria |
|---|---|---|
| **Job Success Score** | 25 | 100% = 25pts, 90-99% = 18pts, 80-89% = 12pts, No history = 5pts |
| **Earnings History** | 20 | $1M+ = 20, $200K+ = 18, $100K+ = 16, $30K+ = 12, $7K+ = 8, $200+ = 3 |
| **Rate Fit** | 15 | $30-60/hr = 15, <$30 = 10, $60-80 = 8, >$80 = 3 |
| **Skills Match** | 20 | 2pts each: Python, Claude, OpenClaw, FastAPI, n8n, Make.com, GoHighLevel, Real Estate, LangChain, OpenAI, Docker, Linux, Bash, VPS, Playwright |
| **Cover Letter Quality** | 20 | AI-scored via OpenRouter (claude-3.5-haiku) |

**Cover letter scoring prompt:**
> "Score 0-20 for a RE AI consulting firm hiring a backend/AI implementer. Award points for: OpenClaw/Claude experience, real deployed systems (not slides), real estate knowledge, Python/VPS skills, client-facing ability, evidence they actually read the job post. Return ONLY a number."

### Key Disqualifiers (automatic low score)
- Generic cover letter with `[Client Name]` placeholder left in → max 5/20 on cover
- Rate > $100/hr with no compelling reason → max 3/15 on rate
- Zero Upwork history AND cover letter is generic → flag for manual review

## Step 7 — Export to Google Sheets

Save as CSV then upload to Drive:

```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com \
gog drive upload applicants_ranked.csv \
  --parent 1EPakHgKl7eOlInEZN0kLeD2Y-WI5lQSb \
  --name "Upwork Applicants - [JOB TITLE] - Ranked" \
  --convert --no-input
```

The `--convert` flag turns it into a Google Sheet automatically.

### Column Order for the Sheet
`Rank | Name | Title | Rate | JSS | Jobs | Earnings | Score | Key Strengths | Cover Letter Snippet`

## Step 8 — Present Results to Jake

**Draft message format:**

> "All [N] applicants ranked. **Top 5:**
> 1. [Name] — [Score]/100 — $[rate]/hr — [1 sentence why]
> 2. ...
>
> Full sheet: [Drive link]"

**Do NOT send the sheet link automatically** — share it in the draft message for Jake to review.

---

## Complete Scripts

### `/Users/marcusaureliusmolt/Projects/upwork-ranker/`
- `scrape_upwork.py` — Playwright browser scraper (use only if browser control unavailable)
- `rank_applicants.py` — Scores applicants using rubric + OpenRouter
- `export_to_sheets.py` — Uploads CSV to Drive as Google Sheet
- `run_all.sh` — Runs all three in sequence

### Environment Variables Needed
```bash
UPWORK_EMAIL=jake@rspur.com
UPWORK_PASSWORD=Aeneas#45
UPWORK_JOB_URL=https://www.upwork.com/jobs/~022035964562123780338
```

---

## Lessons Learned (from 3/26/2026 run)

1. **Playwright login fails** — Upwork detects automated browsers and shows hidden password fields or CAPTCHAs. Don't waste time on Playwright login.

2. **Browser control works** — If Jake's Chrome is open and logged in, CDP-based control navigates Upwork perfectly with no bot detection.

3. **JS DOM extraction is fastest** — One `evaluate` call gets all visible data at once. Much faster than clicking each card.

4. **"Show more" button loads 14-15 at a time** — 36 applicants required ~3 passes of "Show more" clicks.

5. **Cell 3 = rate + full cover letter** — Parse with regex: `r'\$(\d+\.?\d*)/hr'` for rate, everything after "Cover letter -" for the letter.

6. **OpenRouter claude-3.5-haiku** is fast and cheap for batch cover letter scoring (~$0.001/applicant).

7. **Re-upload to Drive** after scoring to replace the initial sheet with ranked version.

---

## Scoring Notes for RE Reset Hiring

**What to prioritize for Jake's use case:**
- OpenClaw/Claude experience = huge green flag (they know the exact stack)
- Real RE experience = differentiation
- Ships live products (not just "built systems") = credibility
- US-based + client-facing = required for on-site client calls
- Can explain tech to non-technical RE operators = critical

**Red flags:**
- Generic cover letter (didn't read the post)
- Rate > $80/hr with no RE-specific experience
- Only experience in enterprise/big company contexts (won't fit scrappy consulting model)
- Wants to "partner" or pitch their own company (Dan Z. pattern)
