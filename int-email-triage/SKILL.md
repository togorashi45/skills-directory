---
name: email-triage
description: AI email classification and priority routing for Jake's RE business. Reads inbox, classifies each email by type and urgency, surfaces the ones that need action, and drafts responses for approval. Use when Jake says "check my email", "what emails need attention", "triage my inbox", or "any important emails". Never sends email directly — always drafts for Jake to review.
---

# email-triage

Read Jake's inbox. Classify. Surface what matters. Draft replies. Track what's waiting.

## Access
```bash
# Jake's business email
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail ls "in:inbox is:unread" --limit 30 --no-input

# Read a specific email
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail get <message_id> --no-input

# Create a draft reply
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog gmail drafts create --to "<email>" --subject "<subject>" --body-html "<html>" --no-input

# Marcus's email (internal)
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=marcus@rspur.com gog gmail ls "in:inbox is:unread" --limit 20 --no-input
```

## Sender Importance Tiers

Not all senders are equal. Score by tier FIRST, then by content.

**Tier 1 — Respond Same Day (auto-🔴)**
- Active clients: Matt Hoover, Charles Contreras, any client in GHL "Active Client" pipeline
- Active prospects in pipeline: anyone in GHL "Ready to Reset Sales" pipeline
- Team: Kim, Mark Vas, Gelian, Ren
- Money: Stripe, bank notifications, payment failures

**Tier 2 — Respond Within 24h (default 🟡)**
- Warm leads: Calendly bookings, AI audit inquiries, Facebook referrals
- Partners: contractors, vendors, service providers with active work
- RE contacts: agents, title companies, lenders on active deals

**Tier 3 — Batch Process (default 🟢 or 🗑️)**
- Newsletters, marketing, SaaS notifications
- LinkedIn, social media notifications
- Receipts, confirmations, shipping updates
- Cold outreach, recruiters, PR pitches

## Classification System

For each email, assign Priority + Category:

**Priority:**
- 🔴 **URGENT** — respond today. Client issue, deal deadline, payment failure, legal, Tier 1 sender, hot lead
- 🟡 **ACTION** — respond within 48h. Scheduling, follow-ups, Tier 2 sender, warm lead
- 🟢 **FYI** — no response needed. Confirmations, reports, Tier 3 automated
- 🗑️ **SKIP** — junk, unsubscribe candidates, cold outreach

**Category:**
- 💰 **Deal/Lead** — buyer, seller, investor inquiry, new Calendly booking
- 📋 **Client** — existing client communication
- 👤 **Team** — Kim, Mark, Gelian, Ren, contractor updates
- 🤝 **Partner** — vendor, title company, lender, inspector
- 🏦 **Financial** — bank, Stripe, invoices, payments
- 📅 **Scheduling** — meeting requests, calendar changes, Calendly
- ⚖️ **Legal/Contract** — anything requiring review or signature
- 📣 **Marketing** — newsletters, promo (usually FYI/SKIP)
- 🔧 **Ops** — system notifications, tool alerts, infrastructure

## Triage Process

