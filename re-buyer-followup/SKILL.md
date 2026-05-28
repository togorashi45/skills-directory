# Skill: Buyer Follow-Up Manager — TC Role (#106)

## Description
After an offer is received: tracks repair requests, extension negotiations, closing milestones, and keeps the deal moving to close. Acts as an AI transaction coordinator (TC) for the buyer side of wholesale and flip deals.

## When to Use
- Offer accepted — deal is now under contract
- Managing the inspection-to-close pipeline
- Buyer requests repairs, extensions, or credits
- Need to track closing milestones and deadlines
- Multiple deals under contract simultaneously

## How It Works

### Step 1 — Deal Under Contract Setup
When an offer is accepted, create a deal tracking record:

```
DEAL UNDER CONTRACT — [Address]
Buyer: [Name] | Contact: [phone, email]
Offer price: $[price]
EMD: $[amount] — Due: [date] — Received: ☐
Inspection deadline: [date]
Financing contingency: [date] (or N/A for cash)
Appraisal contingency: [date] (or N/A)
Closing date: [date]
Title company: [name, contact]
Buyer's agent: [name, contact] (if applicable)
Lender: [name, contact] (if applicable)
```

### Step 2 — Milestone Tracking

Track every critical deadline and proactively manage:

| Milestone | Deadline | Status | Action |
|---|---|---|---|
| EMD received | Day 1–3 | ☐ | Confirm with title company. If not received by deadline, send reminder. |
| Inspection scheduled | Day 3–7 | ☐ | Follow up if not scheduled by Day 3. |
| Inspection completed | Day 7–10 | ☐ | Request report copy. Prepare for repair negotiation. |
| Repair request received | Day 7–12 | ☐ | Review, categorize, prepare response. |
| Repair negotiation resolved | Day 10–15 | ☐ | Signed amendment or credit agreement. |
| Appraisal ordered | Day 7–14 | ☐ | Follow up with lender. If cash, N/A. |
| Appraisal received | Day 14–21 | ☐ | Review value. If low, prepare negotiation strategy. |
| Financing approval | Day 21–30 | ☐ | Follow up with lender. Clear to close letter. |
| Final walkthrough | Day -2 to -1 | ☐ | Schedule with buyer. Confirm property condition. |
| Closing | [Date] | ☐ | Confirm time, location, funds wired, docs ready. |

### Step 3 — Repair Request Handling

When buyer submits repair requests after inspection:

**Categorize each item:**
- 🔴 **Safety/Structural** — Must address (electrical, foundation, roof leak, mold). These kill deals.
- 🟡 **Functional** — Should consider (HVAC, plumbing, appliance issues). Negotiate credit vs. fix.
- 🟢 **Cosmetic** — Push back (paint, minor wear, landscaping). Buyer knew condition at offer.

**Response Strategy:**
```
REPAIR REQUEST RESPONSE — [Address]

Items buyer requested: [X]
Our recommendation:

AGREE TO FIX:
- [Item] — Safety issue, fix before closing. Est. cost: $[X]

OFFER CREDIT IN LIEU:
- [Item] — $[X] credit at closing (cheaper than coordinating repair pre-close)

DECLINE:
- [Item] — Cosmetic/known condition at time of offer. No adjustment.

TOTAL PROPOSED CREDIT: $[X]
vs. Buyer's total request: $[Y]
Savings: $[Z]
```

### Step 4 — Extension Request Handling

When buyer asks for closing extension:

**Evaluate:**
- Why? (financing delay, appraisal issue, personal reason)
- How long? (3 days vs. 30 days — very different impact)
- What's your cost? (holding costs × extension days)
- Leverage: Who needs this deal more right now?

**Response options:**
1. **Grant free extension** (if minor, buyer is solid, and deal is strong)
2. **Grant with per-diem fee** (holding cost × days = fair compensation)
3. **Grant with price adjustment** (if delay is buyer's fault, reduce price for your added cost)
4. **Decline** (if buyer is stalling, fishing, or the deal is falling apart)

### Step 5 — Proactive Communication Cadence

| When | Action |
|---|---|
| Day of contract | Send "Welcome to the deal" message with timeline and key contacts |
| 48h before each deadline | Reminder to buyer/buyer's agent: "Inspection deadline is [date]" |
| After inspection | "How did the inspection go? Send us the report when ready." |
| After repair negotiation | Confirm signed amendment in writing |
| 1 week before close | "Closing is [date] at [location]. Please confirm wire/cashier's check amount with title." |
| 48h before close | "Final walkthrough is scheduled for [date/time]. Any questions before closing?" |
| Day of close | "Closing today! Here's the timeline: [time, location, what to bring]." |
| After close | "Congrats on the purchase! We'll keep you in the loop on future deals." |

### Step 6 — Deal Status Dashboard

```
ACTIVE DEALS — [Date]

1. 123 Elm St — Buyer: Mike Chen — Close: 04/15
   Status: ✅ Inspection complete | 🟡 Repair negotiation in progress
   Next action: Respond to repair request by 03/28
   Days to close: 18

2. 456 Oak Ave — Buyer: Sarah Thompson — Close: 04/22
   Status: ✅ Under contract | ☐ Inspection not yet scheduled
   Next action: Follow up on inspection scheduling (Day 3)
   Days to close: 25
   ⚠️ Alert: EMD not yet received (Day 2 of 3)

3. 789 Pine Dr — Buyer: David Rodriguez — Close: 04/30
   Status: ✅ Clear to close | ☐ Final walkthrough pending
   Next action: Schedule final walkthrough for 04/28
   Days to close: 33
```

## Inputs
- Accepted offer details (price, terms, contingencies, dates)
- Buyer and agent contact info
- Title company info
- Inspection report (when received)
- Communication history

## Outputs
- **Milestone tracker** with deadlines and status
- **Repair negotiation responses** with categorized items
- **Proactive reminders** for upcoming deadlines
- **Deal status dashboard** for all active deals
- **Communication templates** for each stage

## GHL Integration
```bash
# Update opportunity stage
PATCH /opportunities/{opp_id}
{"stageId": "UNDER_CONTRACT"}

# Log milestone
POST /contacts/{contact_id}/notes
{"body": "TC Update: Inspection complete. Repair request under review."}

# Set task reminder
POST /contacts/{contact_id}/tasks
{"title": "EMD deadline - [address]", "dueDate": "[date]"}
```

## Notes
- The TC role is where most amateur wholesalers/flippers lose deals. Contract-to-close is a minefield.
- Always get agreements in writing. Verbal doesn't count.
- "Time kills deals" — every delay increases the chance of buyer's remorse, financing issues, or market shifts.
- Keep the buyer's agent happy. They're your ally in getting this to close.
- If a deal is going sideways, flag to Jake immediately. Don't try to save it alone.
