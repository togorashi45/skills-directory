---
name: re-invoice-processor
description: "AI Invoice Processor & Work Order Reconciler (#151). Vendor sends invoice via email — AI extracts data, matches to open work order, flags discrepancies, and routes for payment approval."
---

# Skill: AI Invoice Processor & Work Order Reconciler (#151)

## Purpose
Stop manually matching vendor invoices to work orders. When a contractor invoice arrives by email or PDF, this skill extracts the key data, finds the matching work order, checks for overcharges or mismatches, categorizes the expense, and routes it for approval — all in one pass. Kills the 3-4 hour/week paper chase.

## When to Use
- Vendor sends invoice after completing a maintenance or repair job.
- End-of-month expense reconciliation across properties.
- Building a vendor payment queue for batch approval.
- Auditing invoices against estimates before releasing payment.

## Required Inputs
- Invoice file (PDF, image, or email body) or forwarded email content.
- Open work order reference number or description to match against.
- Vendor roster from `re-vendor-management` (to validate vendor identity).
- Approved estimate or not-to-exceed amount from the original work order.
- Property/unit assignment to categorize expense correctly.

## Workflow
1. **Invoice Extraction**
   - Parse the invoice using OCR/text extraction to pull:
     - Vendor name and contact info
     - Invoice number and date
     - Line items (description, quantity, unit price, total)
     - Tax and total amount
     - Payment terms (due date, method accepted)
   - If email, pull from forwarded message. If PDF, extract via pdf skill or text parse.
2. **Work Order Match**
   - Search open work orders (Supabase or ClickUp) by vendor name, property, job type, and date range.
   - Find best match by vendor + property + date proximity.
   - If no match found, flag as "Unmatched Invoice" and route to Jake's review queue.
3. **Discrepancy Check**
   - Compare invoice total to work order estimate.
   - Flag if invoice exceeds estimate by >20%.
   - Flag if invoice includes line items not in the original scope (materials/labor not authorized).
   - Flag if vendor on invoice doesn't match vendor assigned to work order.
   - Flag if invoice date is >30 days after work order completion date.
4. **Expense Categorization**
   - Map to expense category: Repairs & Maintenance, Plumbing, HVAC, Electrical, Landscaping, Cleaning, Emergency, Capital Improvement.
   - Tag with property, unit, and fiscal period.
   - Note if this should be capitalized vs. expensed (anything >$2,500 for single asset improvement = flag for tax review).
5. **Approval Routing**
   - If clean match, no flags → auto-approve and queue for payment (amounts under Jake's pre-approved threshold).
   - If any flag → create ClickUp approval task with summary of discrepancy + invoice attached.
   - If unmatched → escalate to Jake's review immediately via Telegram.
6. **Payment Log**
   - Once approved, log payment record to Supabase `vendor_payments` table.
   - Update work order status to "Invoice Received / Pending Payment" or "Paid."
   - Update accounting integration log (QBO category + amount) when QBO is connected.

## Outputs
- Extracted invoice data (structured JSON: vendor, invoice #, date, line items, total, payment terms).
- Match result (work order ID matched, confidence level, or "Unmatched").
- Discrepancy report (list of flags with dollar amounts and reason codes).
- Categorized expense entry ready for accounting.
- ClickUp approval task (if flagged) or auto-approval record (if clean).
- Payment log entry in Supabase.

## Discrepancy Flag Codes
- **OVR**: Invoice >20% above estimate
- **UNS**: Line item not in original scope
- **VND**: Vendor mismatch
- **DTE**: Invoice date >30 days post-completion
- **UNM**: No matching work order found
- **CAP**: Possible capital improvement (>$2,500 single asset)

## Integrations & Dependencies
- Reads work orders from Supabase `work_orders` or ClickUp Maintenance list.
- Pulls vendor data from `re-vendor-management`.
- Writes payment records to Supabase `vendor_payments`.
- Creates ClickUp approval tasks via ClickUp API (token in TOOLS.md).
- Escalates unmatched invoices to Jake via Telegram (chat ID: 7410871077).
- Future: syncs approved invoices to QuickBooks Online when QBO integration is live.

## Example Prompts
- "Invoice from Southwest Plumbing just came in for $780 at Cedar Ridge. Match it and check it."
- "Process these 12 invoices from last month. Flag anything over estimate and queue the rest for payment."
- "HVAC invoice says $1,200 but the estimate was $900. What's the flag?"
- "End-of-month reconciliation for all March invoices across the Amarillo portfolio."

## QA Checklist
- All invoice line items extracted (not just the total).
- Matching work order ID referenced in output.
- Every flag includes dollar amount and specific reason code.
- Capital improvement items (>$2,500) explicitly flagged for tax review.
- Unmatched invoices escalated within the same session — never silently logged.
- Payment log entry created even for flagged items (status = "Pending Approval").
