# Rent Delinquency Predictor — Skill #144

## Description
Analyze tenant payment history to surface early delinquency signals before rent goes late. Instead of reacting to a missed payment on Day 5, this skill flags at-risk tenants 30-90 days in advance using payment pattern analysis. The PM takes action (check-in call, payment plan offer) while options are still good — before the tenant is behind, stressed, and defensive.

## When to Use
- Monthly rent roll review
- Before offering a lease renewal to a borderline tenant
- When you notice a shift in a tenant's payment pattern
- Screening your portfolio for eviction risk
- Reporting to lenders or partners on portfolio health

## Inputs
- Tenant name and unit
- Payment history (minimum 6 months): date paid vs. due date, partial payments, NSF/bounced checks
- Current lease term and expiration
- Any known life changes (job change, divorce, medical issue — if shared)
- Communication history (complaints, maintenance requests, responsiveness)
- State and local eviction law context (if relevant)

## Outputs
- Risk tier: GREEN / YELLOW / RED with rationale
- Pattern analysis summary (what the data shows)
- Early warning indicators detected
- Recommended PM action (call, letter, payment plan offer, etc.)
- Predicted probability of delinquency in next 60 days (qualitative)
- Template: proactive tenant check-in script (for YELLOW tier)

## Risk Tiers

### GREEN — Low Risk
No missed or late payments in the last 6 months. Pays on time or early. No NSF events. No concerning communication patterns.
- Action: None. Monitor as normal.

### YELLOW — Elevated Risk — Act Now
One or more of the following signals detected:
- Paid on day 4-5 (grace period edge) 2+ times in last 3 months
- One NSF or partial payment in last 90 days
- Increasing days-to-pay trend (used to pay Day 1, now consistently Day 3-4)
- Major life event mentioned (job change, separation)
- Spike in maintenance/noise complaints (financial stress indicator)

Action: **Proactive check-in call this week.** Do not wait for late payment.

### RED — High Risk — Immediate Attention
One or more of the following signals detected:
- Current payment more than 3 days late
- Two or more NSF checks in last 6 months
- Partial payment accepted last month
- No response to PM communication in 2+ weeks
- Eviction history surfaced in screening (flag if not caught at intake)
- Sudden silence after previously responsive tenant

Action: **Same-day outreach. Consider payment plan conversation. Review eviction timeline for your state.**

## Payment Pattern Analysis Framework

```
ANALYZE THIS TENANT'S PAYMENT HISTORY:

Tenant: [NAME] | Unit: [ADDRESS]
Rent Due: [DAY] of each month | Rent Amount: $[AMOUNT]

Payment Log:
Month     | Date Paid | Amount    | Notes
--------- | --------- | --------- | -----
[MONTH 1] | [DATE]    | $[AMOUNT] | [On time / Late / NSF / Partial]
[MONTH 2] | [DATE]    | $[AMOUNT] |
...

Identify:
1. Average days from due date to payment (trend over time)
2. Any NSF, bounced checks, or partial payments
3. Direction of trend: improving, stable, or deteriorating
4. Any outlier months and likely cause
5. Overall risk tier: GREEN / YELLOW / RED
6. Recommended action for this tenant
```

## Proactive Check-In Script (YELLOW Tier)
```
[PM NAME] calling from [COMPANY]. Hey [TENANT NAME], just giving you a quick call — 
not about anything urgent. We've had a few tenants go through some tough spots lately 
and I just like to check in proactively. How's everything going for you?

[Listen. Let them talk.]

[If they mention anything financial:]
I appreciate you sharing that. If things ever get tight, please reach out before 
rent is due — not after. We'd rather work something out early than have it become 
a bigger issue. Have you ever heard of a payment plan arrangement?

[If nothing comes up:]
Great to hear. Rent for [MONTH] is coming up on [DATE]. All set on your end?
```

## Payment Plan Offer Template (RED Tier)
```
[TENANT NAME],

Your rent for [MONTH] was due [DATE] and we haven't received payment. I want to reach 
out before this escalates.

If you're going through a difficult time, here are options:

Option 1 — Catch-Up Plan: Pay $[AMOUNT] by [DATE] and the remaining $[AMOUNT] by [DATE].
Option 2 — Full Payment + Late Fee by [DATE + 7 days].
Option 3 — Let's talk. Call me at [PHONE] so we can find a solution.

If I don't hear from you by [DATE + 3 days], I'll need to follow the formal late 
payment procedure per your lease agreement (Section [X]).

[PM NAME] | [CONTACT INFO]
```

## State Eviction Timeline Reference
Include this as context when RED tier is flagged:

| State | Notice Required | Process Time (approx) |
|---|---|---|
| Texas | 3-Day Notice to Vacate | 3-5 weeks total |
| California | 3-Day Pay or Quit | 6-12 weeks total |
| Florida | 3-Day Notice | 3-5 weeks total |
| Colorado | 10-Day Demand | 4-6 weeks total |
| Arizona | 5-Day Notice | 3-5 weeks total |

Note: Always verify current state law. Timelines can vary by county and court backlog.

## Integration Notes
- Run monthly during rent roll review
- For AppFolio/Buildium users: export payment history CSV → paste into prompt
- Track YELLOW and RED tenants in a separate tab or Notion database
- Log all proactive check-in calls in GHL contact notes

## Related Skills
- #145 Rent Late Reminder Escalation System
- #141 Lease Renewal Automation
- #140 Tenant Communication Hub
- `skills/rent-collection/SKILL.md`
- `skills/rent-collection-tracker/SKILL.md`
- `skills/re-eviction-notice/SKILL.md`
