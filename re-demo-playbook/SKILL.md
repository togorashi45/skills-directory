# re-demo-playbook

## Description
The RE Reset 2.0 live demo playbook. Use when Jake is preparing for or running a sales demo call with a prospect. Provides the full 30-minute demo script, live talking points, objection handlers, close sequences, and post-demo follow-up templates. Tailors output to prospect context when provided.

## When to Use
- "Help me prep for a demo call"
- "Demo is in 30 minutes, what do I need?"
- "Prospect just said [objection], how do I handle it?"
- "What's the close sequence?"
- "Help me write the follow-up email"
- "Demo debrief — what should I improve?"

## Inputs

**Required:**
- Mode: `prep` | `run` | `objection` | `close` | `followup` | `debrief`

**Optional (improves output):**
- Prospect name and company
- Business type (fund, property management, wholesale, flip, etc.)
- Revenue/portfolio size
- Known pain points
- Stage in conversation (yes/maybe/no)
- Demo outcome (for followup + debrief modes)

---

## Mode: PREP

Run before the call. Produces a tailored pre-call checklist and opening questions.

### Steps
1. Ask: What do you know about this prospect? (business type, size, pain points)
2. Tailor the opening "problem" section to their likely situation
3. Identify which live demo(s) to lead with (deal flow vs operations vs analytics)
4. Produce a custom pre-call brief with:
   - Tech setup checklist
   - Recommended demo sequence
   - 3 opener questions to ask
   - Known objections to anticipate

### Output Format
```
DEMO PREP BRIEF — [Prospect Name]
Business: [type + size]
Pain Points: [what to emphasize]
Lead Demo: [which one to show first]
Opening Questions:
1. ...
2. ...
3. ...
Likely Objections:
- [objection] → [response]
Tech Checklist:
[ ] OpenClaw running (clean workspace)
[ ] Browser tabs open: [relevant portals]
[ ] One-pager PDF ready
[ ] Contract link ready
[ ] Calendar link ready
```

---

## Mode: RUN

The full 30-minute demo script. Can be run straight through or jumped to any section.

### Full Script Structure

**MINUTE 0-3: The Problem**

Open with their pain. Make them nod.

> "Let me guess — you're running a $2M, $5M, maybe $10M real estate operation... and you're still doing things manually that should take seconds, not hours."

Talking points:
- "Your team is copying data between systems"
- "You're making decisions based on week-old reports"
- "You're paying someone $60K/year to do work a computer could do in 10 minutes"
- "Every vendor wants to sell you ChatGPT with a wrapper"

**THE SHIFT:**
> "What if I showed you an AI that actually DOES your work — not just assists you?"

---

**MINUTE 3-10: Live Demo #1 — The AI Assistant**

Screen: OpenClaw terminal (clean workspace)

> "This is OpenClaw. Think of it as a COO that never sleeps. Watch this..."

Type in: `Pull current [market] multifamily cap rate data, analyze trends vs last quarter, and draft a 1-page investment memo`

Narrate while running:
- "See that? Searching multiple sources — you'd open 5 browser tabs for this"
- "Now analyzing the data, looking for trends and outliers"
- "Writing the memo in YOUR voice, because it learns how you communicate"

After:
> "30 seconds. That just saved your analyst 2 hours. And this is just research — wait until you see automation."

---

**MINUTE 10-17: Live Demo #2 — Real Client Example (Danny's Portal)**

> "I built this for Danny — he runs a $3M fund. Drowning in deal flow. 50 broker emails a week, manual scoring, spreadsheet hell."

Walk through:
1. **Deal Intake Form** — "Brokers submit here. One form. No email chaos."
2. **AI Auto-Scoring** — "Reads the deck, pulls comps, scores every deal on HIS criteria. Instantly."
3. **Dashboard View** — "Every deal, ranked, with analysis. No spreadsheets."
4. **Automated Follow-Up** — "AI drafts the email to brokers. He clicks send."

Impact:
> "10 hours a week → 30 minutes. $50K/year in time saved. We charged him $10K to build this."

Key lines:
- "This isn't theoretical. This is running RIGHT NOW."
- "Every click you just saw used to be a person doing manual work."
- "And it's custom to HIS process — not some off-the-shelf tool."

---

**MINUTE 17-22: Live Demo #3 — The Magic Moment (Dan's Dashboard)**

> "This is for Dan — property management company, 200 units."

> "Every Monday morning, Dan gets this report. But here's the magic..."

Point to AI insights section:
- "Unit 204 has had 3 maintenance requests in 2 weeks — possible chronic issue"
- "Leasing velocity is down 40% vs last month — marketing may need adjustment"
- "Collections strong except Building C — recommend tenant outreach"

> "The AI doesn't just report the numbers — it TELLS him what's wrong."

Impact:
> "4 hours building reports + 4 hours analyzing → 15 minutes reviewing. And he catches problems 24/7 because the AI is always watching."

---

**MINUTE 22-26: The Offer**

> "Here's how this works. Three ways to engage, depending on where you are:"

**Option 1: Custom DFY — $25K**
- Full build. Fractional AI COO.
- Map entire operation, identify bottlenecks, build custom solutions.
- For: $2M+ operators with real complexity, want comprehensive transformation.

**Option 2: Portal Setup — $10K**
- One process, custom portal, 2-4 weeks.
- For: One big pain point, fast ROI, testing before going all-in.

**Option 3: Ongoing Support — $1K/month**
- 10 hours/month AI development.
- For: Already have something working, want to keep improving.

ROI Frame:
> "If we save you 10 hours a week at $100/hour, that's $50K/year. Portal Setup pays for itself in 4-6 months."

