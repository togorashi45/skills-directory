# Closing Checklist Formatter — Prompt Templates

## Prompt: Generate Checklist (Any Deal Type)

```
Generate a complete closing checklist for this deal:
- Address: [PROPERTY ADDRESS]
- Deal type: [cash / hard-money / subject-to / seller-finance / listed-mls]
- Contract date: [DATE]
- Closing date: [DATE]
- Inspection deadline: [DATE or N/A]
- Financing contingency deadline: [DATE or N/A]
- Buyer: [BUYER NAME / ENTITY]
- Seller: [SELLER NAME]
- Title company: [NAME + CONTACT]
- Lender: [NAME or N/A]
- Special terms: [rent-back, repairs, possession date, balloon, etc.]

Format: Numbered list with (Responsible Party) and (Due Date) for each item.
Flag the 3-5 critical path items at the top.
```

---

## Prompt: Check for Missing/Overdue Items

```
Review the closing checklist for [ADDRESS]. Today is [DATE]. Closing is [DATE].

Completed items: [LIST COMPLETED ITEMS BY NUMBER OR "none yet"]

Flag:
1. Items that are past due
2. Items due within the next 48 hours
3. Items with no confirmed owner
4. Any red flags I should be aware of
```

---

## Prompt: ClickUp Format

```
Format this closing checklist as ClickUp tasks:
[PASTE CHECKLIST]

For each item:
- Task name: [item description]
- Assignee suggestion: [Buyer / Seller / TC / Title / Lender / Agent]
- Due date: [calculated from contract/closing date]
- Priority: [urgent if critical path, normal otherwise]
```

---

## Prompt: Notion Format

```
Format this closing checklist as a Notion table with columns:
| # | Item | Responsible | Due Date | Status | Notes |

Status options: Not Started / In Progress / Done / Blocked

[PASTE CHECKLIST]
```

---

## Prompt: Email Summary of Open Items

```
Summarize the open items on the [ADDRESS] closing checklist for a quick email to the title company.
Today is [DATE]. Closing is [DATE].

Open items: [LIST ITEMS]

Keep it brief, professional, and action-oriented. Subject line included.
```

---

## Prompt: Missing Item Alert

```
The following items appear to be missing from the [ADDRESS] closing file.
Closing date: [DATE]. Today: [DATE].

[LIST ITEMS]

Draft a brief alert message to the buyer/TC identifying what's missing,
who is responsible, and what the deadline is.
```
