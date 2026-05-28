---
name: content-ideation
description: "Monthly content ideation for newsletters, Facebook posts, and LinkedIn posts. Use when brainstorming content topics, planning monthly content, finding ideas for posts or newsletter issues, or batching content ideas. Triggers on: brainstorm content ideas, what should I write about, plan next month's content, ideate topics, find newsletter ideas, LinkedIn post ideas, Facebook post ideas."
---

# Content Ideation Skill

Generate a month's worth of content ideas by mining 4 key sources systematically.

## Content Context

**Three primary formats:**
1. **Newsletter:** Longer-form deep dives into strategies, frameworks, or tactics
2. **LinkedIn posts:** Shorter, punchier takes — standalone insights or teasers driving to newsletter
3. **Facebook posts:** Shorter punchier takes — standalone insights or teasers driving to newsletter

**Ideal topics:** Strategies and tactics being actively executed — not theoretical advice.

**Cross-pollination:** Many ideas work across formats. A LinkedIn post introduces a concept; the newsletter goes deeper. Or a newsletter topic breaks into multiple social posts.

---

## Process Overview

1. Ask clarifying questions ONE AT A TIME (never dump a list)
2. Mine each source for 5-10 ideas
3. Present ideas with rationale, have the user flag favorites
4. Compile master list with Ready/Later status and suggested format
5. Confirm final ideas for the month

---

## Source Mining

### Source 1: Journal / Daily Notes

**For Jake:** Check `memory/` daily files and `MEMORY.md` for recent work, reflections, and recurring themes.

**What to look for:**
- Daily reflections on work completed
- Recurring themes across multiple days
- Specific tactics or systems mentioned
- Anything that reads as "could write about this"

**Also check:** Google Drive for any journal/notes docs. Use `gog drive search` if needed.

**Extract:** 5-10 ideas with brief rationale for each

### Source 2: To-Do List / Task Manager

**For Jake:** Check ClickUp (RSPUR workspace, team_id: 8461113) for active tasks and projects.

**API:** `GET https://api.clickup.com/api/v2/team/8461113/task?assignees[]=10618497`
**Auth:** Token from TOOLS.md

**What to look for:**
- "Big rocks" and recurring weekly tasks
- Tasks organized by category or project
- Tasks that represent teachable processes

**Extract:** 5-10 ideas, noting which category each comes from

### Source 3: Past Social Content

**What to look for:**
- Ask Jake to share recent LinkedIn/Facebook posts or point to where they live
- High-engagement posts (filter out giveaway posts — inflated metrics)
- Filter for organic performers: replies < 500 AND replies < reactions
- Topics that resonated and could be expanded or revisited

**Extract:** 5-10 ideas based on top-performing organic content

### Source 4: Sales or Client Conversations

**What to look for:**
- Check Gmail for recent client/prospect threads: `gog gmail search "newer_than:30d"`
- Common questions that keep coming up
- Objections that appear repeatedly
- Problems people describe in their own words
- Frameworks Jake finds himself explaining often (GPS, CASE Method, etc.)

**Extract:** 5-10 ideas based on patterns across conversations

---

## Presenting Ideas

For each source, present ideas in a simple format:

| # | Idea | Rationale |
|---|------|-----------|
| 1 | [Topic] | [Why it would resonate / what makes it teachable] |

After presenting each batch, ask the user to flag their favorites.

---

## Master Flagged Ideas Table

After all sources are mined, compile flagged ideas:

| Idea | Source | Format | Status | Notes |
|------|--------|--------|--------|-------|
| [Topic] | [Journal/ClickUp/etc.] | NL / LI / FB / Both | Ready / Later | [Any context] |

**Format options:**
- **NL:** Best as newsletter (needs depth)
- **LI:** Best as LinkedIn post (punchy, standalone)
- **FB:** Best as Facebook post (punchy, standalone)
- **Both:** Works across formats — newsletter for depth, social for teaser

**Status definitions:**
- **Ready:** Good to create soon
- **Later:** Interesting but needs more development or timing isn't right

---

## Selection Heuristics

When evaluating ideas, prioritize:
1. **Currently executing:** Is Jake actively doing this in his business right now?
2. **Proven results:** Are there real examples or outcomes to share?
3. **Audience resonance:** Did this topic perform on social or come up in sales conversations?
4. **Teachable:** Can it be broken into clear steps or a framework?
5. **Timely:** Is there a reason this matters right now?

---

## Output

Confirm final ideas for the upcoming month, organized by format:

**Newsletter ideas:**
- Topic name + one-sentence hook + source(s) + notes for outlining

**LinkedIn ideas:**
- Topic name + core insight or angle + source(s) + notes

**Facebook ideas:**
- Topic name + core insight or angle + source(s) + notes

---

## Standing Rule: Content Library Sync
After every content ideation session or any time content is created:
1. Save files locally to `content/`
2. Upload to Drive → Content Library Directory (folder ID: `1QHRFOHQh81j1--frMyTEwjwPTEsR-VyI`)
3. Update `content/CONTENT-LIBRARY.md` with new entries
4. Re-upload CONTENT-LIBRARY.md to Drive (Doc ID: `1ugHD_IM5pw3o7T8AcpFZgxhFElgDjXkA-ONBHe6iCeQ`)

See TOOLS.md for full upload instructions.

## Jake's Content Context

- **Business:** The Real Estate Reset — coaching/education for RE operators
- **Core Doctrine:** 44 concepts across 12 sections (GPS, CASE Method, ARMOR, Barbell Strategy, etc.)
- **Newsletter:** ~300 subs, targeting growth to 1K then 5K
- **Audience:** RE operators who've outgrown hustle mode, need systems and decision frameworks
- **Voice:** Practical, no-BS, grounded in real execution — not guru-speak