> "And this isn't a SaaS subscription. We BUILD it for you. You own it."

---

**MINUTE 26-29: Handle Objections**

(See Objection Mode below for full handler library)

---

**MINUTE 29-30: The Close**

> "So here's my question: Do you want to do this?"

**[PAUSE. Let them answer. Do not fill the silence.]**

---

## Mode: OBJECTION

Returns a targeted response. Provide the exact objection.

### Handler Library

**"We're already using ChatGPT / another AI tool"**
> "That's great for brainstorming. Can it pull data from your CRM, analyze it, and send automated emails based on your criteria? That's the difference between a chatbot and a business system. We USE Claude or GPT under the hood, but we wrap it in automation and workflows."

**"This sounds expensive"**
> "Let's do the math. If you're paying someone $60K/year and we automate 50% of their manual work, you've paid for this in 6 months. And you get to redeploy that person to revenue-generating work. What's the biggest time-suck in your operation right now?"

**"How long does this take?"**
> "Portal Setup is 2-4 weeks. DFY is 6-8 weeks for the first phase. But you start seeing value in week ONE. We don't wait until it's perfect — we ship fast and iterate."

**"What if it breaks?"**
> "These aren't prototypes — they're production systems. Every package includes post-launch support. And I'm in the RE space, so I understand uptime. I'm not shipping something fragile."

**"I need to think about it"**
> "Totally fair. What specifically do you need to answer to make this a YES? Is it scope, pricing, timeline? Let's address it now so you can make an informed decision."

**"I need to talk to my partner"**
> "Of course. Here's what I'll do — I'll send you the one-pager and a recorded demo. Show your partner, and let's schedule 15 minutes next week to answer questions. Sound good?"

**"We're planning to hire someone for this"**
> "Great idea. Hiring takes 3-6 months to recruit, onboard, and train. We can have a system running in 2-4 weeks. And when you DO hire, they'll have tools that make them 10x more effective. Think of this as infrastructure."

---

## Mode: CLOSE

Returns the close sequence based on prospect response.

### If YES:
> "Awesome. I'm excited to work together."
> "I'll send the agreement and onboarding questionnaire today. We can kick off as early as next week."

Action items:
- Send agreement link immediately
- Send onboarding questionnaire
- Book kickoff call

### If MAYBE:
> "What would make this a clear YES for you?"

[Listen. Address specific concern. Then:]
> "If I can solve [X], are you ready to move forward?"

### If NO / Not Now:
> "No worries. Can I ask — what would need to change for this to be a priority?"
> "I'll follow up in [timeframe]. In the meantime, I'll send a recording of the demo so you can share with your team."

### Final Statement (if no decision on call):
> "Look — you're going to do this eventually. Every business is. The question is: do you want to be ahead of the curve, or playing catch-up in two years?"

---

## Mode: FOLLOWUP

Produces the follow-up email based on outcome. Requires: prospect name, outcome (yes/maybe/no), deal size.

### Template: YES
```
Subject: Let's get started — RE Reset 2.0 AI Setup

Hey [Name],

Great chatting today. I'm excited to build this for you.

Next steps:
1. Sign the agreement: [link]
2. Fill out the onboarding questionnaire (15 min): [link]
3. We'll schedule the kickoff call

Let me know if any questions before then.

Jake
```

### Template: MAYBE
```
Subject: RE Reset 2.0 Demo — One-Pager + Next Steps

Hey [Name],

Thanks for your time today. Here's what I promised:
- One-pager: [attached]
- Demo recording: [link] (feel free to share with your team)

Let's grab 15 minutes next week to answer any questions: [calendar link]

Looking forward to working together.

Jake
```

### Template: NO / Not Now
```
Subject: Demo recording + staying in touch

Hey [Name],

Thanks for your time today — no pressure, I know the timing isn't right yet.

Attaching the one-pager and demo recording if you want to revisit later.

I'll check in again in [timeframe]. If anything changes, just reach out.

Jake
```

---

## Mode: DEBRIEF

Post-demo analysis. Provide: what happened, what you said, how they responded.

### Output Format
```
DEMO DEBRIEF — [Date] — [Prospect Name]

Outcome: [yes/maybe/no]

What worked:
- [observation]

What to improve:
- [observation]

Objections raised:
- [objection] → how you handled it → how to improve

Energy/pacing:
- [observation]

Follow-up scheduled: [yes/no, date]

Next demo adjustment:
- [1 specific thing to change]
```

---

## Key Phrases to Use
- "Let me show you..."
- "Watch this..."
- "This is running right now in a real business..."
- "Here's what that means for you..."
- "Do you see how this would work in your operation?"
- "What's the biggest time-suck in your business right now?"

## Key Phrases to AVOID
- "This uses GPT-4..." (tech specs kill momentum)
- "We're still working on..." (sounds unfinished)
- "This is like..." (analogies dilute impact)
- "I think..." (be definitive)

## Energy Pacing
- **First 10 min:** High energy, fast pace — grab attention
- **Middle 10 min:** Slow down, let them absorb — build trust
- **Last 10 min:** Conversational, collaborative — close the deal

## Success Signals
- They ask: "How soon can we start?"
- They describe THEIR use cases unprompted
- They want to show their partner/team
- They sign on the call

---

## References
- Full demo script: `workspace/demo-script-re-reset-ai.md`
- Talking points: `workspace/demo-talking-points.md`
- One-pager: upload to Drive and have link ready
- Onboarding questionnaire: create in GHL or Google Forms

---

## Related Skills
- `re-objection-handler` — deeper objection library
- `re-offer-presentation` — offer structuring
- `re-direct-response-copy` — follow-up email polish
- `direct-response-copy` — sales copy refinement
