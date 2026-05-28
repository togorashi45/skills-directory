# Rent Collection Assistant — Skill #81

## Description
Manage the full rent collection workflow: send payment reminders before the due date, issue late notices after the grace period expires, generate formal demand letters for serious delinquency, and track payment status across units. Keeps communication professional and legally sound at every stage.

## When to Use
- Sending automated rent reminders (day before or day of due date)
- Issuing first late notice after grace period
- Escalating to formal demand letter
- Tracking who has paid and who is delinquent
- Calculating late fees and total amounts owed

## Inputs
- Tenant name and unit
- Monthly rent amount
- Due date (usually 1st of month)
- Grace period (days)
- Late fee amount
- Current payment status (paid / partial / unpaid)
- Number of days overdue
- State (for notice requirements)
- Landlord/property manager name and contact

## Outputs
- Reminder message (text/email)
- Late notice (formal)
- Demand letter (3-day / 5-day pay-or-quit)
- Payment tracking log entry
- Late fee calculation

## Communication Ladder

### Stage 1 — Reminder (Day Before or Day Of)
Friendly. Non-confrontational. Just a heads-up.

### Stage 2 — Late Notice (Day After Grace Period Expires)
Professional tone. States the amount owed including late fee. Requests payment within 48 hours.

### Stage 3 — Second Notice (5-7 Days Late)
More serious. References lease terms. Notes that continued non-payment will result in a formal Pay-or-Quit notice.

### Stage 4 — Pay-or-Quit Notice (10+ Days Late, or per State Law)
Formal legal notice. Starts the eviction clock in most states. Must follow state-specific requirements for format, delivery, and cure period.

### Stage 5 — Eviction Referral
Hand off to Eviction Prep skill (#82). Document everything for court.

## Message Templates

### Stage 1 — Payment Reminder
**Text/SMS:**
> Hi [First Name], just a reminder that rent of $[AMOUNT] is due tomorrow. Payment can be made via [PAYMENT METHOD]. Thanks!

**Email:**
> Subject: Rent Reminder — [Property Address] — Due [DATE]
>
> Hi [Name],
>
> This is a friendly reminder that your rent of $[AMOUNT] is due on [DATE]. Please submit payment via [METHOD] by [DATE] to avoid a late fee.
>
> If you have any questions or need to discuss your account, reply to this email or call [PHONE].
>
> Thank you,
> [Landlord Name]

### Stage 2 — Late Notice
**Email/Letter:**
> Subject: Late Rent Notice — [Unit/Address] — [MONTH] Rent
>
> Dear [Tenant Name],
>
> Your rent of $[RENT AMOUNT] for [MONTH YEAR] was due on [DUE DATE]. As of today, [DATE], we have not received payment.
>
> Per your lease agreement, a late fee of $[LATE FEE] has been applied. Your total balance due is $[TOTAL].
>
> Please submit payment immediately via [PAYMENT METHOD]. Contact me at [PHONE/EMAIL] if you need to discuss your account.
>
> Sincerely,
> [Landlord Name]
> [Contact Info]

### Stage 3 — Second Late Notice
> Dear [Tenant Name],
>
> Your [MONTH YEAR] rent remains unpaid as of [DATE]. Your balance, including late fees, is $[TOTAL OWED].
>
> This is your second notice. Your lease requires rent to be paid on [DUE DATE] each month. Continued non-payment may result in a formal Pay-or-Quit notice and the commencement of eviction proceedings.
>
> Please contact me immediately to arrange payment: [PHONE] / [EMAIL].
>
> [Landlord Name]

### Stage 4 — Pay-or-Quit Notice (Texas Example)
> **NOTICE TO VACATE / PAY OR QUIT**
>
> Date: [DATE]
> To: [Tenant Full Name]
> Property: [Address], [City, State ZIP]
>
> You are hereby notified that you are in default of your lease agreement. As of the date of this notice, the following amounts are past due:
>
> Rent (Month): $[AMOUNT]
> Late Fee: $[AMOUNT]
> **Total Past Due: $[TOTAL]**
>
> You are required to pay the total amount due OR vacate the premises within **3 days** of the date of this notice.
>
> If you fail to pay or vacate within this time, legal proceedings to evict you will be initiated. You may be liable for court costs, attorney fees, and additional rent.
>
> Delivery: [Hand-delivered / Posted on door / Certified mail]
>
> ____________________________
> [Landlord/Property Manager Name]
> [Date]
> [Contact Info]

> **Note:** Delivery requirements and cure periods vary by state. Texas requires 3 days. California requires 3 days for non-payment. Florida requires 3 days. Colorado requires 10 days. Always verify current state law.

## Late Fee Calculator

```
Rent Amount: $[RENT]
Due Date: [DATE]
Grace Period: [X] days
Late Fee: $[FEE] (flat) or [X]% of rent

If today is [Y] days past due date:
  - Within grace period? YES/NO
  - Late fee applies? YES/NO
  - Total owed: $[RENT] + $[FEE] = $[TOTAL]
  - Daily accrual (if lease provides): $[DAILY RATE]
```

## Payment Tracking Log

Track monthly per unit:

| Unit | Tenant | Rent Due | Amount | Date Paid | Method | Balance | Notes |
|---|---|---|---|---|---|---|---|
| 101 | J. Smith | $1,200 | $1,200 | 4/1 | Zelle | $0 | Paid on time |
| 102 | M. Jones | $1,100 | $0 | — | — | $1,150 | Late fee applied 4/6 |

## Accepted Payment Methods (Common)
- Zelle (instant, no fee — preferred for small landlords)
- ACH/bank transfer via Buildium, AppFolio, or RentRedi
- Check (note: slower, harder to track)
- Cash (avoid — no paper trail)
- PayPal/Venmo (use caution — accounts can be frozen for "business" payments)

## Notes
- Document everything: dates, amounts, communication method, tenant responses
- Pay-or-quit notices must be delivered properly (hand-deliver, post on door, or certified mail — state-specific)
- Keep copies of all notices in the tenant's file
- Late fees must be stated in the lease to be enforceable — you cannot add them retroactively
- Some states (Oregon, CA) have rent control rules that limit increases and late fee timing — check locally
- Partial payments: accepting partial payment may reset the eviction timeline in some states. Check with a local attorney before accepting partial payment after issuing a pay-or-quit
