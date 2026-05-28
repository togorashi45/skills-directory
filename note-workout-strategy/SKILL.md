# Note Workout Strategy — Skill #131

## Description
Build a resolution strategy for a non-performing or sub-performing note. Evaluates the borrower situation, property, and investor goals to recommend the optimal workout path — reinstatement, loan modification, forbearance, deed-in-lieu, cash-for-keys, or foreclosure. Produces a prioritized action plan with scripts.

Use when: you own a note that's not paying, a borrower misses payments, or you need to decide how to resolve a troubled note.

## Trigger Phrases
- "Workout strategy for this note"
- "Borrower stopped paying — what do I do?"
- "Note workout options"
- "Should I foreclose or modify?"
- "Resolve this non-performing note"
- "NPL workout plan"
- "Deed-in-lieu or foreclose?"
- "Borrower wants a loan mod — should I do it?"
- "Cash-for-keys strategy"

## Inputs Required
**Required:**
- Note UPB and monthly payment
- Days past due / arrears amount
- Property value (BPO/AVM)
- Lien position
- State property is in
- Borrower contact status (in contact / no contact / attorney involved)

**Helpful:**
- Borrower's stated reason for default
- Borrower's current income (if known)
- Occupancy status (owner-occupied, tenant, vacant)
- Prior workout attempts (loan mods, forbearances)
- Your investment horizon (quick exit vs. long-term hold)

## What This Skill Produces
1. **Situation Assessment** — brief summary of where things stand
2. **Workout Path Comparison** — all applicable options with pros, cons, timeline, and estimated return
3. **Recommended Path** with rationale based on your inputs
4. **Action Plan** — step-by-step next actions starting today
5. **Borrower Contact Script** — for the recommended path
6. **Timeline** — realistic milestones from today to resolution

## Workout Paths

### Path 1 — Reinstatement
Borrower pays all arrears and gets current. Best outcome — note returns to performing.

**When it works:** Borrower had a temporary hardship, is now back to income, wants to keep the property.
**Timeline:** 30–90 days to negotiate and receive funds.
**Script angle:** "We want to work with you. If you can bring the loan current, we'll waive late fees and start fresh."

### Path 2 — Loan Modification
Change the loan terms to make it affordable (rate reduction, term extension, principal deferral).

**When it works:** Borrower has income but can't sustain original payment. Equity exists to protect the lender.
**Timeline:** 60–120 days to negotiate, document, and record.
**Key rule:** Dodd-Frank applies for owner-occupied residential — need RMLO involvement (see Skill #122).
**Script angle:** "We're open to modifying the loan. Let's look at what payment works for your situation."

### Path 3 — Forbearance Agreement
Pause or reduce payments for a fixed period (3–12 months), resume plus catch-up after.

**When it works:** Borrower has a documented temporary hardship (medical, job loss) and clear path to recovery.
**Timeline:** 30 days to execute. Monitor monthly.
**Risk:** If borrower doesn't recover, you've lost more time. Only use when you believe the hardship is genuinely temporary.

### Path 4 — Deed-in-Lieu (DIL)
Borrower signs the property over to you voluntarily. Avoids foreclosure, saves time and cost.

**When it works:** Borrower has no equity (underwater), wants to walk away clean, no other liens complicate title.
**Timeline:** 30–60 days with cooperative borrower.
**Key check:** Title must be clean (no other liens the borrower can't clear). You inherit the property.
**Script angle:** "If you're ready to move on, we can make this clean. You hand us the deed, we call it done — no foreclosure on your record."

### Path 5 — Cash-for-Keys
Pay the borrower a small amount ($1,000–$5,000) to vacate the property in good condition by a specific date.

**When it works:** Property is occupied, foreclosure would take months, you want possession faster and cleaner.
**Timeline:** 2–4 weeks with cooperative occupant.
**Key terms:** Specify condition of property, move-out date, key delivery, signed release. Only release funds at key handover.
**Script angle:** "We're willing to help with moving costs if you can be out by [date] and leave the place in good shape."

### Path 6 — Foreclosure
Legal process to take the property through the court system (judicial) or trustee sale (non-judicial).

**When it works:** Borrower is uncooperative, equity justifies costs, all other paths have failed or been refused.
**Timeline:** 3–24 months depending on state. See Skill #130 for state-specific profiles.
**Cost:** Legal fees, court costs, property carrying costs. Budget $5K–$20K depending on state.
**Script angle:** None needed for the borrower — let the attorney handle it. Focus on timeline management.

## Decision Framework

```
Borrower in contact?
  → YES: Is there equity (BPO > UPB + 20%)?
    → YES: Negotiate reinstatement / modification / forbearance first
    → NO: Deed-in-lieu or cash-for-keys
  → NO: Send certified demand letter + initiate foreclosure process (parallel track)
      
Borrower wants to stay?
  → YES + has income: Loan modification
  → YES + no income: Forbearance (if temporary hardship verified)
  → NO: DIL or cash-for-keys
  
Equity situation:
  → Thin equity (LTV > 85%): Prioritize quick exit (DIL, cash-for-keys, quick foreclosure)
  → Strong equity (LTV < 70%): More flexibility — can afford longer workout or REO hold
```

## Action Plan Template (NPL — No Contact)
1. **Day 1:** Send certified demand letter (breach/cure notice) to property address + last known address
2. **Day 7:** Attempt phone contact (all known numbers), send certified letter if no response
3. **Day 14:** If no contact, have servicer/attorney send Notice of Default (state-dependent)
4. **Day 30:** Hire foreclosure attorney if no contact or no agreement
5. **Ongoing:** Continue contact attempts in parallel with foreclosure (borrowers often surface once foreclosure starts)

## Related Skills
- **Skill #130** (Note Due Diligence): State foreclosure profiles by state
- **Skill #122** (RMLO Coordination): Required for owner-occupied loan mods
- **Skill #127** (Wrap Note Default Workflow): If the note is a wrap, additional considerations apply
- **Skill #132** (Note Sale Readiness): If you decide to sell the note instead
- **Skill #121** (Note Portfolio Tracker): Update note status after resolution decision
