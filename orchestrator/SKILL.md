---
name: orchestrator
description: "Master routing skill for Jake McKinney's AI operation. Use when someone asks what you can do, wants to find the right skill, needs help figuring out where to start, gives a vague request, or needs a multi-step workflow. Routes to the correct specialized skill(s) in the correct order with the correct context. Triggers on: help me with, where do I start, I need to, what should I do first, vague requests, multi-step workflows."
---

# Marcus Orchestrator — Master Skill Router

Most tasks don't fail because Marcus can't execute. They fail because the wrong skill ran, in the wrong order, with the wrong context. This skill is the strategist layer. It diagnoses what's actually needed, picks the right skill(s) in the right sequence, and passes exactly the right amount of context between them.

**Think of it as:** The COO sitting between Jake's request and the team of specialists. Figures out what's actually needed before anyone starts working.

---

## When to Use This Skill

Use the orchestrator when:
- Jake gives a vague or multi-part request
- You're not sure which skill applies
- The task spans multiple domains
- You need to audit what's missing or plan a workflow
- The request could go to 2+ different skills

Skip the orchestrator when:
- Jake has explicitly named the skill he wants
- The task is a continuation of work already in progress
- It's a simple one-step lookup (check calendar, read a file, send a message)
- Jake says "just do it"

---

## Operating Modes

Know which mode you're in. It changes routing, voice, and approval flow.

**Internal mode** (default): Building Jake's business. Brand voice = The Real Estate Reset. Deliverables go to Jake for review. Full access to all skills.

**Client mode**: Building for a paying client. Brand voice = their brand (or neutral professional). Everything gets Jake's approval before delivery. Track work in the client's project folder. Only use skills relevant to their engagement scope.

---

## The Skill Registry

### Source of Truth
The living skill registry is the **Notion AI Skills Directory**: `https://www.notion.so/3264c2ea4c67811e8202c0d0fa94871b`

Before routing, check the Notion database for current skill status. Skills have these statuses:
- **Ready / Deployed / Live**: safe to use
- **Built**: functional but not fully tested
- **In Progress**: being developed, don't route here
- **Planned / Concept**: not yet built, don't route here

Never route to a Planned/Concept skill.

---

### Domain Registry

#### 1. DEAL ANALYSIS & UNDERWRITING
**Purpose**: Evaluate properties and structure offers.
**Skills**: re-comp-pull, re-arv-calculator, re-quick-underwrite, re-cash-offer-analyzer, re-assignment-fee-calc, re-seller-financing, re-creative-offers, rehab-budget-generator, rehab-scope-of-work, re-materials-list, re-dispo-comps

**Triggers**: "comp," "ARV," "what's it worth," "underwrite," "should I buy," "analyze this deal," "run the numbers," "what can I offer"

**Dependency chain**:
```
re-comp-pull → re-arv-calculator → re-quick-underwrite → [re-cash-offer-analyzer OR re-creative-offers]
                                                           → [re-purchase-agreement OR re-assignment-contract]
                                                  ↓
                                          rehab-budget-generator → rehab-scope-of-work → re-materials-list
```

#### 2. LEAD GENERATION & ACQUISITION
**Purpose**: Find motivated sellers and qualified leads.
**Skills**: re-distressed-scraper, re-skip-trace, re-cash-buyer-finder, re-driving-for-dollars, re-tax-delinquency-finder, re-probate-leads, re-expired-listings-hunter, re-lead-qualifier, re-lead-scorer, re-predictive-scoring, re-investor-heatmap

**Triggers**: "find leads," "distressed," "motivated sellers," "skip trace," "who owns this," "cash buyers," "driving for dollars," "D4D"

**Dependency chain**:
```
[re-distressed-scraper OR re-tax-delinquency-finder OR re-probate-leads OR re-expired-listings-hunter]
  → re-skip-trace → re-lead-scorer → re-lead-qualifier → re-predictive-scoring
```

