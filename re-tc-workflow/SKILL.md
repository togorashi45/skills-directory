# TC Workflow Dashboard — Skill #181

## Purpose
Transaction coordination workflow manager. Tracks deal status, deadlines, checklists, and team assignments across every open contract. Integrates with Notion and ClickUp.

## When to Use
- When a new contract is signed and needs to be entered into TC workflow
- When checking status on all open transactions
- When generating checklists for a specific deal stage
- When setting up deadline reminders for inspection, appraisal, or closing

---

## Workflow

### 1. New Transaction Intake
Collect these fields for every deal:
- Property address
- Buyer / Seller names
- Contract price
- Key dates: Effective Date, Inspection Period End, Appraisal Deadline, Financing Deadline, Closing Date
- Transaction type: Wholesale / Sub-To / Seller Finance / Traditional / Wrap / Assignment
- Title company (name + officer contact)
- TC assigned (name)
- Lender (if applicable)

### 2. Stage Definitions
| Stage | Description |
|---|---|
| Under Contract | Executed contract received, TC workflow opened |
| Inspection Active | Inspection period open |
| Title Ordered | Title search requested, awaiting results |
| Appraisal Ordered | (If applicable) appraisal scheduled |
| Clear to Close | Title clear, loan approved (if applicable) |
| Closing Scheduled | Closing time confirmed with all parties |
| Closed | Deed recorded or assignment funded |
| Dead | Deal fell through — log reason |

### 3. Standard Checklist by Stage

**Under Contract**
- [ ] Executed contract received
- [ ] Open escrow with title company
- [ ] Send intro email to all parties (use Skill #182 (tc-intro-email))
- [ ] Enter all key dates into calendar with alerts
- [ ] Upload contract to Drive / Notion deal page
- [ ] Confirm EMD wired or collected

**Inspection Active**
- [ ] Schedule inspector
- [ ] Confirm access with seller / agent
- [ ] Receive inspection report
- [ ] Review report with buyer
- [ ] Send repair requests or notice to terminate (if applicable)

**Title Ordered**
- [ ] Title search initiated
- [ ] Title commitment received
- [ ] Review for liens, clouds, encumbrances
- [ ] Curative work ordered if needed (see Skill #186 (tc-creative-finance))
- [ ] Confirm vesting (buyer entity or individual)

**Appraisal Ordered (if applicable)**
- [ ] Schedule with appraiser
- [ ] Confirm access with seller
- [ ] Receive appraisal report
- [ ] Review value vs. contract price

**Clear to Close**
- [ ] Final walkthrough scheduled
- [ ] Confirm closing figures with title
- [ ] Wire instructions verified (anti-fraud check)
- [ ] Closing disclosure reviewed

**Closing Scheduled**
- [ ] Confirm all parties have signing appointment
- [ ] Confirm funds to be wired or brought
- [ ] Send closing reminder to all parties

**Closed**
- [ ] Confirm deed recorded
- [ ] Distribute closing statement
- [ ] Archive deal file in Drive
- [ ] Log final numbers in deal tracker

### 4. Deadline Alert Logic
When dates are entered, flag:
- 48 hours before each deadline
- 7 days before closing
- Immediately when any deadline is breached

---

## Notion Integration
Create a page in the Deals database with the following properties:
- Title: `[Address] — [Type]`
- Stage (Select)
- Closing Date (Date)
- Checklist items (as sub-pages or checkbox list)
- Linked people: TC, Buyer, Seller, Title Officer

## ClickUp Integration
- Log deal in active ClickUp list for TC work
- Subtasks = checklist items
- Due dates = contract deadlines
- Assignees = TC + responsible party

---

## Prompt Template

```
You are a real estate transaction coordinator running a deal through the RE Reset TC workflow.

Deal details:
- Address: {address}
- Type: {transaction_type}
- Stage: {current_stage}
- Key dates: {dates}
- Open items: {open_checklist_items}

Generate:
1. A prioritized action list for today
2. Any overdue or at-risk items (red flags)
3. Next 3 milestones with target dates
4. A summary paragraph TC can send to Jake for a status update
```

---

## Deadline Alert Logic (from tc-deadline-tracker)

### Standard Deadline Types

| Deadline | Typical Window | Alert Trigger |
|---|---|---|
| Earnest Money Deposit (EMD) | 24–72 hours after execution | Day of + 24hr before |
| Inspection Period End | 5–15 days from effective date | 48hr before |
| Option Period End (TX) | 3–10 days from effective date | 48hr before |
| Financing Contingency | 21–30 days from effective date | 5 days before |
| Appraisal Deadline | Varies — typically 21 days | 5 days before |
| Title Commitment | 15–20 days from effective date | 5 days before |
| Survey Deadline (TX) | Per contract | 48hr before |
| HOA Deadline (TX) | Per contract | 48hr before |
| Closing Date | Per contract | 7 days, 3 days, 1 day before |
| Balloon Payment | Per note (seller finance/wrap) | 90 days, 30 days, 7 days before |
| Sub-To Loan Payment | Monthly | 5 days before due date |

### Alert Templates

**48-Hour Warning:**
> ⚠️ DEADLINE ALERT — [Property Address]
> **{Deadline Type}** is due in 48 hours: {Date}
> Action needed: {specific action}
> TC: {name} | Jake: confirm completed or request extension.

**Day-Of Alert:**
> 🚨 TODAY — [Property Address]
> **{Deadline Type}** is due TODAY: {Date}
> Confirm completion immediately or escalate.

**Overdue Alert:**
> 🔴 OVERDUE — [Property Address]
> **{Deadline Type}** was due {Date} — {X} days ago.
> Escalate to Jake. Possible contract risk.

### Extension Protocol
If a deadline needs to be extended:
1. Get written agreement from all parties (email or addendum)
2. Use tc-document-prep skill to generate amendment
3. Update all calendar events, Notion, and ClickUp immediately
4. Note extension reason in deal log

### Calendar Color Coding
- Red = closing/critical
- Yellow = mid-deal
- Green = admin

## Notes
- Skill #182 (tc-intro-email) handles intro emails to parties
- Skill #186 (tc-creative-finance) handles creative finance coordination (sub-to, seller finance, wrap)
- Skill #28 (tc-deadline-tracker) handles deadline tracking with alerts
- Skill #29 (tc-document-prep) handles document prep
