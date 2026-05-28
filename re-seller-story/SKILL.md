# Seller Story Extractor — Skill #47

## Description
Extracts structured motivation and deal data from raw seller conversation notes, call transcripts, or form fills. Outputs a clean LPMAMA profile, urgency/motivation score, and recommended deal strategy.

## When to Use
- After a seller call — dump your notes in, get a clean summary
- Processing transcribed calls (from Granola, Otter, Rev)
- Turning a messy intake form into actionable lead data
- Prepping for offer presentation — need the seller's story organized

## Inputs
- Raw notes, transcript, or form fill from seller conversation
- (Optional) Any prior contact history

## Outputs
- LPMAMA profile (structured)
- Motivation score (1-10)
- Urgency score (1-10)
- Deal type recommendation (cash, sub-to, seller finance, wholesale)
- Top 3 seller pain points
- Suggested talking points for next contact

## Steps

### Step 1 — Raw Notes → LPMAMA Profile
Paste raw notes and run this prompt:

```
Extract a structured LPMAMA profile from these seller conversation notes:

[Paste raw notes / transcript here]

Output in this format:

LPMAMA PROFILE
--------------
Location: [city, state, neighborhood if mentioned]
Property: [property type, beds/baths, condition notes]
Motivation: [WHY they're selling — be specific, use their words]
Asking Price: [what they said, or "not stated"]
Monthly Payment (if relevant): [mortgage, taxes, insurance]
Appointment: [have we set one? When?]

MOTIVATION SCORE: X/10
(1=just curious, 10=must sell this week)
Reasoning: [2 sentences]

URGENCY SCORE: X/10
Reasoning: [2 sentences]

TOP 3 PAIN POINTS:
1.
2.
3.

RECOMMENDED DEAL TYPE: [Cash / Sub-To / Seller Finance / Lease-Option / Wholesale]
Reasoning: [2-3 sentences]

RED FLAGS (if any): [anything that could make this deal harder]

NEXT CONTACT TALKING POINTS:
- 
-
-
```

### Step 2 — Score Interpretation

**Motivation Score Guide:**
- 9-10: Act today. Hot lead. Get offer in 24 hours.
- 7-8: High priority. Follow up within 48 hours.
- 5-6: Warm. Put in 2-week nurture sequence.
- 3-4: Cool. Monthly follow-up only.
- 1-2: Not motivated. Mark dead/future.

**Urgency Score Guide:**
- 9-10: Foreclosure, eviction, immediate move. Close in 7-14 days.
- 7-8: 30-day timeline. Push for quick appointment.
- 5-6: 60-90 days. Steady follow-up.
- 1-4: No rush. Long-term nurture.

### Step 3 — CRM Entry Summary
Use this prompt to generate a clean CRM note:

```
Based on this LPMAMA profile, write a 3-sentence CRM contact note I can paste into GoHighLevel:

[Paste LPMAMA profile]

Format: 
- Sentence 1: Who they are and the property
- Sentence 2: Why they're selling and timeline
- Sentence 3: Recommended next action
```

## LPMAMA Reference

| Letter | Stands For | Key Questions to Ask |
|--------|-----------|---------------------|
| L | Location | Address? Neighborhood condition? |
| P | Property | Type, beds/baths, condition, age? |
| M | Motivation | Why are you selling? What's driving this? |
| A | Asking Price | What are you hoping to get? |
| M | Monthly Payment | What do you owe? Any liens? |
| A | Appointment | Can we meet at the property? When? |

## Urgency/Motivation Score Keywords

**High urgency signals:** foreclosure, pre-foreclosure, auction date, job loss, divorce filed, hospital bills, behind on payments, inherited and out of state, already moved, lease ending, need to sell to buy

**Low urgency signals:** just curious, not in a rush, testing the market, want top dollar, listing with agent in spring

## Notes
- Always save LPMAMA profiles to GHL contact notes
- Score below 5 on both → move to long-term follow-up, don't waste appointment slots
- Transcripts from Granola: export as text → paste directly into Step 1 prompt
- Update score after each follow-up contact — motivation often increases over time