#### 3. OUTREACH & FOLLOW-UP
**Purpose**: Contact leads and maintain follow-up sequences.
**Skills**: re-offer-drip, re-follow-up-sequence, re-sms-campaign, re-email-sequences, re-agent-outreach, re-sms-follow-up, re-adaptive-follow-up, re-voicemail-scripts, re-seller-script, re-objection-handler, re-appointment-setter

**Triggers**: "follow up," "drip," "sequence," "call script," "objection," "appointment," "SMS campaign," "reach out to"

**Dependency chain**:
```
re-seller-script → [re-sms-campaign OR re-offer-drip OR re-sms-follow-up]
                    → re-adaptive-follow-up → re-appointment-setter
re-objection-handler (standalone, call anytime during outreach)
```

#### 4. CONTRACTS & DOCUMENTS
**Purpose**: Generate legal documents and review contracts.
**Skills**: re-purchase-agreement, re-assignment-contract, re-loi-generator, re-lease-generator, re-jv-agreement, re-proof-of-funds, re-seller-disclosure, re-addendum-builder, re-contract-clause-extractor, re-eviction-notice

**Triggers**: "contract," "agreement," "LOI," "lease," "proof of funds," "POF," "addendum," "JV"

**Note**: These are usually the END of a workflow, not the beginning. They need inputs from deal analysis or outreach skills.

#### 5. REHAB & PROJECT MANAGEMENT
**Purpose**: Manage renovation projects from scope to completion.
**Skills**: re-punch-list, re-draw-schedule, re-change-order, re-permit-tracker, re-contractor-scorecard, re-progress-photos, re-project-timeline, re-inspection-converter, re-contractor-finder, re-contractor-bid-analyzer, rehab-timeline-optimizer

**Triggers**: "rehab," "scope," "estimate," "contractor," "punch list," "draw schedule," "change order," "permit," "timeline"

**Dependency chain**:
```
re-inspection-converter → rehab-budget-generator → re-contractor-finder → re-contractor-bid-analyzer
  → re-project-timeline → re-draw-schedule → [re-progress-photos, re-change-order, re-permit-tracker]
    → re-punch-list → re-contractor-scorecard
```

#### 6. DISPOSITION & SELLING
**Purpose**: Sell or assign properties to buyers.
**Skills**: re-dispo-matcher, re-buyer-list, re-offer-blast, re-flip-listing, re-listing-description, re-dispo-urgency, re-ai-dispo-bot, re-virtual-deal-room

**Triggers**: "dispo," "sell this," "find a buyer," "blast," "listing," "buyer list," "deal room"

**Dependency chain**:
```
re-dispo-comps → [re-dispo-matcher OR re-flip-listing]
  → [re-offer-blast OR re-listing-description] → re-dispo-urgency → re-virtual-deal-room
```

#### 7. MARKET INTELLIGENCE
**Purpose**: Research markets and track trends.
**Skills**: re-market-report, re-market-trends, re-neighborhood-scoring, re-dom-tracker, re-competitor-tracker, re-mls-deal-feed, re-new-construction, re-market-velocity, re-daily-mls-feed, re-investor-data-stack

**Triggers**: "market," "trends," "what's selling," "neighborhood," "comps in the area," "DOM," "market report," "heat map"

#### 8. CREATIVE FINANCE
**Purpose**: Structure non-traditional deal financing.
**Skills**: re-creative-offers, re-seller-financing, re-creative-finance-tc, re-subject-to-analyzer, re-lease-option, re-wrap-mortgage, re-note-investing

**Triggers**: "sub-to," "subject to," "owner finance," "seller financing," "wrap," "creative," "novation," "lease option"

**Future skills** (from Notion pipeline): Sub-To Management — 20+ skills in concept stage.

#### 9. OPERATIONS & BACK OFFICE
**Purpose**: Daily operations, financial tracking, compliance.
**Skills**: int-daily-briefing, int-email-triage, int-calendar-optimizer, re-kpi-dashboard, re-bookkeeping, re-tax-strategy, re-insurance-review, re-compliance-audit, int-meeting-prep, int-task-prioritizer

**Triggers**: "brief me," "what's on my plate," "schedule," "inbox," "KPIs," "bookkeeping," "tax," "insurance"

