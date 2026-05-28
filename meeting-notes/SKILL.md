# Skill: Meeting Notes → Action Items (#114)

## Description
Takes raw meeting notes, a transcript, or a brain dump and converts it into a clean, structured summary with clear action items, owners, and deadlines. Integrates with Granola and Zoom transcripts. Outputs directly to Notion.

## When to Use
- After any meeting where Jake needs to capture next steps
- Processing a Granola or Zoom transcript into structured notes
- Converting a voice note or brain dump into organized tasks
- Before following up with meeting attendees
- Building a meeting record for a client project

## Inputs
- Meeting notes (raw text, bullet dump, or voice transcript)
- Or: Granola meeting ID / Zoom recording ID for auto-pull
- Optional: meeting context (who was there, what kind of meeting)
- Optional: target Notion database to push tasks into

## Outputs
- Clean meeting summary (3-5 bullets, executive-level)
- Action items with: task, owner, deadline
- Decisions made (distinct from action items)
- Open questions / parking lot
- Follow-up email draft (optional)
- Notion page + ClickUp tasks (if destination provided)

## How It Works

### Step 1 — Get the Raw Content
Options:
1. Jake pastes notes or transcript directly
2. Pull from Granola: `POST /v2/get-documents` → get `last_viewed_panel.content` for AI summary
3. Pull from Zoom: use Zoom API to fetch VTT transcript from recording

### Step 2 — Extract Structure
Parse for:
- **Decisions**: "We decided to...", "Jake confirmed...", "Agreed that..."
- **Action items**: Any task assigned to a person with any deadline (explicit or implied)
- **Key discussion points**: Main topics covered, not every word
- **Open questions**: Anything unresolved or "we'll figure out later"

### Step 3 — Format Output

```
MEETING SUMMARY — [Date]
Attendees: [Names]
Meeting type: [Client call / Team sync / Strategy / Other]

KEY DECISIONS:
- [Decision 1]
- [Decision 2]

ACTION ITEMS:
| Task | Owner | Due | Priority |
|------|-------|-----|----------|
| [Task] | [Person] | [Date] | 🔴/🟡/🟢 |

OPEN QUESTIONS:
- [Question] → [Who resolves it / when]

SUMMARY:
[3-5 bullet summary of what mattered]
```

### Step 4 — Push to Notion (if requested)
- Create a Meeting Notes page under the relevant project or client folder
- Push action items to ClickUp or Marcus Task Board with proper owners/deadlines
- Reference the meeting record in `mind/logs/YYYY-MM-DD.md`

## Example Prompts
- "Turn these meeting notes into action items." [paste notes]
- "Process my last Granola meeting into a structured summary."
- "I just got off a call with a client — here's what we discussed: [dump]. What are my next steps?"
- "Clean up this Zoom transcript and pull out the to-dos."
- "Summarize this call and draft a follow-up email."

## Integrations
- **Granola**: `scripts/granola-sync.py` — auto-fetches latest meetings
- **Zoom**: `scripts/zoom-to-drive.py` — pulls VTT transcripts
- **Notion**: Meeting Intelligence database (32f4c2ea-4c67-81bc-8951-db8471488930)
- **ClickUp**: Push tasks via API (token in TOOLS.md)

## Rules
- Action items must have an owner. If unclear, assign to Jake by default and flag it.
- Decisions are permanent records — don't merge them into action items.
- If the transcript is a client call, this is in **Client Mode** — format professionally and queue for Jake review before sharing.
- Keep summaries scannable. If someone can't get the gist in 60 seconds, it's too long.
