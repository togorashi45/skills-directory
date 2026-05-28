---
name: change-order-manager
description: Track and approve change orders with cost impact analysis. Use when a contractor requests additional work or changes scope mid-rehab. Logs change orders, calculates budget impact, flags approval status, and keeps a running total against original budget.
---

# Change Order Manager — Skill #62

Change orders will happen. The question is whether you manage them or they manage you. This skill logs every scope change, calculates the real cost impact, and keeps your contractor accountable to what's approved.

## What This Skill Does

- Logs change order requests from contractors
- Calculates cumulative budget impact
- Tracks approval status (Pending / Approved / Denied / Modified)
- Compares running total vs. original budget
- Generates a change order log for records and disputes

---

## The Problem

Most budget overruns aren't from bad estimates — they're from death-by-change-order. A contractor "discovers" something, mentions it casually, keeps working, and hands you a bigger invoice. This skill creates a paper trail and forces approval before work proceeds.

---

## Usage

### Log a New Change Order

Tell Marcus:
> "Log a change order for 123 Main St. Contractor: Ramirez Plumbing. Issue: Found corroded drain lines under slab, need to re-route. Extra cost: $1,800. They want approval to proceed."

Marcus records:
- CO number (auto-incremented)
- Date submitted
- Property
- Contractor
- Description of change
- Reason (discovered condition / owner request / design change / code requirement)
- Amount requested
- Status: Pending Approval

### Approve or Deny

> "Approve CO #3 for 123 Main St, but negotiate down to $1,400"

Marcus updates:
- Status → Approved
- Approved amount: $1,400
- Notes: Negotiated from $1,800

### Get a Budget Impact Summary

> "What's the current change order total for 123 Main St?"

Marcus outputs:
- Original contract amount
- Total approved change orders
- Pending change orders (not yet approved)
- Revised contract total
- % over/under original budget

---

## Change Order Log Format

```
CHANGE ORDER LOG — 123 Main St, Lubbock TX
Original Contract: $42,000
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

CO #1 | Apr 3 | Status: APPROVED
  Contractor: ABC Demo Co
  Issue: Asbestos tile found under carpet — requires abatement
  Requested: $2,200 | Approved: $2,200
  Reason: Discovered condition

CO #2 | Apr 8 | Status: APPROVED  
  Contractor: Ramirez Plumbing
  Issue: Corroded drain lines under slab
  Requested: $1,800 | Approved: $1,400
  Reason: Discovered condition | Note: Negotiated down

CO #3 | Apr 12 | Status: PENDING
  Contractor: Johnson Electric
  Issue: Panel upgrade required by code — inspector flagged
  Requested: $3,100 | Approved: —
  Reason: Code requirement

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Approved COs:  +$3,600
Pending COs:   +$3,100 (not yet approved)
Revised Total: $45,600 (8.6% over budget)
```

---

## Approval Rules

**Approve immediately (standard):**
- Code-required changes (inspector flagged)
- Safety issues (gas leak, structural failure, mold)
- Changes that unblock critical path

**Negotiate before approving:**
- "Discovered" conditions over $500 (get 2nd opinion or competing bid)
- Scope upgrades initiated by contractor ("while we're in there...")

**Deny:**
- Work already included in original scope
- Upgrades you didn't request
- Changes that don't add ARV or value

---

## Change Order Request Template

When a contractor requests a change order, they should provide:

```
CHANGE ORDER REQUEST

Property: ________________
Contractor: ______________
Date: ___________________
CO #: ___________________

Description of Change:
_________________________________

Reason for Change:
□ Discovered condition  □ Owner request  □ Code requirement  □ Design change

Original Scope Reference: ________________
Materials Cost: $________
Labor Cost: $________
Total Requested: $________

Contractor Signature: _____________ Date: _____
Owner Approval: _________________ Date: _____
```

---

## Red Flags

Watch for these contractor patterns:

- **"While we're in there..."** — Scope creep. Ask if it was in the original bid.
- **Verbal change orders** — Never approve verbally. Always in writing first.
- **Starting work before approval** — If they proceed without approval, you're not obligated to pay.
- **Vague descriptions** — "Additional materials needed" is not a change order. Require specifics.
- **Stacking small COs** — $300 here, $200 there adds up fast. Track every one.

---

## Dispute Protection

A proper change order log protects you if a contractor claims non-payment or disputes the scope. 

Key rules:
1. Never approve verbally — always in writing (text is fine, email better)
2. Get itemized breakdowns (labor + materials) for anything over $500
3. Note who approved, when, and for what amount
4. Keep change orders on file for at least 3 years