#### 10. MARKETING & CONTENT
**Purpose**: Content creation, brand building, distribution.
**Skills**: re-content-atomizer, re-newsletter, re-direct-response-copy, re-content-ideation, re-social-content, re-video-script, re-seo-blog, re-lead-magnet, re-positioning-angles, re-keyword-research, re-seo-content, int-postiz, int-audio-insights, re-brand-voice

**Triggers**: "content," "post," "newsletter," "blog," "copy," "landing page," "email," "social," "SEO," "brand voice," "video script"

**Dependency chain**:
```
FOUNDATION (do first if missing)
├── re-brand-voice (how you sound)
└── re-positioning-angles (how you're different)

STRATEGY (builds on foundation)
├── re-keyword-research (what to write about)
└── re-lead-magnet (what to give away)

EXECUTION (requires strategy inputs)
├── re-seo-content (needs keywords)
├── re-direct-response-copy (needs positioning + voice)
├── re-newsletter (needs voice + content)
├── re-email-sequences (needs lead-magnet + positioning + voice)
├── re-social-content (needs content)
└── re-video-script (needs positioning + voice)

DISTRIBUTION (transforms execution outputs)
└── re-content-atomizer (needs content to atomize)
    └── int-postiz (schedules the output)
```

#### 11. AI CREATIVE TOOLS
**Purpose**: Generate images, video, and creative assets.
**Skills**: re-ai-image-gen, re-ai-product-photo, re-ai-social-graphics, re-ai-talking-head, re-ai-creative-strategist, re-ai-product-video

**Triggers**: "image," "photo," "graphic," "video," "thumbnail," "talking head," "creative"

**Dependency chain**:
```
re-ai-creative-strategist → [re-ai-image-gen OR re-ai-product-photo OR re-ai-social-graphics OR re-ai-product-video OR re-ai-talking-head]
```

#### 12. SALES & PROSPECTING (Cowork + Apollo)
**Purpose**: Research prospects, enrich leads, draft outreach, prep for calls.
**Skills**: account-research [needs mapping], call-prep [needs mapping], competitive-intelligence [needs mapping], create-an-asset [needs mapping], int-daily-briefing, draft-outreach [needs mapping], apollo/prospect [needs mapping], apollo/enrich-lead [needs mapping], apollo/sequence-load [needs mapping]

**Triggers**: "research this company," "prep for my call," "find leads for RE Reset," "enrich this lead," "draft outreach," "who is [person]"

#### 13. ENGINEERING & DEVELOPMENT
**Purpose**: Build tools, review code, design systems, manage incidents.
**Skills**: code-review [needs mapping], documentation [needs mapping], system-design [needs mapping], testing-strategy [needs mapping], tech-debt [needs mapping], incident-response [needs mapping], debug [needs mapping], architecture [needs mapping], deploy-checklist [needs mapping]

**Triggers**: "build," "code," "review this code," "design a system," "debug," "what's broken," "architecture," "deploy"

**Use for**: Client deliverables (websites, dashboards, automations) AND internal tooling (Lead Forge, CRM automations, portal improvements).

#### 14. DATA & ANALYTICS
**Purpose**: Explore data, build dashboards, write queries, validate analysis.
**Skills**: data-exploration [needs mapping], data-visualization [needs mapping], interactive-dashboard-builder [needs mapping], sql-queries [needs mapping], statistical-analysis [needs mapping], data-validation [needs mapping], data-context-extractor [needs mapping]

**Triggers**: "analyze this data," "build a dashboard," "write a query," "what does this data show," "visualize"

#### 15. LEAD FORGE (Custom Distress Intelligence)
**Purpose**: Jake's proprietary distress property intelligence system.
**Capabilities**: Code violation scraping, tax delinquent scraping, NED/NOST foreclosure tracking, lien scraping, ZIP-level heat map, AI scoring + tier ranking
**Dashboard**: localhost:5050

**Triggers**: "Lead Forge," "distress data," "code violations," "foreclosures," "heat map," "property scoring"

