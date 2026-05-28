# Self-Showing Coordinator — Skill #164

## Description
Automate self-showing logistics for vacant rentals. Generate lockbox codes, prospect screening links, showing instructions, and automated follow-up sequences. Eliminates landlord presence at showings while maintaining security and lead capture.

> **Related:** Skill #163 (Market Rent Analyzer) for pricing before listing. Skill #165 (Vacancy Syndicator) for distributing the listing to platforms.

## When to Use
- Setting up self-showings on a vacant unit
- Creating prospect instructions for lockbox/smart lock access
- Generating screening pre-qual questions before showing access
- Building automated follow-up after a showing
- Tracking who showed up and scheduling next steps

## Inputs
- Property address and unit number
- Lockbox type: combo lockbox (give code), smart lock (Schlage, August, etc.), key pickup
- Showing window: available days/times (e.g., Mon–Sat 9am–6pm)
- Screening pre-qual criteria: income threshold, credit minimum, pets Y/N, move-in date
- Contact method for follow-up: email, text, or both
- Property manager name and contact for emergencies

## Outputs
- Prospect-facing showing instructions (formatted for text or email)
- Pre-qual screening link or question set
- Lockbox code and access instructions
- Automated follow-up message sequence (day 0, day 1, day 3)
- Internal showing tracker template

## Steps

### 1. Gather Inputs
Confirm address, lockbox access method, showing hours, and pre-qual criteria.

Ask if the owner has a preferred showing platform (e.g., Showdigs, Rently, Tenant Turner). If yes, route through that platform's workflow. If no, build manual self-showing flow below.

### 2. Generate Pre-Qual Screening

Before giving showing access, route prospects through a quick pre-qual. Build a 5-question screen:

```
PRE-QUAL SCREEN — [Property Address]
=====================================
1. What is your target move-in date?
2. How many people will be on the lease?
3. Do you have pets? If yes, type and weight.
4. What is your combined monthly income? (Must be 2.5–3x monthly rent)
5. Have you had an eviction in the last 5 years?

PASS criteria: Income meets threshold, no recent eviction, move-in within 30 days
FAIL criteria: Eviction in last 5 years, income below threshold

Passing applicants receive showing access. Failing applicants receive a polite decline.
```

### 3. Generate Showing Instructions

**For Combo Lockbox:**
```
SHOWING INSTRUCTIONS — [Address]
==================================
Thank you for your interest in [Address]! Here's how to schedule your self-showing:

STEP 1: Complete our 2-minute pre-qual at [link or "reply to this message with your answers above"]
STEP 2: Once approved, we'll send your lockbox code
STEP 3: Visit the property any time during our showing window:
         [Days] | [Start Time – End Time]
STEP 4: The lockbox is located [lockbox location — front door knob, key box on railing, etc.]
STEP 5: Enter code [XXXX] to retrieve the key
STEP 6: Lock up and replace the key before leaving

Questions? Contact [PM Name] at [phone/email].
We'll follow up with you within 24 hours of your showing.
```

**For Smart Lock (Schlage / August / etc.):**
```
SHOWING INSTRUCTIONS — [Address]
==================================
We use smart lock technology for self-showings. Here's the process:

STEP 1: Complete our pre-qual [link or "reply with answers above"]
STEP 2: You'll receive a time-limited access code valid for [X hours]
STEP 3: Enter the 6-digit code on the keypad at the front door during your showing window:
         [Days] | [Start Time – End Time]
STEP 4: The code expires after your showing window — no key to return

Note: Your entry is logged for security. Only the person who requested access should enter.
```

### 4. Lockbox Code Strategy

**Security rules:**
- Never use a static code that never changes. Rotate every 2–3 weeks minimum.
- For combo lockboxes with no smart rotation: change code after each lease-up
- For smart locks: generate time-limited codes (1–4 hour windows); most platforms do this automatically
- Log all access codes issued in the showing tracker (see Step 6)

**Suggested code format:**
- Not birthday, address, or "1234"
- 4–6 digit random: generate with: `python3 -c "import random; print(random.randint(1000,9999))"`

### 5. Automated Follow-Up Sequence

Send these messages after a prospect completes a showing:

**Day 0 (immediately after showing window closes):**
```
Hi [Name] — thanks for checking out [Address] today! 

Quick questions:
1. What did you think?
2. Are you ready to apply?

We typically receive multiple applications — applying early helps. [Application link]

Let me know if you have questions — [PM Name]
```

**Day 1 (if no response):**
```
Hi [Name] — just checking in on [Address]. 

Still available. Application takes about 10 minutes: [link]

Happy to answer any questions. — [PM Name]
```

**Day 3 (final follow-up):**
```
Hi [Name] — last check-in on [Address].

We have [X] applications in review and will make a decision by [date].

If you're still interested, apply here: [link]

After [date] this unit will be off-market. — [PM Name]
```

### 6. Showing Tracker

Provide a simple tracking table for the owner/PM to log showings:

```
SHOWING LOG — [Address]
=========================
Date      | Prospect Name   | Phone       | Email            | Pre-Qual | Showed | Applied | Notes
----------|-----------------|-------------|------------------|----------|--------|---------|-------
[Date]    | [Name]          | [Phone]     | [Email]          | Pass/Fail| Y/N    | Y/N     |
```

Log every showing. Review after 7–10 days. If 5+ showings with 0 applications: price may be too high or property condition is an issue.

### 7. Output Summary Block

```
SELF-SHOWING SETUP — [Address]
=================================
Showing Window: [Days] | [Hours]
Access Method:  [Combo Lockbox / Smart Lock / Key Pickup]
Current Code:   [XXXX] (rotate [date])
Pre-Qual Link:  [link or manual]
Application:    [link]
Follow-up:      3-message sequence loaded

PM Contact:     [Name] | [Phone] | [Email]
Emergency Only: Do not disturb unless emergency
```

## Platform Options (If Using Self-Showing Software)

| Platform      | Cost       | Best For                        | Smart Lock? |
|---------------|------------|---------------------------------|-------------|
| Tenant Turner | $25–75/mo  | Full automation + ID verify     | Yes         |
| Rently        | $30–80/mo  | Large portfolio, smart locks    | Yes         |
| Showdigs      | Per-showing| Agent-assisted or self-showing  | No          |
| ShowMojo      | $30–60/mo  | Scheduling automation           | No          |
| Manual        | Free       | 1–3 units; low volume           | N/A         |

For portfolios of 3+ units running vacancy at any given time, a platform pays for itself in landlord time saved.

## Security Rules
- Always require pre-qual before giving access — no exceptions
- Log every code issued and every showing
- Change lockbox codes between tenants
- For smart locks: use time-limited codes only; never permanent codes for prospects
- If property is in a high-crime area: require ID submission before code is issued

## Rules of Thumb
- Self-showings work best for units in good condition — a rough unit shown without context loses applicants
- Include a brief "what to notice" guide in the showing instructions: updated kitchen, new flooring, etc.
- The faster you respond to post-showing interest, the higher your conversion rate
- Price is right when you're getting 2–5 showings/week. Zero showings = price issue or marketing issue.
