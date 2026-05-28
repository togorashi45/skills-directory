---
name: draw-schedule-manager
description: Create and manage contractor draw schedules tied to project milestones for real estate rehabs. Use when setting up payment milestones for a rehab project, tracking contractor draws, verifying milestone completion before releasing funds, or managing a draw schedule with a hard money lender. Triggers on: draw schedule, contractor payments, milestone payments, rehab draws, release funds, hard money draw, construction draw, payment schedule contractor.
---

# Draw Schedule Manager

Create milestone-based payment schedules for rehab projects and track draw releases.

## What This Skill Does

1. **Generate a draw schedule** from a rehab budget and scope of work
2. **Track milestone completion** — log what's done before approving payment
3. **Format a lender draw request** — standard format for hard money / private lenders
4. **Calculate retainage** and final payment release

## Draw Schedule Principles

- **Never pay for work not done.** All draws are milestone-triggered, not time-triggered.
- **Hold 10% retainage** until punch list complete and final lien waiver signed.
- **Typical number of draws:** 4–6 for most rehabs; more draws = more control but more admin.
- **Mobilization draw:** Maximum 10% upfront, or $1,000–2,000 for smaller jobs.

## Draw Schedule Template

```
DRAW SCHEDULE — [Address] — [Contractor Name]
Total Contract: $XX,XXX | Retainage (10%): $X,XXX | Net Contract: $XX,XXX

Draw  Milestone / Trigger                    % of Net   Amount    Status
────────────────────────────────────────────────────────────────────────
#1    Mobilization (signed contract)          10%        $X,XXX    ☐ Pending
#2    Demo complete, rough-ins started         20%        $X,XXX    ☐ Pending
#3    Rough-ins complete (passed inspection)  25%        $X,XXX    ☐ Pending
#4    Drywall hung and primed, cabinets in    20%        $X,XXX    ☐ Pending
#5    Paint complete, fixtures installed       15%        $X,XXX    ☐ Pending
#6    Punch list complete + lien waiver        10%        $X,XXX    ☐ Pending
      (Retainage)
────────────────────────────────────────────────────────────────────────
TOTAL:                                        100%       $XX,XXX
```

## Milestone Completion Checklist

Before releasing any draw, verify:

**Draw #1 (Mobilization)**
- [ ] Signed contract in hand
- [ ] Proof of insurance current
- [ ] Permits pulled (if required)
- [ ] Start date confirmed

**Structural / Demo Draws**
- [ ] Walk property — confirm scope matches what was demoed
- [ ] Photos of completed work
- [ ] No stop-work orders or liens filed
- [ ] Inspect rough-ins before drywall closes them in (CRITICAL)

**Rough-in Draws (Electrical / Plumbing / HVAC)**
- [ ] Inspection passed (permit card signed) OR waived in writing
- [ ] No open issues on inspection report
- [ ] Walk with contractor to confirm all scope items addressed

**Finish Draws**
- [ ] Walk room by room against punch list
- [ ] Check paint, trim, fixtures, flooring quality
- [ ] Test all outlets, switches, plumbing, HVAC

**Final Draw (Retainage)**
- [ ] Punch list 100% complete
- [ ] Final unconditional lien waiver signed
- [ ] Final inspection passed (C/O if required)
- [ ] Keys, garage codes, warranties delivered

## Hard Money Lender Draw Request Format

Some lenders require a formal draw request. Template:

```
DRAW REQUEST #[X]
Borrower: [Name] | Property: [Address] | Loan #: [XXXXX]
Draw Amount Requested: $X,XXX
Milestone Completed: [Description]
Date: [MM/DD/YYYY]

Attached:
- Photos of completed work (see attached)
- Contractor invoice
- Inspection report (if applicable)
- Updated budget-to-actual summary

Remaining budget: $XX,XXX | % Complete: [X]%
```

## Tracking a Live Project

Update the draw table as milestones complete:

```
Draw  Milestone                    Amount    Status         Date Paid
──────────────────────────────────────────────────────────────────────
#1    Mobilization                 $3,500    ✅ Paid        03/01
#2    Demo + rough-ins started     $7,000    ✅ Paid        03/14
#3    Rough-ins complete           $8,750    ⏳ Pending inspection
#4    Drywall + cabinets           $7,000    ☐ Not started
```

## Red Flags During a Draw

- Contractor asks for next draw before milestone complete — say no
- Invoice doesn't match the draw schedule amount — require reconciliation
- Contractor claims inspection waived — get it in writing from inspector
- Materials on-site don't match paid invoices — possible material diversion
