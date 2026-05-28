# Skill: Decision Framework Assistant (#113)

## Description
Helps Jake make hard decisions faster. Takes a real decision, applies a structured framework, surfaces tradeoffs he might be missing, and outputs a recommendation with clear reasoning. Not a magic 8-ball — a thinking partner that forces rigor.

## When to Use
- Stuck on a business decision (hire/don't hire, take deal/pass, build/buy)
- Evaluating two or more options that seem close
- About to make a big, irreversible move and want to pressure-test it
- After a gut decision — use as a post-decision logic check
- Before presenting an option to a partner or investor

## Inputs
- The decision to make (plain English description)
- Options being considered (2+ choices)
- Known constraints (budget, timeline, risk tolerance)
- Optional: what outcome matters most

## Outputs
- Structured breakdown of each option
- Key criteria scored per option
- Recommendation with rationale
- Key risk or assumption that could flip the recommendation
- Reversibility score (can you undo this if wrong?)

## Decision Frameworks Available

### 1. REI Operator Framework (default for deal decisions)
Evaluates: Cash flow impact, equity position, deal risk, timeline, opportunity cost

### 2. Business Builder Framework (for RE Reset / consulting decisions)
Evaluates: Revenue potential, time cost, brand alignment, leverage (does it scale?), urgency

### 3. Hire/Fire Framework (for people decisions)
Evaluates: Role criticality, candidate fit, cost vs. value, cultural impact, risk of doing nothing

### 4. Buy/Build/Partner Framework (for systems and tools)
Evaluates: Build time, cost, control, maintenance burden, speed to value

### 5. Simple 2x2 (for any decision)
Axes: High/Low Effort × High/Low Impact → quadrant recommendation

## How It Works

### Step 1 — Clarify the Decision
If the decision is vague, ask one clarifying question to sharpen it. Get to: "The specific choice is between X and Y."

### Step 2 — Select the Framework
Pick the most relevant framework based on the decision type, or use multiple if needed.

### Step 3 — Score the Options
For each criterion, rate each option 1-5. Show the math.

### Step 4 — Output the Analysis
Format:

```
DECISION: [Name the exact decision]
FRAMEWORK: [Which one applied]

OPTION A: [Name]
- [Criterion 1]: [score/5] — [one-line rationale]
- [Criterion 2]: [score/5] — [one-line rationale]
- Total: [X/25]

OPTION B: [Name]
- [Criterion 1]: [score/5] — [one-line rationale]
- [Criterion 2]: [score/5] — [one-line rationale]
- Total: [X/25]

RECOMMENDATION: [Option A/B/Neither] — [2-3 sentence rationale]

REVERSIBILITY: [High / Medium / Low] — [why]
KEY ASSUMPTION: If [assumption] turns out to be wrong, [Option X] wins instead.

WHAT I WOULD DO: [Straight answer in plain English]
```

## Example Prompts
- "Help me decide whether to hire a full-time acquisition manager or use a contractor."
- "I'm deciding between a Sub-To deal at $320K or a straight wholesale at $15K assignment fee. Help me think through it."
- "Should I build a custom CRM or stick with GHL?"
- "I'm considering firing [team member]. Help me think through this clearly."
- "Quick 2x2: should I launch the RE Reset course now or wait 3 months?"

## Rules
- Always give a clear recommendation. "It depends" is not an answer — it's a dodge.
- State the key assumption that could flip the decision. Every recommendation has one.
- Reversibility matters. Flag irreversible decisions explicitly — they need more confidence before acting.
- If Jake's framing of the decision is wrong (XY problem), say so before running the framework.
- Keep the output scannable. Decisions need to move, not marinate.