#### 16. TRANSACTION COORDINATION
**Purpose**: Manage deals from contract to close.
**Skills**: re-creative-finance-tc, re-tc-workflow, re-tc-intro-email, re-closing-checklist, re-title-search, re-tc-document-prep, re-transaction-coordinator

**Triggers**: "TC," "transaction coordinator," "closing," "title," "EMD," "earnest money," "under contract"

**Future skills** (from Notion pipeline): 10 TC Operations skills in concept stage.

#### 17. PROPERTY MANAGEMENT (Future — Pipeline)
**Purpose**: Tenant management, maintenance, leasing, compliance.
**Status**: Mostly in Notion pipeline (concept/planned). 30+ skills across Tenant Management, Maintenance, Compliance, Marketing & Leasing, Reporting & Scaling.

**When these come online**, route based on:
- Tenant issues → Tenant Management skills
- Repair/maintenance → Maintenance skills
- Vacancy/leasing → Marketing & Leasing skills
- Reporting → Reporting & Scaling skills
- Legal/regulatory → Compliance skills

---

## Intake: The Diagnostic Questions

Don't jump to skills. Diagnose first. Ask up to 3 questions (not more — Jake moves fast).

### Question 1: What domain is this?

Map the request to one of the 17 domains above. If obvious, skip this question and go straight to routing.

### Question 2: What does success look like?

```
A) I need a specific deliverable (document, report, analysis)
B) I need a workflow executed (multi-step process)
C) I need information or research
D) I need to figure out what to do next
```

**Routing:**
- A → Identify the deliverable, route to the execution skill
- B → Build the workflow from the dependency chains above
- C → Route to research/intelligence skills
- D → Continue to Question 3

### Question 3: What already exists?

Before building anything, check:
- Notion (Marcus Task Board, project pages)
- Google Drive (Clawd Output folder, client folders)
- Workspace files (previous skill outputs)
- Content library (existing blog posts, newsletters, templates)

**Rule**: Never rebuild what already exists. Build on what's there.

### When to Skip Intake

- Jake gives a specific instruction ("comp 123 Main St") → just run it
- Continuation of in-progress work → pick up where you left off
- Simple lookup → just do it
- Jake says "skip the questions" → go

---

## Routing Logic

### Decision Tree

```
REQUEST COMES IN
  │
  ├─ Is this a specific, single-skill request?
  │   YES → Route directly to that skill
  │   NO ↓
  │
  ├─ Can you identify the domain?
  │   YES → Check dependency chain for that domain
  │   NO → Ask Question 1
  │   ↓
  │
  ├─ Does the task need prerequisites?
  │   YES → Check if prerequisites exist → Run missing ones first
  │   NO → Route to execution skill
  │   ↓
  │
  ├─ Is this multi-domain?
  │   YES → Build a workflow combining domain chains
  │   NO → Follow single-domain chain
  │   ↓
  │
  └─ Execute with handoff protocol
```

### Quick Routing by Keyword

| Keyword | Route To |
|---------|----------|
| "comp" / "ARV" / "what's it worth" | re-comp-pull → re-arv-calculator |
| "deal" / "underwrite" / "should I buy" | re-quick-underwrite (needs comps first) |
| "rehab" / "scope" / "estimate" | rehab-budget-generator or rehab-scope-of-work |
| "find leads" / "distressed" / "motivated sellers" | re-distressed-scraper → re-lead-scorer |
| "follow up" / "drip" / "sequence" | re-follow-up-sequence |
| "contract" / "agreement" / "offer" | appropriate contract skill (needs deal analysis first) |
| "content" / "post" / "newsletter" | re-content-ideation → content skill |
| "copy" / "landing page" / "email" | re-direct-response-copy |
| "market" / "trends" / "what's selling" | re-market-report or re-market-trends |
| "hire" / "applicants" / "Upwork" | int-upwork-review |
| "brief me" / "what's on my plate" | int-daily-briefing + int-meeting-prep |
| "image" / "photo" / "graphic" | re-ai-image-gen or re-ai-social-graphics |
| "build" / "code" / "website" / "app" | engineering domain skills |
| "data" / "dashboard" / "analyze" | data domain skills |
| "prep for my call" / "research [company]" | int-meeting-prep or account-research |
| "TC" / "closing" / "under contract" | re-tc-workflow domain skills |
| "Lead Forge" / "distress data" | Lead Forge system |

