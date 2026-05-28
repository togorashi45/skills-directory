# Rent Late Reminder Escalation System — Skill #145

## Description
A tiered escalation system for late rent that automatically adjusts tone and urgency based on how many days past due the tenant is. Day 2 is friendly. Day 5 is firmer with a late fee notice. Day 10 is a formal demand. Day 15 escalates to the PM for eviction consideration. The goal is consistent, professional communication that protects the relationship early and protects the asset later.

## When to Use
- Rent is past due and no payment has been received
- Setting up an automated late rent communication workflow
- Standardizing your PM team's collection process
- Reducing time spent chasing late payments

## Inputs
- Tenant name and unit address
- Rent amount due
- Due date
- Day number (how many days past due)
- Late fee amount and when it kicks in (per lease)
- State
- Previous communication history (any partial payments, conversations, payment plan in place?)
- PM contact info

## Outputs
- Correct tier letter/text/email based on days past due
- Formal eviction notice instructions (Day 15+)
- Communication log template for PM records

## Escalation Tiers

---

### TIER 1 — Day 2 Past Due: Friendly Reminder
**Tone:** Warm. Assumes it was an oversight.

**Email:**
```
Subject: Quick reminder — [MONTH] rent at [ADDRESS]

Hi [TENANT NAME],

Just a quick heads-up — we haven't received your rent payment of $[AMOUNT] for [MONTH], 
which was due on [DATE].

If you've already sent it, please disregard this message. If not, you can pay here:
[PAYMENT LINK]

Your grace period runs through [GRACE DATE]. After that, a late fee of $[AMOUNT] 
applies per your lease agreement.

Let us know if you have any questions.

[PM NAME] | [CONTACT]
```

**Text version:**
```
Hi [NAME], just a reminder that [MONTH] rent of $[AMOUNT] was due [DATE]. 
Pay here: [LINK] — grace period ends [GRACE DATE]. Let me know if you have questions.
```

---

### TIER 2 — Day 5 Past Due: Late Fee Notice
**Tone:** Professional, matter-of-fact. Grace period over. Late fee is now owed.

**Email:**
```
Subject: Late Rent Notice — [MONTH] at [ADDRESS] — Late Fee Applied

Hi [TENANT NAME],

Your rent payment of $[AMOUNT] for [MONTH] is now [X] days past due.

Per Section [X] of your lease, a late fee of $[LATE FEE] has been applied. 
Your current balance is:

  Base Rent:   $[RENT]
  Late Fee:    $[LATE FEE]
  TOTAL DUE:   $[TOTAL]

Please remit payment immediately via [PAYMENT LINK/METHOD].

If you are experiencing a financial hardship, please call me directly at [PHONE] 
before [DATE + 3 days] to discuss options. Communication is important — silence 
makes this harder to resolve for everyone.

[PM NAME] | [CONTACT]
```

---

### TIER 3 — Day 10 Past Due: Formal Demand
**Tone:** Formal. No ambiguity. Legal language included.

**Email / Letter:**
```
[DATE]

RE: FORMAL DEMAND FOR PAYMENT — [PROPERTY ADDRESS]

Dear [TENANT NAME],

This letter constitutes a formal demand for payment of unpaid rent under your 
lease agreement dated [LEASE DATE] for the property located at [ADDRESS].

AMOUNT CURRENTLY DUE:
  Rent for [MONTH]:        $[RENT]
  Late Fee(s):              $[LATE FEE]
  TOTAL OUTSTANDING:        $[TOTAL]

You have [X] days from the date of this letter to pay the amount in full or 
vacate the premises. Failure to do so will result in the initiation of formal 
eviction proceedings in accordance with [STATE] law.

Payment must be made via [ACCEPTED METHODS ONLY — no partial payments accepted 
at this stage unless a formal payment plan has been agreed to in writing].

This is a serious matter. Please contact [PM NAME] immediately at [PHONE/EMAIL].

[PM NAME]
[COMPANY NAME]
[DATE]
```

---

### TIER 4 — Day 15+: PM Escalation — Eviction Consideration
**Action for PM:** Do not send another letter. Make a decision.

**Decision Framework:**
```
Before initiating eviction, confirm:

1. Have you had a direct conversation with the tenant in the last 5 days?
   YES → Is a payment plan in place with written agreement? If yes, hold.
   NO → Proceed to notice.

2. Is this tenant otherwise in good standing (first time late, long history)?
   YES → One more direct call before Notice to Vacate.
   NO (pattern offender) → Proceed to notice immediately.

3. What is the current outstanding balance including all fees?
   Under $500 → Small claims may be faster/cheaper than formal eviction.
   Over $500 → Formal eviction process.

STATE EVICTION NOTICE REQUIRED (per state law):
[See state-specific notice requirements below]

NEXT STEP: Prepare [3/5/10]-Day Notice to Vacate using the re-eviction-notice skill.
```

## State Notice Reference

| State | Notice Type | Days Required |
|---|---|---|
| Texas | Notice to Vacate | 3 days |
| California | Pay or Quit | 3 days |
| Florida | Pay or Quit | 3 days |
| Colorado | Demand for Compliance | 10 days |
| Arizona | Pay or Quit | 5 days |
| Georgia | Demand for Payment | 7 days |
| Tennessee | Pay or Quit | 14 days |

Always verify with your property's attorney before serving notice.

## Communication Log Template

```
LATE RENT COMMUNICATION LOG
Tenant: [NAME] | Unit: [ADDRESS] | Month: [MONTH]
Amount Due: $[AMOUNT]

Date | Day Past Due | Method | Sent By | Response
---- | ------------ | ------ | ------- | --------
[DATE] | Day 2 | Email | [NAME] | [No response / Called back / etc.]
[DATE] | Day 5 | Email + Text | [NAME] | [Response]
[DATE] | Day 10 | Certified Letter | [NAME] | [Response]
[DATE] | Day 15 | PM Review | [PM] | [Decision: eviction / payment plan / hold]

Payment Plan Agreement (if applicable):
  Date: ___ | Amount: $___/mo | Start: ___ | Signed: Y/N
  
Notes:
_________________________________________________
```

## Setup Notes
- This can be loaded into GHL as a contact-level automation triggered by "Rent Late" tag
- Tier 1 and Tier 2 can be SMS + email; Tier 3 must be email or certified letter
- Always BCC yourself and save to the tenant's property management file
- Do NOT accept partial payments at Tier 3 unless you have a signed payment plan — it may reset the eviction clock in some states
- Pair with Skill #144 Rent Delinquency Predictor to catch at-risk tenants before Day 1

## Related Skills
- #144 Rent Delinquency Predictor
- `skills/rent-collection/SKILL.md`
- `skills/re-eviction-notice/SKILL.md`
- `skills/tenant-communication-bot/SKILL.md`
