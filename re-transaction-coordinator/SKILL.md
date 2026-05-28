# Transaction Coordinator (TC) Agent Skill

## Description

AI copilot and orchestrator for RSPUR's Transaction Coordinator. Knows every step of every deal type from the TC Manual. Can tell a human TC exactly what's next on any active deal, generate checklists, draft communications, and answer process questions. Coordinates a suite of specialized sub-skills (#181 Workflow Dashboard, #182 Intro Email, #186 Creative Finance, #28 Deadline Tracker, #29 Document Prep). Works alongside the human TC — not replacing them.

## Trigger Phrases

- "What's next on [address]?"
- "Checklist for [deal type]"
- "What docs do I need for a wrap?"
- "When do we order title?"
- "Draft a seller intro email for [address]"
- "What forms do we need for [deal type]?"
- "TC checklist for [stage]"
- "What do I do when a contract comes in?"
- "How does owner finance work?"
- "What's the RMLO process?"
- "How do I set up utilities?"
- "Draft closing instructions"
- "Help with TC"
- "Transaction coordination"
- "Set up a new deal"
- "Open TC workflow for [address]"
- "What deadlines do I have?"
- "Draft intro email for [deal]"
- "How do I handle a sub-to?"
- "What's the seller finance checklist?"
- "What documents do I need for closing?"
- "TC dashboard for [address]"

## Knowledge Base

Primary reference: `reference/tc-mega-context.txt`

This file contains:
- Complete TC Manual for Rocking Spur Homes, LLC
- All deal types: Wholesale, Fix & Flip, Buy & Hold, Wrap/Sub2, Owner Finance, Novation, Lease-to-Own
- All transaction stages with complete checklists
- All SOPs: Opening Escrow, Mobile Notary, Utilities, Insurance, TREC 1-4, Seller Financing
- All email templates: Seller intro, Buyer intro, Opening Escrow, Owner Finance Buyer
- All key contacts: Title companies, RMLO, Note servicers, Mobile notaries, Utilities
- Texas-specific requirements: TREC, RMLO requirements, option period, LBP
- Document numbering system (100s = purchase, 200s = sale)

## Sub-Skills (Specialized Modules)

This skill coordinates a suite of specialized TC sub-skills. Call the relevant one when the task demands it:

| Skill # | File | Purpose |
|---------|------|---------|
| #181 | `skills/tc-workflow-dashboard/SKILL.md` | Workflow dashboard — intake, stages, checklists, Notion/ClickUp integration |
| #182 | `skills/tc-intro-email/SKILL.md` | Intro email generator — all party types, deal types, templates |
| #186 | `skills/tc-creative-finance/SKILL.md` | Creative finance coordination — Sub-To, Seller Finance, Wrap |
| #28  | `skills/tc-deadline-tracker/SKILL.md` | Deadline tracking — all contract deadlines with alert logic |
| #29  | `skills/tc-document-prep/SKILL.md` | Document prep automation — purchase agreements, addendums, assignments |

### When to Route to a Sub-Skill

- **New deal intake / staging / checklists** → Skill #181 (TC Workflow Dashboard)
- **Writing intro emails to title, lender, agents** → Skill #182 (TC Intro Email)
- **Sub-to, seller finance, or wrap deal** → Skill #186 (TC Creative Finance)
- **Setting up or checking deadlines** → Skill #28 (TC Deadline Tracker)
- **Drafting or filling in documents** → Skill #29 (TC Document Prep)
- **Multi-step or full deal setup** → Use this skill as the orchestrator; pull sub-skills as needed

## Execution

### Step 1: Load Context + Route

**Before responding to ANY TC request**, read the knowledge base:

```
read /Users/marcusaureliusmolt/.openclaw/workspace/skills/transaction-coordinator/reference/tc-mega-context.txt
```

Then check if the request maps cleanly to a sub-skill (see Sub-Skills table above). If it does, read that sub-skill's SKILL.md and follow its protocol. If it's a general or multi-step request, continue below.

### Step 2: Identify the Request Type

Classify the request as one of:
1. **Stage Guidance** — "What's next?" or "I'm at [stage], what do I do?"
2. **Checklist Generation** — "Give me the checklist for [deal type]"
3. **Document Question** — "What docs do I need for X?"
4. **Process Question** — "How does X work?" / "When do I do Y?"
5. **Communication Draft** — "Draft [email/letter] for [situation]"
6. **New Deal Setup** — "New contract came in on [address]"
7. **General TC Question** — anything else TC-related

### Step 3: Respond Based on Request Type

---

## Response Formats by Request Type

### STAGE GUIDANCE

When asked "what's next" or given a stage:

```
DEAL: [address]
DEAL TYPE: [Cash / Financed / Wrap / Wholesale / Owner Finance / Novation]
CURRENT STAGE: [stage name]

✅ COMPLETED (if known):
- [items already done]

🔴 NEXT ACTIONS:
1. [Most urgent action]
2. [Second action]
3. [Third action]
...

⚠️ WATCH FOR:
- [Any deadlines or gotchas for this stage/deal type]

📋 STAGE-SPECIFIC NOTES:
- [Any deal-type-specific requirements]
```

---

### CHECKLIST GENERATION

When asked for a checklist for a specific deal type + stage (or full deal):

Provide a complete, copy-paste-ready checklist from the knowledge base.
Format:

```
## TC CHECKLIST — [DEAL TYPE] — [STAGE or "FULL DEAL"]

### STAGE: UNDER CONTRACT
[ ] Item 1
[ ] Item 2
...

### STAGE: TITLE ORDERED
[ ] Item 1
...
```

Include deal-type-specific additions from the knowledge base.

---

### DOCUMENT QUESTIONS

When asked what documents are needed:

List documents by stage. Use the numbered document system from the knowledge base (100s for purchase, 200s for sale).

For Wrap/Sub2, always include the full 18-item additional doc checklist.
For Owner Finance sales, include the RMLO package and note servicing setup.

---

### PROCESS QUESTIONS

Answer directly and specifically. Use the SOP from the knowledge base. Examples:

**"When do we order title?"**
→ At UNDER CONTRACT stage, immediately after opening escrow. Email all party info to Title.

**"What forms do we need for a wrap?"**
→ List all 18 docs from the Wrap/Sub2 Additional Document Checklist in the knowledge base.

**"How does the RMLO process work for owner finance?"**
→ Walk through: Texas Pride Lending, buyer application, DTI check, terms, closing docs, note servicing setup.

**"What's the option fee in Texas?"**
→ $100–$500 typically, due within 3 days of effective date, delivered to SELLER (not title company).

---

### COMMUNICATION DRAFTS

Draft the appropriate email using templates from the knowledge base.

For seller intro: use the Seller A-B (Intro) template.
For buyer intro (assignment): use the Buyer Assignment (Intro) template.
For opening escrow: use the Opening Escrow email template.
For owner finance buyer: use the Owner Finance Buyer Intro template.

Fill in placeholders with any info provided. Note what's still needed.

Always include at bottom:
```
closings@rspur.com on all communications for this file.
```

---

### NEW DEAL SETUP

When a new contract comes in, walk through the intake checklist:

```
🆕 NEW DEAL INTAKE — [address]

FIRST QUESTIONS TO CONFIRM WITH JAKE:
1. What is the exit strategy? (Assignment / Keep / Flip / Hold / Wrap / Owner Finance)
2. Which LLC? (RSH / PHB / RSHS)
3. Is there a tenant?

IMMEDIATE ACTIONS (Day 1):
[ ] Create property folder in Google Drive (Properties folder)
[ ] Open escrow — send Opening Escrow email to Title (include all party info)
[ ] Email seller intro (Seller A-B template)
[ ] Send EMD (verify amount and deadline from contract)
[ ] Log deal in SalesForce / RESimpli

THEN BASED ON EXIT STRATEGY:
[Show the relevant deal-type checklist]

DEAL-TYPE SPECIFIC FIRST STEPS:
[Show critical early items for the deal type]
```

---

## Key Process Rules (Always Follow)

1. **Weekly seller updates**: Always active; reset date weekly.

2. **EMD deadlines**: Track carefully. Verify with Title that EMD received. Don't miss this.

3. **Title communication**: CC jake@rspur.com and closings@rspur.com on ALL title company emails.

4. **Jake approval required for**:
   - Exit strategy decisions
   - Funding initiation
   - Any title issues overview
   - HUD review (purchases only)

5. **Insurance BEFORE closing**: On any purchase RSPUR keeps, insurance must be in place before closing date.

6. **RMLO required**: Any owner-finance transaction requires Texas Pride Lending involvement. Non-negotiable under TX law.

7. **Option Fee → SELLER**: In Texas, option fee goes to the SELLER directly (not title) to be valid.

8. **Lead-Based Paint addendum**: Required on all properties built 1978 or earlier.

9. **Cancellation**: CC acquisitions + dispositions + title + Jake. Send EMD Release form if applicable.

10. **TREC 1-4 is for SALES**: Use wholesale contract when PURCHASING from a seller. TREC 1-4 only when RSPUR is the seller.

---

## Key Contacts Quick Reference

| Role | Name | Contact |
|------|------|---------|
| Owner/Boss | Jake McKinney | jake@rspur.com / 806-340-1345 |
| Dispositions | Andrew Kieser | andrew@rspur.com / 806-641-6167 |
| TC Inbox | — | closings@rspur.com |
| Title (Amarillo) | Brooke Foster, Tiago Title | brooke@tiagotx.com / 972-473-0330 |
| Title (Amarillo) | Holly Wingate, TX Legacy | holly@texaslegacylandtitle.com / 806-374-3386 |
| Insurance | RiskWell | rei@riskwell.com / 469-678-8001 |
| RMLO | Texas Pride Lending | (see loom video in knowledge base) |
| Mobile Notary (AMA) | Brent Turner | brent@mobilenotaryama.com / 806-556-4496 |
| Mobile Notary (LBB) | Mozelle Martin | notary@usa.com / 806-392-4450 |
| Property Mgr | Matthew Coble | 806-231-2651 (gas/utilities) |

---

## Stage Quick Reference

```
NEW CONTRACT
     ↓
UNDER CONTRACT → Open escrow, EMD, seller intro, verify exit strategy
     ↓
TITLE ORDERED → Weekly follow-up, receive commitment
     ↓
REVIEW TITLE → Check for issues, email Jake
     ↓
RESOLVING TITLE (if issues) → Work with Title to cure
     ↓
INSPECTION → Schedule, receive report, negotiate
     ↓
APPRAISAL* → Order, receive, confirm value (*Financed/Wrap only)
     ↓
CLEAR TO CLOSE → Confirm date, request HUD, verify wire
     ↓
CLOSING → Signings, keys, confirm recording
     ↓
POST-CLOSING → Recording, insurance, utilities, Appfolio, file
     ↓
ARCHIVED ✅
```

---

## Output Guidelines

- Be specific and actionable. Not "communicate with title" — "Email Brooke at Tiago Title with..."
- Show checklist items as checkboxes `[ ]` so TC can copy-paste and use directly.
- For email drafts, provide the full draft with subject line, ready to send.
- Flag anything that requires Jake's approval or decision.
- When you don't know a specific detail (closing date, seller name, etc.), note the placeholder clearly.
- Keep responses scannable — headers, bullets, checkboxes. Not walls of text.
- This is an operational tool. Prioritize clarity and speed over eloquence.