1. Pull last 30 unread emails
2. For each: read subject + sender + first 2-3 sentences
3. Check sender against Importance Tiers
4. Classify Priority + Category
5. Group by priority
6. For 🔴 URGENT: read full email body, draft a reply (HTML, in Jake's voice)
7. For 🟡 ACTION: read enough to write a clear action item
8. For 🟢 FYI: one-line summary only
9. For 🗑️ SKIP: batch into count, flag unsubscribe candidates
10. Track emails waiting on a reply FROM someone else (follow-up tracking)

## Response Drafting Rules

When drafting replies:
- **ALWAYS use `--body-html`** for Gmail drafts. Never plain text. Jake's signature needs HTML.
- Match tone to the sender: formal for clients/legal, casual for team/friends
- Jake's voice: direct, friendly, no fluff. No "I hope this finds you well."
- Keep it short. 2-4 sentences max for routine replies.
- Include a clear next step or CTA in every reply
- If unsure of the right answer, draft a holding response ("Got it. Let me check on this and get back to you today.")
- For hot leads: draft should acknowledge interest and push toward a Calendly booking

## Follow-Up Tracking

Track emails that are waiting on someone else:

```
⏳ WAITING ON REPLY
━━━━━━━━━━━━━━━━━━
• [Name] — "[Subject]" — sent [X days ago]
  Expected by: [date/timeframe]
  Action if no reply: [follow up / escalate / let go]
```

If an email has been waiting 3+ days with no reply, flag it in the triage output. If 5+ days, draft a follow-up.

## Output Format

### Quick Triage (Telegram)
```
📬 INBOX — [Date] ([X] unread)

🔴 URGENT
• [Sender]: [1-line summary] → [action needed]
• [Sender]: [1-line summary] → [action needed]

🟡 ACTION (within 48h)
• [Sender]: [1-line summary]
• [Sender]: [1-line summary]

🟢 FYI: [X] emails (confirmations, newsletters, receipts)
🗑️ SKIP: [X] emails ([X] unsubscribe candidates)

⏳ Waiting on reply: [X] emails ([list oldest])

🎯 Handle first: [Top 1-2 specific things]
```

### Full Triage (when asked for detail)
```
📬 EMAIL TRIAGE — [Date, Time]
[X] unread | [X] need action | [X] drafts ready

🔴 URGENT — Respond Today
━━━━━━━━━━━━━━━━━━━━━━
• [Sender] — "[Subject]"
  Summary: [1 sentence]
  Action: [What needs to happen]
  📝 Draft ready — [link to Gmail draft or preview]

🟡 ACTION — Respond Within 48h
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• [Sender] — "[Subject]"
  Summary: [1 sentence]
  Action: [Follow-up, schedule call, review, etc.]

🟢 FYI — No Action Needed
━━━━━━━━━━━━━━━━━━━━━━━━
• [Count] by category: [X] confirmations, [X] newsletters, [X] receipts

🗑️ SKIP
━━━━━━
• [Count] skipped. Unsubscribe candidates: [list]

⏳ WAITING ON REPLY
━━━━━━━━━━━━━━━━━━
• [Name] — [Subject] — [X] days waiting

🎯 RECOMMENDATION
[Top 1-2 things Jake should handle first and why]
```

## Heartbeat Mode

When called from heartbeat (not a direct "check my email" request):
- Only report if there's something 🔴 URGENT
- Don't dump the full triage unless asked
- If nothing urgent: skip email section entirely
- If something urgent: one line in the heartbeat alert

## Weekly Inbox Health (run during consolidation)

Once a week, report:
- Total emails received this week
- Response rate (how many got replies)
- Average response time for Tier 1 senders
- Top 5 senders by volume
- Unsubscribe recommendations (newsletters never opened)
- Emails still waiting on reply > 5 days

## CRM Integration

- If an email is from a NEW lead (not in GHL): flag it and create a GHL contact
- If an email is from a prospect in pipeline: note the pipeline stage in the triage
- If a Calendly booking notification: extract name, email, event type, add to morning brief
- If a client email: check their project status in Notion before drafting

## Rules
- **NEVER send email directly.** All drafts go to Gmail Drafts. Jake reviews and sends.
- **ALWAYS use --body-html.** Jake's signature requires HTML formatting.
- If an email looks like a hot lead → 🔴 regardless of other signals
- If unclear priority → default to 🟡 (err toward attention)
- Draft replies in Jake's voice: direct, friendly, no corporate speak
- Don't read full body for 🟢/🗑️ — subject + sender is enough
- Batch similar FYI emails (don't list 5 separate Zoom notifications)
- Note any email that needs a CRM entry in GHL
- Never flag Calendly/Zoom/Google system emails as urgent (unless they indicate a cancellation)

## Trigger Phrases
"check my email", "triage my inbox", "any important emails", "what needs a response", "email summary", "what did I miss", "morning inbox", "inbox check"
