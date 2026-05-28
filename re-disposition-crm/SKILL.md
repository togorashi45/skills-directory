# Disposition CRM Updater — SKILL.md

## Description
Log deal activity, track buyer pipeline stages, and generate follow-up cadences for wholesale dispositions. Keeps your buyer pipeline organized so nothing slips, deals move faster, and buyer relationships stay warm.

## When to Use
- After any buyer interaction on a deal (call, email, offer)
- When a deal moves from one stage to another
- When you need to know who to follow up with and when
- Running a weekly disposition pipeline review

## Inputs
- Deal address or deal ID
- Buyer name + contact
- Current stage (see pipeline below)
- Last interaction (what happened, when)
- Next action needed
- Notes / context

## Outputs
- Updated pipeline log entry
- Follow-up cadence and reminders
- Deal activity summary
- Buyer engagement score
- "Who needs a follow-up today?" list

## Disposition Pipeline Stages

```
BLAST SENT → SHOWN INTEREST → POF RECEIVED → OFFER RECEIVED → 
OFFER ACCEPTED → UNDER CONTRACT → CLOSED / CANCELLED
```

| Stage | Description |
|---|---|
| **Blast Sent** | Deal email/SMS sent to buyer list |
| **Shown Interest** | Buyer replied, clicked, or texted |
| **POF Received** | Verified proof of funds in hand |
| **Offer Received** | Written or verbal offer submitted |
| **Offer Accepted** | Deal terms agreed, contract to be signed |
| **Under Contract** | Signed agreement in place |
| **Closed** | Deal funded and closed ✓ |
| **Cancelled** | Buyer backed out — note reason |

## Steps

### 1. Log an Interaction
After any buyer touchpoint, tell Marcus:
> "Log interaction: [Deal address] — Buyer [Name]. [Date]. Called to discuss deal. They're interested, wants to see it Thursday. Next action: schedule showing, follow up Friday if no confirmation."

### 2. Update Pipeline Stage
When a deal moves stages:
> "Update deal [address]: move [Buyer Name] from 'Shown Interest' to 'POF Received'. POF received via email, $180K in Chase account, dated today."

### 3. Generate Follow-Up Cadence
For a new buyer in the pipeline:
> "Create a follow-up cadence for [Buyer Name] on [deal]. They showed interest today. What's the standard follow-up sequence?"

### 4. Weekly Pipeline Review
> "Give me a summary of all active buyers in my pipeline. Who's been sitting in one stage for more than 3 days? Who needs follow-up today?"

## Example Prompts

**Log new interest:**
> "Log: Deal at 123 Main St. Tom Harris replied to the blast — said he's interested and will send POF tomorrow. Today is Monday. Flag for follow-up Wednesday if no POF received."

**Stage update:**
> "Update pipeline: 123 Main St — Tom Harris moved to 'Offer Received'. His offer: $91,500, hard EMD $3K, close in 14 days, no contingencies. Submitted March 20."

**Weekly review:**
> "Run my weekly dispo review. Here's my pipeline: [paste your list]. Who needs follow-up? What's been stalled? What's close to closing?"

**Buyer went quiet:**
> "Buyer on 456 Oak Ave went quiet — hasn't responded in 3 days after showing initial interest. Write a re-engagement message and suggest the best channel (email or text)."

## Pipeline Log Format

```
## Deal Pipeline Log — [Address]

**Ask Price:** $[amount]
**Contract Expires:** [date]
**Status:** [current stage]

### Buyer Activity

| Buyer | Stage | Last Contact | Next Action | Due |
|---|---|---|---|---|
| [Name] | [Stage] | [Date] | [Action] | [Date] |
| [Name] | [Stage] | [Date] | [Action] | [Date] |

### Activity Notes
[Date] — [Buyer] — [What happened] — [Next step]
[Date] — [Buyer] — [What happened] — [Next step]
```

## Follow-Up Cadence (Standard)

After blast sent:
- **Day 1:** Blast email + SMS
- **Day 2:** Follow-up bump (if no response)
- **Day 3:** Call + voicemail
- **Day 5:** Final notice ("Deal moving fast, last chance")
- **Day 7:** Archive inactive buyers, move to cold list

After interest shown:
- Same day: Confirm details, request POF
- **24h:** Follow up on POF if not received
- **48h:** Light nudge — "Still interested?"
- **72h:** Move to cold or reassign to next buyer

After offer received:
- Respond within 4 hours (accept, counter, or decline)
- If counter: give buyer 24h to respond
- If stalled: "Best and final" deadline message

## Buyer Engagement Score

Score each buyer 1-5 based on:
- **5** — Submitted offer + POF, responsive, solid track record
- **4** — POF received, actively engaged, asking good questions
- **3** — Showed interest, some back and forth, no offer yet
- **2** — Replied once, gone quiet
- **1** — No response after 2 touches

Focus your time on 4s and 5s. Don't let 2s and 1s drain your energy.

## Notes
- Log everything — buyer conversations are goldmines for building relationships and understanding buy-box
- If a deal falls through, always note WHY (buyer financing, condition, timeline) — patterns will emerge
- GHL CRM is the source of truth — sync major updates there
- A buyer who says no to this deal might say yes to the next one — keep the relationship warm
- Every "no" is an opportunity to learn their buy-box better
