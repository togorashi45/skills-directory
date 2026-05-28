# AI Audit Scope of Work — Branded SOW

**Skill:** `ai-audit-scope-of-work`
**Version:** 2.0.0
**Author:** Marcus (RE Reset AI Operations)

## Purpose

Transform a Zoom AI Audit transcript into a professional, branded HTML Scope of Work that closes deals. Uses a structured template engine — content is separated from design for reliability.

---

## What This Skill Does

After Jake completes an AI Audit call with a prospect, this skill:

1. **Gets prospect email from Calendly** — search Gmail for the Calendly notification. NEVER ask Jake.
2. **Researches the prospect** — Google, LinkedIn, company website. MANDATORY.
3. **Analyzes the full transcript** — extracts business profile, bottlenecks, tech stack, team, goals.
4. **Maps problems to solutions** from RE Reset's service catalog (215+ skills, 30+ server modules).
5. **Generates structured content JSON** — all text data as key/value pairs.
6. **Renders HTML** — uses `render.py` with `structure.html` + `design.css` template engine.
7. **Validates** — no unreplaced `{{placeholders}}`, no source name leakage (Jeremiah/Suffolk/etc.).
8. **Deploys to Netlify** — HTML on Netlify is the deliverable.
9. **Creates Notion prospect record** + GHL contact/opportunity.
10. **Drafts Gmail follow-up** (DO NOT SEND).
11. **Saves to memory** — `memory/YYYY-MM-DD.md` with full profile, deal terms, links.
12. **Sends Telegram summary** to Jake.

---

## File Structure

```
skills/int-ai-audit-sow/
├── SKILL.md          # This file — instructions and workflow
├── structure.html    # HTML skeleton with {{placeholders}}
├── design.css        # All CSS/visual styling (separated from content)
├── render.py         # Template renderer + validator + Netlify deployer
├── test_content.json # Sample content for testing (Travis Wilcox data)
├── test_content.html # Rendered output (used for debugging)
└── templates/        # Reserved for future variations
```

---

## How It Works

### Step 1: Extract Content from Transcript

Parse the Zoom transcript to extract:
```python
content = {
    "client_name": "Prospect Name",
    "company_name": "Company Name",
    "hero_summary": "One-paragraph executive summary from transcript.",
    "exec_summary": "What RE Reset will build for them.",
    "profile_*": "Business profile card values.",
    "bn_1_name": "Bottleneck 1 name (from transcript pain points).",
    "bn_1_desc": "Bottleneck 1 description.",
    "bn_1_badge": "🔴 High Impact" | "🟡 Medium Impact" | "🟢 Medium",
    "dl_1_name": "Deliverable 1 name (mapped from bottleneck to service).",
    "dl_1_desc": "Deliverable 1 description.",
    # ... 8 deliverables, 6 bottlenecks
    "invest_deposit": "5,000",
    "invest_balance": "5,000",
}
```

### Step 2: Map Bottlenecks → Deliverables

| Transcript Pain Point | RE Reset Solution | Deliverable |
|---|---|---|
| "Spending hours on comps" | MLS intelligence layer | MLS Comp Engine + Lead Filter |
| "TC is a bottleneck" | Email parser + OCR | TC Automation Agent |
| "Leads go cold" | Auto-follow-up sequences | EzTexting CRM Integration |
| "No content creation" | AI content pipeline | Content Generation Pipeline |

### Step 3: Render and Validate

```bash
python3 skills/int-ai-audit-sow/render.py content.json --deploy
```

The renderer:
1. Loads `structure.html` and `design.css`
2. Replaces all `{{placeholders}}` with content values
3. Validates: no unreplaced `{{}}` tags, no forbidden names, all sections present
4. Deploys to Netlify (uses 1Password token)
5. Returns the live URL

### Step 4: Validate Checklist

Before sending to prospect:
- [ ] No `{{unreplaced}}` placeholders in output
- [ ] No source name leakage (Jeremiah, Suffolk, Daley, Sow)
- [ ] Client name appears in hero, footer, and title
- [ ] All 6 bottlenecks filled with prospect-specific text
- [ ] All 8 deliverables mapped to their pain points
- [ ] Investment section matches agreed terms ($5K/$5K/$1K-mo default)
- [ ] Netlify URL loads and looks correct

---

## Commands

```
Generate SOW from this transcript: [paste full transcript]
Generate SOW for [Company Name]
Update SOW for [Company Name] — change [X to Y]
Show me the SOW for [Company Name]
```

---

## Default Investment Terms

| Item | Value |
|---|---|
| Total Engagement | $10,000 |
| Payment 1 — Deposit | $5,000 (due before work begins) |
| Payment 2 — Delivery | $5,000 (due end of Month 2) |
| Ongoing Support | $1,000/month (optional, cancel anytime) |
| Structure | 8 deliverables over 8 weeks (1 per week) |
| Week 2 | Always marked ⭐ Most Important (primary revenue driver) |

---

## Testing

To test the skill with sample data:

```bash
cd skills/int-ai-audit-sow
python3 render.py test_content.json --deploy
```

This renders and deploys the Travis Wilcox test content. Verify at the returned Netlify URL.

---

## Prerequisites

- **Zoom API** — for automatic transcript retrieval (OR manual paste)
- **Claude API** or **GLM-5.1** — for transcript analysis
- **Google Drive** (`gog` CLI, `jake@rspur.com`) — saves PDFs, exports
- **Notion API** — logs proposals in Proposals database
- **Netlify API** — token in 1Password (`Netlify Jake API`) — deployment
- **Stripe account** — Jake configures `{{STRIPE_LINK}}` before sending
- **GHL API** — creates contact + opportunity

---

## Troubleshooting

### "Unreplaced placeholders" error
A content key is missing from the JSON. Check that all `{{placeholder_x}}` values in `structure.html` have corresponding keys in the content JSON.

### "FORBIDDEN name found" error
Source name leakage — likely copied text from a previous SOW. Run a find/replace across all content values to remove Jeremiah/Suffolk/etc. references.

### "Missing required section" error
The `structure.html` template is corrupted. Compare against the known-good version in git.

### Netlify deploy fails
Check 1Password connectivity: `source ~/.zshrc && op item get "Netlify Jake API" --vault Openclaw --fields credential`

---

## Version History

### v2.0.0 (2026-04-07)
- Separated design (`design.css`) from structure (`structure.html`)
- Added Jinja2-style `{{placeholder}}` template engine
- Added `render.py` with validation (no placeholders, no source leaks)
- Replaced fragile find-and-replace with structured JSON content
- Added `test_content.json` for reliable testing

### v1.0.0 (2026-03-XX)
- Initial version with monolithic `template.html`
- Find-and-replace content substitution (fragile, error-prone)