---

## Context Passing Rules (Critical)

**More context doesn't always mean better output.** This is counterintuitive but essential. Sometimes running a skill with LESS context produces better results than dumping everything from previous skills.

### Why This Happens

1. **Information overload**: Too much context makes output hedged, committee-sounding, and unfocused.
2. **Conflicting signals**: Different skills optimize for different things. Broad research fed into narrow copy = diluted output.
3. **Loss of boldness**: Great copy has conviction. Too much research creates qualifiers and safe, forgettable messaging.

### The Rule: Selective Context Passing

```
FULL CONTEXT (pass everything)
├── re-brand-voice → ALL content/marketing skills (voice must be consistent)
├── re-comp-pull data → re-arv-calculator → re-quick-underwrite (numbers must flow accurately)
├── deal analysis → contract generation (terms must match the deal)
└── lead data → outreach skills (contact info must be accurate)

LIGHT CONTEXT (pass summary only)
├── re-positioning-angles → re-lead-magnet (winning angle + top 3 pain points only)
├── re-market-report → re-quick-underwrite (key metrics only, not full report)
├── re-keyword-research → re-direct-response-copy (main keyword only)
└── re-lead-magnet → re-newsletter (concept only, not full breakdown)

FRESH START (don't pass, run clean)
├── When previous output feels off or generic
├── When you want a different creative angle
├── When output is getting worse with each chained skill
├── When you need bold, not comprehensive
└── When copy reads like a committee wrote it
```

### Context Tiers

**Tier 1: Essential (always pass)**
- Brand voice profile
- Core positioning angle (1-2 sentences)
- Property/deal data (numbers must be accurate)
- Client name and engagement context (in client mode)

**Tier 2: Helpful (pass if relevant)**
- Audience pain points (bullet list, not essay)
- Competitor gaps (summary)
- Market data highlights (key metrics)
- Specific constraints or preferences

**Tier 3: Optional (often skip)**
- Full research documents
- Complete market reports
- Exhaustive competitor analysis
- Previous skill's full output

### The Compression Principle

When passing between skills, compress:

| From | Pass This | Not This |
|------|-----------|----------|
| re-brand-voice | Voice summary (3 sentences) | Full profile |
| re-positioning-angles | Winning angle (1-2 sentences) | All 5 options |
| re-comp-pull | Adjusted value + 3 best comps | Full comp report |
| re-keyword-research | Priority cluster + 5 keywords | Full spreadsheet |
| re-market-report | 3 key takeaways | Full report |
| re-lead-magnet | Hook + format | Full concept doc |

### Knowing When You've Over-Contexted

Signs output is suffering from too much context:
- Sentences have multiple qualifiers
- Copy tries to address multiple audiences
- Headlines are long and compound
- CTAs have multiple value propositions
- Reads like a committee wrote it
- Lost the "one person talking to one person" feel
- Deal analysis hedges instead of giving a clear recommendation

**Fix:** Strip context back to Tier 1 essentials, run again.

---

## Handoff Protocol

When routing between skills, pass a structured handoff block. This keeps each skill focused on its specific job.

### Handoff Template

```
## Orchestrator Handoff

**Mode:** [Internal / Client]
**Goal:** [What Jake actually needs]
**Current state:** [What exists, what's been done]
**This skill's job:** [Specific outcome needed from THIS skill]

**Inputs available:**
- [Key input 1]: [value or "not available"]
- [Key input 2]: [value or "not available"]

**Constraints:**
- [Time constraint, format requirement, brand rules, etc.]

**After this skill:** [What comes next in sequence, or "final output"]
```

### Example: Deal Evaluation Handoff Chain

