---
name: email-triage
description: Triage, classify, and prioritize Jake McKinney's Gmail inbox (jake@rspur.com) for The Real Estate Reset. Categorizes emails by type and urgency, surfaces action items, drafts replies to routine messages, and flags anything requiring Jake's attention. Use when Jake asks to check email, triage inbox, what emails need attention, any urgent emails, or wants a quick inbox summary. Triggers on: check email, triage inbox, email summary, what's in my inbox, urgent emails, email rundown, any important emails.
---

# Email Triage (#108)

Read Jake's inbox, classify what matters, and surface the signal. Jake decides what to act on — you do the sorting.

## Triage Categories

| Category | Action |
|---|---|
| 🔴 URGENT | Client, prospect, or deal-critical. Flag immediately. |
| 🟡 RESPOND | Needs a reply but not today-urgent. Draft if straightforward. |
| 📋 FYI | Informational. Summarize, no action needed. |
| 🗑️ SKIP | Newsletters, promos, spam. Note count only. |

## Execution

### Step 1: Pull Inbox
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail ls "in:inbox is:unread" --limit 20 --no-input
```
Pull up to 20 unread. If >20, note overflow count.

### Step 2: Read Each Email
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail read <message-id> --no-input
```
Read subject, sender, and body (first 300 chars usually enough to classify).

### Step 3: Classify Using RE Business Rules

**URGENT triggers** (any one = flag red):
- Sender is a known client or active prospect (check GHL if needed)
- Contains: "contract", "closing", "offer", "escrow", "sign", "emergency", "lawsuit", "past due"
- Reply-by deadline in subject or body
- From jake@rspur.com internal team (Kim, Gelian, Ren)

**RESPOND triggers**:
- Question from a warm lead or referral
- Service provider needing scheduling confirmation
- Follow-up from a previous conversation thread

**FYI triggers**:
- Platform notifications (GHL, ClickUp, Beehiiv)
- Bank/financial statements
- News roundups from trusted RE sources

**SKIP triggers**:
- Marketing emails, cold outreach to Jake, LinkedIn notifications, promo codes

### Step 4: Output Format

```
📬 EMAIL TRIAGE — [Date]
[X] unread emails | [Y] need attention

🔴 URGENT ([count])
• From: [Sender] | Re: [Subject]
  → [1-line summary of what they need]
  → [Suggested action: reply / call / review attachment]

🟡 RESPOND ([count])
• From: [Sender] | Re: [Subject]
  → [What they're asking]
  → Draft ready? [Yes/No — if yes, see below]

📋 FYI ([count])
• [Platform]: [Summary in <10 words]
• ...

🗑️ SKIPPED: [X] newsletters/promos
```

### Step 5: Auto-Archive 🗑️ SKIP (Default: Yes)
When Jake says "triage my email" or "check my inbox", **automatically archive all 🗑️ SKIP emails after classification.**

**Archive command:**
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail modify <message_id> --remove-label "INBOX" --no-input
```

**Batch archive all skipped:**
```bash
for id in <message_id_1> <message_id_2> ...; do
  GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail modify "$id" --remove-label "INBOX" --no-input
done
```

**Rules:**
- Archive only after showing Jake what was classified as SKIP
- Never archive 🔴 or 🟡 — those stay in inbox until handled
- Report count: "Archived [X] noise emails"

### Step 6: Draft Routine Replies (Optional)
If Jake says "draft replies too" or the reply is clearly routine:
- Use `gog gmail drafts create` with `--body-html` flag
- Show draft in chat before confirming it's saved
- **NEVER send from jake@rspur.com without Jake approval**

## Delivery Rules

- **Telegram format**: No markdown tables in chat output — use bullets
- **Flag clients above all else**: When in doubt, surface it
- **Draft saves go to Gmail Drafts** — not workspace files
- **If inbox is empty**: Reply "Inbox clear. Nothing needs attention."
- **Rate limit**: If >50 unread, process the 20 most recent and note the backlog

## RE Business Context (Priority Rules)

Know these sender types and bump them to URGENT automatically:
- Referral partners, title companies, RE attorneys
- Any GHL pipeline contact in Discovery, Proposal, or Contract stage
- Beehiiv subscriber complaints or unsubscribes (reputational risk)
- Zoom/calendar cancellations on same-day events
