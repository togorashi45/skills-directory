---
name: contractor-scorecard
description: Score and track contractors after a rehab project. Rate on quality, reliability, communication, pricing, and professionalism. Builds a scored contractor database you can reference before hiring. Use when closing out a project, deciding whether to rehire a sub, or comparing bids from multiple contractors.
---

# contractor-scorecard

Rate contractors after each project using a consistent rubric. Build a scored database over time so you always know who to call (and who to avoid) before the next job.

## When to Use

- After any contractor finishes their scope of work
- Before deciding whether to use a contractor again
- When comparing multiple bids — check historical scores first
- When a partner or team member asks "who do you use for [trade]?"

## Scoring Rubric (100 Points Total)

| Category | Weight | What You're Scoring |
|----------|--------|---------------------|
| Quality of Work | 30 pts | Craftsmanship, finishes, code compliance, punch list items |
| Reliability / Schedule | 25 pts | Showed up when said, finished on time, no disappearing acts |
| Communication | 20 pts | Responsive, proactive updates, clear about problems |
| Pricing / Value | 15 pts | Came in on budget, no surprise change orders, fair pricing |
| Professionalism | 10 pts | Clean jobsite, respectful, handled problems well |

### Scoring Scale (Per Category)
- **Excellent** = full points (e.g., 30/30 for Quality)
- **Good** = 80% (e.g., 24/30)
- **Acceptable** = 60% (e.g., 18/30)
- **Poor** = 30% (e.g., 9/30)
- **Unacceptable** = 0 (e.g., 0/30)

### Interpretation
| Total Score | Rating | Rehire? |
|-------------|--------|---------|
| 90-100 | ⭐⭐⭐⭐⭐ A+ | Always — call first |
| 80-89 | ⭐⭐⭐⭐ A | Yes — reliable |
| 70-79 | ⭐⭐⭐ B | Conditionally — depends on job type |
| 60-69 | ⭐⭐ C | Probably not — too risky |
| Below 60 | ⭐ D/F | No — do not use again |

## Inputs Required

Ask the user for:
1. **Contractor name, trade, and company**
2. **Project address and date**
3. **Scope they completed and contract amount**
4. **Rating in each category (1-10 scale or Excellent/Good/Acceptable/Poor)**
5. **Any standout positives or negatives**

## AI Prompt Template

```
You are a construction project manager rating a contractor after project completion.

CONTRACTOR: [Name]
TRADE: [Electrical / Plumbing / HVAC / GC / Tile / Flooring / Paint / etc.]
COMPANY: [Company name if applicable]
CONTACT: [Phone/email]
PROJECT: [Address]
DATE COMPLETED: [Date]
CONTRACT AMOUNT: [$]
FINAL AMOUNT: [$] (note any change orders)

RATINGS (rate each 1-10):
Quality of Work: [1-10] — Notes: [what was good/bad]
Reliability/Schedule: [1-10] — Notes: [on time? showed up?]
Communication: [1-10] — Notes: [responsive? proactive?]
Pricing/Value: [1-10] — Notes: [change orders? surprises?]
Professionalism: [1-10] — Notes: [clean? courteous? problem-solving?]

STANDOUT MOMENTS:
Positives: [what they did well]
Negatives: [issues, red flags, problems]

Calculate the weighted score and provide:
1. Total score out of 100
2. Letter grade and rehire recommendation
3. 2-3 sentence summary for future reference
4. Best use case (what type of job are they ideal for?)
5. Red flags to watch for if you do use them again
```

## Output Format

```
CONTRACTOR SCORECARD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Name:       [Full Name]
Company:    [Company Name]
Trade:      [Trade]
Phone:      [###-###-####]
Email:      [email]
Location:   [City, State]

PROJECT RECORD
Property:   [Address]
Date:       [Month Year]
Scope:      [Brief description]
Contract:   $[amount]
Final Cost: $[amount] ([+/- $ change orders])

SCORES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Quality of Work     [##]/30  — [one-line note]
Reliability         [##]/25  — [one-line note]
Communication       [##]/20  — [one-line note]
Pricing/Value       [##]/15  — [one-line note]
Professionalism     [##]/10  — [one-line note]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TOTAL SCORE:        [##]/100  ⭐⭐⭐⭐⭐

SUMMARY
[2-3 sentence honest assessment for future reference]

BEST FOR: [Type of job — e.g., "straightforward electrical on B-class flips"]
AVOID FOR: [Type of job — e.g., "high-finish work or tight timelines"]

REHIRE DECISION: [YES / CONDITIONALLY / NO]
IF CONDITIONALLY: [What to watch for / negotiate upfront]
```

## Contractor Database (Tracking Template)

Maintain a running log at `workspace/data/contractor-database.md`:

```
# Contractor Database
Last Updated: [Date]

## ⭐⭐⭐⭐⭐ A+ TIER (Always call first)
| Name | Trade | Phone | Score | Last Used | Notes |
|------|-------|-------|-------|-----------|-------|
| [Name] | Electrical | 806-xxx-xxxx | 94/100 | Jan 2026 | Fast, clean, pulls own permits |

## ⭐⭐⭐⭐ A TIER (Reliable)
| Name | Trade | Phone | Score | Last Used | Notes |

## ⭐⭐⭐ B TIER (Conditional)
| Name | Trade | Phone | Score | Last Used | Notes |

## ❌ DO NOT USE
| Name | Trade | Phone | Score | Reason |
```

## Scripts

### Python — Score Calculator

Save as `scripts/score_contractor.py`:

```python
#!/usr/bin/env python3
"""
Contractor Scorecard Calculator
Usage: python3 score_contractor.py
"""

WEIGHTS = {
    "Quality of Work": 30,
    "Reliability / Schedule": 25,
    "Communication": 20,
    "Pricing / Value": 15,
    "Professionalism": 10,
}

def score_to_pct(rating: int) -> float:
    """Convert 1-10 rating to percentage."""
    return min(max(rating, 1), 10) / 10

def calculate_score(ratings: dict) -> dict:
    total = 0
    breakdown = {}
    for category, weight in WEIGHTS.items():
        rating = ratings.get(category, 5)
        pct = score_to_pct(rating)
        points = round(weight * pct, 1)
        breakdown[category] = {"rating": rating, "weight": weight, "points": points}
        total += points

    grade = "A+" if total >= 90 else "A" if total >= 80 else "B" if total >= 70 else "C" if total >= 60 else "F"
    rehire = "YES" if total >= 80 else "CONDITIONALLY" if total >= 70 else "NO"

    return {"total": round(total, 1), "grade": grade, "rehire": rehire, "breakdown": breakdown}

if __name__ == "__main__":
    print("=== Contractor Scorecard Calculator ===\n")
    name = input("Contractor name: ")
    trade = input("Trade: ")
    
    ratings = {}
    for category in WEIGHTS:
        while True:
            try:
                r = int(input(f"{category} (1-10): "))
                if 1 <= r <= 10:
                    ratings[category] = r
                    break
                print("Enter a number 1-10")
            except ValueError:
                print("Enter a number 1-10")

    result = calculate_score(ratings)
    print(f"\n{'='*40}")
    print(f"CONTRACTOR: {name} | TRADE: {trade}")
    print(f"{'='*40}")
    for cat, data in result["breakdown"].items():
        print(f"  {cat:<25} {data['points']:>5}/{data['weight']} pts  (rated {data['rating']}/10)")
    print(f"{'='*40}")
    print(f"  TOTAL SCORE:              {result['total']:>5}/100")
    print(f"  GRADE:                    {result['grade']}")
    print(f"  REHIRE:                   {result['rehire']}")
    print(f"{'='*40}")
```

## Quick Rating Guide

**Quality of Work (30 pts)**
- 10: Flawless. No punch list items. Inspectors love them.
- 8: One or two minor touch-ups. Work holds up.
- 6: Several punch list items but fixed them.
- 4: Had to redo work. Lots of callbacks.
- 1-2: Work failed inspection or had to be redone by someone else.

**Reliability / Schedule (25 pts)**
- 10: Always there when said. Finished early or on time.
- 8: Minor delays, communicated them proactively.
- 6: Some delays, needed follow-up to get back on site.
- 4: Disappeared for days, excuses, slow.
- 1-2: Walked off job, never finished, had to find someone else.

**Communication (20 pts)**
- 10: Answers calls/texts quickly. Tells you about problems before they blow up.
- 8: Usually responsive. Occasional delay.
- 6: Slow to respond but reachable.
- 4: Hard to reach. You're always chasing them.
- 1-2: Ghosted, or only communicates when they want money.

**Pricing / Value (15 pts)**
- 10: Bid was accurate. Zero surprise change orders. Fair price.
- 8: One minor change order, legitimate reason.
- 6: Change orders but mostly justified.
- 4: Consistently finding reasons to charge more. Nickel-and-dime.
- 1-2: Lowballed bid then inflated it. Major surprises.

**Professionalism (10 pts)**
- 10: Clean jobsite. Polite with neighbors/team. Handled problems maturely.
- 8: Generally professional, minor issues.
- 6: Acceptable but some complaints.
- 4: Left messes, hard to work with, conflict.
- 1-2: Caused problems, unprofessional behavior, had to be removed.

## Usage Notes

- Score every contractor, every project — even good ones. You need data.
- Update the contractor database after each project closes.
- Share top-tier contractors with your investor network (goodwill + referral tracking).
- Red-flag contractors should be noted with specifics — "slow" is too vague; "disappeared for 8 days on a 3-day electrical job, required daily texts to return" is useful.
