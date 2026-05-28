---
name: lead-auto-qualifier
description: Score and qualify inbound real estate leads against buy box criteria including motivation, timeline, equity, property condition, and location. Use when processing new leads from any source (website, phone, referrals) to determine quality, urgency, and next actions. Outputs a scored lead with recommended follow-up priority and disqualified leads with reasoning.
---

# Lead Auto-Qualifier

Qualify real estate investment leads using a systematic scoring framework that evaluates motivation, timeline, equity, condition, and location against your buy box criteria.

## When to Use

- New lead enters CRM from any source
- Batch processing imported lead lists
- Prioritizing daily follow-up queue
- Determining offer type (cash, creative, pass)

## Inputs

- Lead source (website, PPC, direct mail, referral, etc.)
- Property address
- Seller motivation (if known)
- Timeline to sell
- Property condition (if known)
- Estimated equity position
- Contact information
- Any additional notes from initial contact

## Outputs

- Lead score (0-100)
- Priority tier (Hot/Warm/Cold/Disqualified)
- Recommended next action
- Estimated offer type fit (cash/sub-to/seller finance/poor fit)
- Follow-up cadence recommendation

## Lead Scoring Framework

### Motivation (30 points max)
| Factor | Points |
|--------|--------|
| Foreclosure/Lis Pendens filed | 30 |
| Divorce proceedings | 25 |
| Inherited property (probate) | 25 |
| Job loss/relocation | 25 |
| Medical emergency | 25 |
| Tired landlord | 20 |
| Tax delinquency | 20 |
| Code violations | 15 |
| Vacant property | 15 |
| Behind on payments | 15 |
| General motivation mentioned | 10 |
| No motivation expressed | 0 |

### Timeline (20 points max)
| Factor | Points |
|--------|--------|
| Must sell within 30 days | 20 |
| 30-60 days | 15 |
| 60-90 days | 10 |
| 3-6 months | 5 |
| No timeline/no rush | 0 |
| Not looking to sell (information gathering) | -10 |

### Equity Position (25 points max)
| Factor | Points |
|--------|--------|
| 50%+ equity (owned 10+ years, low LTV) | 25 |
| 30-50% equity | 20 |
| 20-30% equity | 15 |
| 10-20% equity | 10 |
| 0-10% equity | 5 |
| Underwater/negative equity | 15* |
| Unknown | 10 |

\* Negative equity can indicate short sale or creative finance opportunity

### Property Condition (15 points max)
| Factor | Points |
|--------|--------|
| Needs major rehab (fire damage, structural) | 15 |
| Heavy rehab needed (HVAC, roof, foundation) | 12 |
| Moderate rehab needed (kitchen, baths) | 10 |
| Light cosmetic only | 8 |
| Move-in ready | 5 |
| Unknown | 7 |

### Location (10 points max)
| Factor | Points |
|--------|--------|
| In target zip codes | 10 |
| Adjacent to target area | 7 |
| Familiar area | 5 |
| Outside target area but viable | 3 |
| Outside service area | 0 |

## Priority Tiers

| Score | Tier | Action |
|-------|------|--------|
| 80-100 | Hot | Call within 2 hours, same-day appointment attempt |
| 60-79 | Warm | Call within 24 hours, schedule within 48 hours |
| 40-59 | Cold | Add to nurture sequence, check in weekly |
| 0-39 | Disqualified | Add to long-term nurture or remove |

## Offer Type Recommendations

| Scenario | Score Range | Offer Type |
|----------|-------------|------------|
| High motivation + high equity + good condition | 75+ | Cash offer (competitive) |
| High motivation + low/negative equity | 60+ | Subject-to or creative |
| Moderate motivation + high equity | 60-75 | Cash or seller finance |
| Low motivation + high equity | 40-60 | Seller finance or listing referral |
| Any motivation + major condition issues | 50+ | Cash (as-is) |

## Follow-Up Cadence

### Hot Leads (80-100)
- Immediate: Call within 2 hours
- Day 1: Text + email follow-up
- Day 2: Second call attempt
- Day 3: Final call attempt + mailer

### Warm Leads (60-79)
- Day 1: Call within 24 hours
- Day 2: Text follow-up
- Day 5: Email with market report
- Day 7: Second call attempt

### Cold Leads (40-59)
- Day 1: Welcome email
- Day 3: Text check-in
- Weekly: Market update emails
- Monthly: Call attempt

### Disqualified (0-39)
- Add to quarterly nurture campaign
- Remove from active follow-up
- Re-evaluate in 6 months

## Example Prompt

```
Qualify this lead using the Lead Auto-Qualifier framework:

Lead Source: Website form submission
Name: Sarah Johnson
Phone: (555) 123-4567
Email: sarah.j@email.com
Property Address: 1234 Oak Street, Denver, CO 80205

Notes from form:
- "Inherited my mom's house, don't want to deal with repairs"
- House has been vacant for 6 months
- Looking to sell "as soon as possible"
- Property is 40 years old, needs roof and HVAC updates
- Mortgage paid off 5 years ago

Provide:
1. Lead score (0-100) with breakdown by category
2. Priority tier (Hot/Warm/Cold/Disqualified)
3. Recommended offer type (cash/sub-to/seller finance/poor fit)
4. Next 3 follow-up actions with timing
5. Key talking points for the first conversation
```

## Scripts

### Scoring Rubric (scripts/scoring-rubric.md)
Detailed scoring guidelines with edge cases and examples for each category.

### CRM Output Formatter (scripts/crm-formatter.md)
Standard format for entering qualified leads into CRM with all scoring fields.

## Integration Notes

- Works with GHL, Podio, REISift, or any CRM with custom fields
- Score can trigger automation workflows
- Priority tier can set task urgency
- Recommended for use before seller consultation calls
