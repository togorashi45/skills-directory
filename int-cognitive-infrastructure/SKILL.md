---
name: cognitive-infrastructure
description: Implement an improved persistent memory system for OpenClaw workspaces using /mind files, mode-based session booting, structured logs, decision tracking, error prevention, and periodic consolidation. Use when users want stronger long-term context continuity, less repeated backtracking, and safer memory hygiene without external services or account setup.
---

# Cognitive Infrastructure (OpenClaw)

Implement a durable, low-friction memory operating system inside the local workspace.

## Create required structure

Ensure this tree exists at workspace root:

- `mind/`
- `mind/logs/`
- `mind/logs/archive/`
- `mind/PROFILE.md`
- `mind/PROJECTS.md`
- `mind/DECISIONS.md`
- `mind/ERRORS.md`
- `mind/STATE.md`

If missing, create files from `references/templates.md`.

## Choose boot mode at session start

Pick the lightest mode that still preserves quality:

1. **Fast boot (default)**
   - Read: `PROFILE.md`, `STATE.md`, today log
   - Use for routine sessions and short tasks

2. **Full boot**
   - Read: `PROFILE.md`, `PROJECTS.md`, `DECISIONS.md`, `ERRORS.md`, `STATE.md`, today log
   - Use for strategy work, complex planning, or project transitions

3. **Recovery boot**
   - Read full boot set + previous day log + latest 3 error entries
   - Use after confusion, contradiction, repeated mistakes, or context drift

If in shared/group contexts, avoid loading or exposing private details unrelated to the current request.

## Log in structured daily entries

Write to `mind/logs/YYYY-MM-DD.md` continuously.

Each entry should include:

- Time (`HH:MM`)
- Topic
- Event summary
- Decision ID (if any)
- Task/project impact
- Friction/risk
- Open loop
- Classification: `public | private | restricted`

Keep entries factual, short, and append-only.

## Maintain core memory files

## PROFILE.md

Store stable identity and behavior signals:

- communication style
- technical level
- goals
- constraints
- risk posture
- non-negotiables

Promote only repeated patterns (>=3 observations).

## PROJECTS.md

Track active and archived initiatives with fields:

- project ID (`PRJ-###`)
- objective
- stage/status (`active | blocked | waiting | done`)
- priority (`P0..P3`)
- constraints
- key decisions linked by ID
- next action
- review date

## DECISIONS.md

Record high-signal decisions with IDs (`DEC-YYYY-###`):

- decision
- alternatives
- rationale
- trade-offs
- owner
- date
- supersedes/superseded-by link (for contradiction handling)

Never silently overwrite old decisions; mark superseded relationships.

## ERRORS.md

Log anti-repeat intelligence:

- error title
- what happened
- root cause
- corrected pattern
- prevention rule
- verification check
- linked project/decision IDs

## STATE.md

Keep session handoff summary:

- current focus
- top 3 open loops
- immediate next action
- blockers
- last consolidation timestamp

Update at session end or after major context switches.

## Run consolidation every 3-5 days

Promote from logs into durable files:

- stable preferences -> `PROFILE.md`
- active threads -> `PROJECTS.md`
- durable choices -> `DECISIONS.md`
- repeat failure patterns -> `ERRORS.md`
- handoff snapshot -> `STATE.md`

Then archive old logs by month into `mind/logs/archive/YYYY-MM/`.
Do not delete source logs unless user explicitly requests retention cleanup.

## Apply operating rules

- If user says “remember this,” log immediately.
- If contradiction appears, create/update decision links (`supersedes`).
- If pattern repeats 3+ times, promote to `PROFILE.md`.
- If confusion appears, inspect today + yesterday logs before asking broad clarifying questions.
- If critical context is missing, record a logging gap in `ERRORS.md` and recover via recovery boot.

## Enforce privacy and security

- Never store API keys, passwords, tokens, secrets, or private credentials.
- Redact sensitive personal/financial/medical details unless explicitly necessary.
- Keep memory local; do not send externally unless user explicitly asks.
- In group contexts, default to summary-level output; avoid leaking private profile/project internals.
- Prefer additive edits over destructive rewrites.
- Timestamp corrections when fixing inaccurate memory entries.

## Validate quality weekly

Check these health indicators:

- open loops older than 7 days
- duplicate or conflicting decisions without supersede links
- recurring error types
- projects without next actions
- state file staleness (>3 days)

If any fail, run full consolidation and update prevention rules.
