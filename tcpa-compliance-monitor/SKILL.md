# Skill: TCPA Compliance Monitor (#80)

## Description
Manage Do Not Call (DNC) and TCPA (Telephone Consumer Protection Act) compliance for real estate outreach campaigns. Tracks opt-outs, scrubs phone lists against DNC registries, flags potential TCPA exposure in existing outreach lists, and generates compliance documentation. Protects against costly TCPA litigation ($500-$1,500 per violation).

## Category
Operations & Compliance

## Trigger Phrases
- "TCPA compliance check"
- "check my list for DNC"
- "scrub my phone list"
- "do not call check"
- "TCPA exposure"
- "opt-out management"
- "compliance audit for my campaign"
- "is it legal to text these leads"

## Inputs Required
- Phone list (CSV or inline list of numbers)
- Campaign type: SMS / cold call / RVM (ringless voicemail) / all
- Lead source: cold list / warm list / prior relationship / opt-in web form
- Prior contact history (if available)
- Are numbers from a purchased list or self-generated?

## Outputs
- Scrubbed phone list (removes flagged numbers)
- DNC match report (how many matches found, which numbers)
- Compliance risk assessment (Low / Medium / High)
- Opt-out tracking log update
- Compliance best practices checklist
- Documentation template for TCPA defense

## Steps
1. Receive phone list
2. Check against:
   - National Do Not Call Registry (donotcall.gov) — residential landlines and cells
   - Internal opt-out list (from previous campaigns)
   - State-specific DNC registries (Texas, Colorado)
3. Classify each number:
   - CLEAR: Not on DNC, no prior opt-out
   - CAUTION: On DNC but within EBR (Established Business Relationship) exception
   - DO NOT CONTACT: On DNC, no EBR; prior opt-out received
4. Flag TCPA-specific risks:
   - Autodialer use (ATDS) to cell phones requires prior written consent
   - Ringless voicemail (RVM): contested — many courts treating as "call" requiring consent
   - Text messages to cell phones = same rules as calls under TCPA
5. Generate compliance report
6. Update internal opt-out database
7. Return scrubbed list for safe use

## Compliance Rules Summary
```
COLD CALLING (landlines):
  ✓ Allowed if number not on national/state DNC
  ✓ Call between 8 AM - 9 PM local time
  ✗ Cannot use ATDS or prerecorded voice without consent

COLD CALLING (cell phones):
  ✓ Manual dialing allowed without consent
  ✗ ATDS or prerecorded messages require prior express consent
  ✗ No consent = $500/call (negligent) or $1,500/call (willful)

SMS TEXT MESSAGES:
  ✗ Marketing texts require prior express written consent
  ✗ No blanket consent from lead list purchase
  ✓ Conversational back-and-forth (P2P texting) has more flexibility
  ✓ If they texted you first, you likely have implied consent for that thread

RINGLESS VOICEMAIL (RVM):
  ⚠️ Legally contested; treat as regulated call to be safe
  ✓ Some providers offer EBR-based delivery (consult legal before using)

DO NOT CALL EXCEPTIONS:
  ✓ EBR within 18 months of last transaction
  ✓ EBR within 3 months of inquiry
  ✓ Prior written permission
```

## Opt-Out Tracking
When someone says "stop texting," "remove me," "DNC," or similar:
1. Log immediately to internal opt-out file: `data/opt-outs.csv`
2. Remove from all active campaign lists
3. Note date and channel (SMS / call / RVM)
4. Never contact again (EBR exception doesn't override opt-out)

## Internal Opt-Out File Format
```csv
phone_number,opt_out_date,channel,notes
8065551234,2025-03-15,SMS,Texted STOP
8065559876,2025-03-20,call,Said do not call
```

## Example Prompt
"I have a list of 500 numbers from a tax delinquent pull. I want to text them about buying their house. Check this list for TCPA issues."

## Risk Assessment
- **LOW:** Prior opt-in leads, warm referrals, EBR within 18 months
- **MEDIUM:** Cold lists, manual dialing to cells, conversational SMS
- **HIGH:** ATDS to cells without consent, mass texting cold lists, RVM to DNC numbers

## Notes
- TCPA compliance is complex and constantly evolving — this skill provides guidance, not legal advice
- Jake should consult a TCPA attorney for formal review of any high-volume campaign
- Lead Forge's GHL CRM should maintain opt-out flags per contact
- Class action TCPA suits are common and expensive — don't shortcut compliance
- Minimum: always honor opt-outs immediately, always check DNC before calling