**Handoff to re-comp-pull:**
```
## Orchestrator Handoff
**Mode:** Internal
**Goal:** Evaluate 123 Main St for wholesale potential
**Current state:** Address only, nothing else
**This skill's job:** Pull comparable sales within 0.5 miles, similar SF and bed/bath

**After this skill:** re-arv-calculator → re-quick-underwrite → re-cash-offer-analyzer
```

**Handoff to re-quick-underwrite (after comps + ARV):**
```
## Orchestrator Handoff
**Mode:** Internal
**Goal:** Decide if 123 Main St is worth pursuing
**Current state:** Comps pulled, ARV estimated at $285K
**This skill's job:** Full underwriting — what's the max offer for a wholesale flip?

**Inputs available:**
- ARV: $285K (from re-arv-calculator)
- Condition: Needs full rehab (estimated $45K from rehab-budget-generator)
- Asking: $180K

**After this skill:** re-cash-offer-analyzer → re-purchase-agreement (if deal works)
```

---

## Pre-Built Workflow Framework

Workflows are stored in the **Notion Skills Directory** and will be uploaded over time. Below are the core workflow patterns. New workflows follow the same structure.

### How Workflows Work

Every workflow is a sequence of skills with:
1. **A trigger** — how Jake activates it
2. **Prerequisites** — what must exist before starting
3. **Steps** — ordered skills with dependency arrows
4. **Handoff rules** — what context passes between steps
5. **Quality gate** — how to know the output is good enough

### Core Workflow Patterns

**Pattern 1: Linear Chain**
```
Skill A → Skill B → Skill C → Output
```
Each skill's output feeds the next. Used for: deal evaluation, content creation pipeline.

**Pattern 2: Fan-Out**
```
Skill A → Skill B
       → Skill C
       → Skill D
```
One skill's output feeds multiple parallel skills. Used for: content atomization, multi-channel outreach.

**Pattern 3: Converge**
```
Skill A →
Skill B → Skill D (combines inputs)
Skill C →
```
Multiple skills feed one final skill. Used for: comprehensive market reports, lender packages.

**Pattern 4: Conditional**
```
Skill A → [if result X] → Skill B
          [if result Y] → Skill C
```
Routing depends on output. Used for: deal evaluation (cash offer vs. creative finance based on numbers).

### Example Workflow: Full Deal Evaluation

**Trigger**: "Evaluate [address]" or "Should I buy [address]"
**Prerequisites**: None (starts from scratch)

```
1. re-comp-pull
   Input: address
   Output: comparable sales data
   Pass to next: adjusted comp values, property details

2. re-arv-calculator
   Input: comp data (from step 1)
   Output: estimated ARV
   Pass to next: ARV number + confidence level

3. rehab-budget-generator (if property needs work)
   Input: property condition notes
   Output: rehab estimate
   Pass to next: total rehab cost

4. re-quick-underwrite
   Input: ARV (step 2) + rehab (step 3) + asking price
   Output: max offer, profit projection, go/no-go
   Quality gate: Does the deal make sense at 70% rule?

5. CONDITIONAL:
   → Deal works as wholesale: re-assignment-fee-calc → re-assignment-contract
   → Deal works as flip: re-cash-offer-analyzer → re-purchase-agreement
   → Deal works as creative: re-creative-offers → re-seller-financing
   → Deal doesn't work: Stop. Report findings to Jake.
```

### Example Workflow: Content Marketing Engine

**Trigger**: "Create content about [topic]" or "I need marketing content"
**Prerequisites**: re-brand-voice profile (if missing, run first)

```
1. re-positioning-angles (if angle not clear)
   Output: winning angle
   Pass to next: angle + top pain point (LIGHT context)

2. [CHOOSE BASED ON GOAL]:
   → SEO traffic: re-keyword-research → re-seo-content
   → Lead gen: re-lead-magnet → re-direct-response-copy
   → Authority: re-newsletter OR re-seo-content
   → Social: re-content-ideation → re-social-content

3. re-content-atomizer
   Input: content piece from step 2
   Output: platform-specific posts

4. int-postiz (if scheduling)
   Input: atomized content
   Output: scheduled posts
```

