# Skill: Voice-to-Deal Summary (#110)

## Description
Transcribes a seller call or voice note and converts it into a structured deal summary with LPMAMA fields extracted, motivation score, and recommended next steps. Turns a 10-minute phone conversation into a clean deal record in 60 seconds.

## When to Use
- After a seller call — summarize before the details fade
- Processing a voice memo about a potential deal
- Reviewing a recorded call for key deal data
- Building a deal record to share with a buyer or partner
- Turning a conversation into a task/follow-up in CRM

## Inputs
- Audio file (MP3, WAV, M4A, MP4) — voice note or call recording
- Or: manually typed call notes / transcript
- Optional: property address (if not mentioned in recording)
- Optional: lead source

## Outputs
- Full transcript (via Whisper)
- LPMAMA field extraction (Location, Problem, Motivation, Asking price, Method, Appointment)
- Deal summary (5-7 bullets)
- Deal Score (0-100) using `deal-predictor` scoring logic
- Recommended strategy (wholesale / sub-to / creative / hold)
- Next action with specific step
- GHL contact note (ready to paste)
- Optional: full deal sheet

## LPMAMA Framework

| Field | What to Extract |
|-------|----------------|
| **L — Location** | Property address, city, area |
| **P — Problem** | What's their situation? Why do they need to sell? |
| **M — Motivation** | What happens if they don't sell? How urgent? |
| **A — Asking Price** | What do they want? What have they heard it's worth? |
| **M — Method** | Cash only? Open to seller finance, sub-to, lease? |
| **A — Appointment** | Did we book next steps? When are they available? |

## How It Works

### Step 1 — Transcribe
- Audio input: use Whisper API (see `openai-whisper-api` skill) to transcribe
- Text input: skip to Step 2

### Step 2 — Extract LPMAMA
Scan the transcript for each LPMAMA field. If a field wasn't discussed, mark as "Not covered — follow up."

### Step 3 — Score and Recommend
Apply `deal-predictor` scoring logic based on extracted data.

### Step 4 — Output the Deal Record

```
DEAL SUMMARY — [Property Address or "Unknown"]
Lead Source: [Source] | Date: [Date]
Call Duration: [X min] | Participants: Jake + [Seller Name]

LPMAMA BREAKDOWN:
Location: [Address and any neighborhood notes]
Problem: [Seller's stated situation]
Motivation: [Urgency level and drivers]
Asking Price: [What they said / what they expect]
Method: [Openness to terms — cash only, sub-to, creative]
Appointment: [Next step agreed / not yet set]

DEAL SCORE: [X]/100 — [Tier]

KEY TAKEAWAYS:
- [Insight 1]
- [Insight 2]
- [Insight 3]

RECOMMENDED STRATEGY: [Wholesale / Sub-To / Creative / Hold]

NEXT ACTION:
→ [Specific step with timeline]

CRM NOTE (ready to paste into GHL):
"[Date] — Called [Seller]. [2-3 sentence summary]. [Motivation level]. [Next step]."
```

## Example Prompts
- "Transcribe this call and pull the deal info." [attach audio]
- "I just got off a call — here are my notes: [paste]. Turn this into a deal record."
- "Process this voice memo and tell me if it's worth pursuing." [attach M4A]
- "Extract the LPMAMA from this transcript and score the lead."
- "Build a deal sheet from this seller conversation."

## Integrations
- **Transcription**: `openai-whisper-api` skill (Whisper-1 model, OpenAI API)
- **Scoring**: Apply `deal-predictor` logic inline
- **CRM**: Paste output note into GHL contact record
- **Granola**: If call was recorded through a meeting tool, use `scripts/granola-sync.py`

## Rules
- Never share a transcript or deal summary externally without Jake's review
- If seller mentioned sensitive personal info (medical, financial), keep it in the deal record — don't summarize it publicly
- Flag any legal concerns (mention of bankruptcy, active foreclosure, disputed title) at the top of the output
- LPMAMA fields that weren't covered are just as important to flag as ones that were — they're the gaps in the conversation

## Notes
- Pairs with `lead-orchestrator` for post-call follow-up sequencing
- Pairs with `deal-predictor` for deeper scoring
- Pairs with `re-auto-offer` to generate an offer from the deal data
- Great for training new callers — compare their call notes to the extracted LPMAMA