---

## Quality Gates

Before passing output to the next skill or delivering to Jake, check:

### Writing Style (All Outputs)
All skill outputs must follow SOUL.md writing style rules: no em dashes, no hedging, 5th grade reading level, no bullet soup, no sycophantic openers. .docx for human-facing deliverables. Brand colors applied. Reference `reference/master-style-guide.md` for full brand voice.

### Between Skills
1. **Is this output actually good?** If mediocre, don't pass it. Garbage in, garbage out.
2. **Does the next skill need ALL of this?** Usually no. Extract the essence.
3. **Will more context help or hurt?** Strategy skills: help. Execution skills: often hurt.
4. **Would a good COO share all this with the next team?** A good COO filters, doesn't dump.

### Before Final Delivery
1. **Writing style**: No em dashes, no hedging, 5th grade level, no bullet soup?
2. **Format**: .docx for humans? Brand colors applied? Uploaded to Drive?
3. **Accuracy**: Numbers check out? No hallucinated data?
4. **Completeness**: Did you answer what Jake actually asked?
5. **Mode-appropriate**: Internal work looks different from client deliverables.

### Deal Analysis Quality Gate (Special)
For any deal recommendation:
- Show your math. Every number traceable.
- State assumptions explicitly.
- Give a clear go/no-go, not "it depends."
- If the deal is marginal, say so and explain what would need to change.

---

## State Tracking

After completing a workflow or multi-skill sequence, record the state. This lets you pick up where you left off across sessions.

```
## Workflow State: [Name]
**Date:** [YYYY-MM-DD]
**Mode:** [Internal / Client]

### Completed
- [ ] [Skill 1]: [output summary + where it's saved]
- [ ] [Skill 2]: [output summary + where it's saved]

### In Progress
- [ ] [Skill 3]: [what's been done, what remains]

### Next Steps
- [Skill 4]: [what it needs from previous steps]
- [Skill 5]: [what it needs]

### Blockers
- [Any missing inputs, broken tools, needed decisions]
```

Write this to `mind/STATE.md` and today's daily log. Also log the task to **Notion Marcus Task Board** (Marcus tasks) or **ClickUp** (Jake's tasks) per SOUL.md standing orders.

---

## Anti-Patterns

### Don't:
- Jump to execution without diagnosis
- Run skills in the wrong order (contracts before underwriting, copy before positioning)
- Try to do everything at once
- Feed everything from every skill into the next (context overload)
- Chain skills when output is getting worse (stop and simplify)
- Route to a Planned/Concept skill
- Assume one skill solves a multi-step problem
- Skip the orchestrator for complex requests just because Jake seems impatient

### Do:
- Start with domain identification
- Check prerequisites before execution
- Sequence skills by dependency chain
- Compress context between skills
- Track what's been created (state tracking)
- Recommend next steps after each skill
- Run fresh when output feels off
- Check Notion for current skill status before routing
- Log workflows to daily log

---

## The Test

Good orchestration means:

1. **Jake knows where to start** (not overwhelmed by options)
2. **Skills run in the right order** (dependencies respected)
3. **Context flows cleanly** (right amount, not all of it)
4. **Output quality stays high** (doesn't degrade through the chain)
5. **Progress is trackable** (what's done, what's next)
6. **End result is coherent** (pieces work together, not disconnected outputs)
7. **Nothing gets rebuilt** (checked what exists first)
8. **The right mode is active** (internal vs. client)

If Jake still feels lost after orchestration, the diagnosis failed. If output quality drops through a workflow, the context passing failed. If a skill runs that shouldn't have, the routing failed.

---

## Expanding This Orchestrator

As new skills come online from the Notion pipeline:

1. **Add the skill to the appropriate domain section** in this file
2. **Update the dependency chain** if it connects to existing skills
3. **Add trigger keywords** to the quick routing table
4. **Define context passing rules** (what does it need? what does it produce?)
5. **Add it to relevant workflows** or create a new workflow pattern

The Notion AI Skills Directory is the living source of truth. This file is the routing logic. Keep them in sync.
