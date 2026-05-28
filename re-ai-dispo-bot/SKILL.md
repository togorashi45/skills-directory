# Skill: AI Disposition Bot (#100)

## Description
Conversational AI for buyer inquiries on wholesale real estate deals. Qualifies buyers, answers deal questions, captures buyer info, and moves warm buyers toward purchase commitments — all without Jake manually working every lead.

## When to Use
- A buyer contacts Jake about a wholesale deal (email, text, form submission)
- Jake wants to automate buyer Q&A and qualification
- Running a buyer list drip and need to handle replies intelligently
- Screening buyers before scheduling a direct call

## How It Works

### Buyer Qualification Flow
When a buyer inquiry comes in, run them through this conversation sequence:

**Step 1 — Deal Interest Check**
> "Hey [Name]! Thanks for reaching out about [property address/deal]. Quick question — are you looking to flip, wholesale, or hold as a rental?"

**Step 2 — Proof of Funds / Cash Buyer Check**
> "Are you purchasing cash or using financing? If financing, what's your typical close timeline?"

**Step 3 — Capacity Check**
> "How many deals are you typically doing per month? Just want to make sure we're a good fit to work together."

**Step 4 — Call to Action**
If qualified: > "Perfect — I'll send you the full deal package (financials, photos, comps). What's the best email to reach you at?"
If not qualified: > "Got it — we mostly work with cash buyers closing in 7-14 days. I'll keep you on our list for future deals that might be a better fit."

### Deal Q&A Responses
Use this logic when buyers ask questions:

| Question Type | Response Strategy |
|---|---|
| ARV / comps | Pull from deal notes; give range not exact figure |
| Repair estimate | Provide contractor estimate range; remind buyer to do their own due diligence |
| Price negotiable? | "The price reflects current comps and our acquisition cost. We're firm but will work with serious buyers on a quick close." |
| Can I see the property? | "Absolutely — I'll set up a showing window. What's your availability?" |
| Assignment fee? | "We're transparent about our fee — it's built into the purchase price." |
| Title / liens? | "Clean title, being handled by [title company]. I'll send you the prelim." |

### Conversation Handling Rules
- Always be direct and confident — no wishy-washy language
- Don't negotiate over chat; get them on a call or to the purchase contract
- Capture: Name, Email, Phone, Buy Criteria (market, type, price range), Proof of Funds status
- If buyer ghosts after 3 attempts, tag as "Cold" and remove from active sequence
- Flag any buyer who: (a) wants seller financing, (b) hasn't bought before, (c) has unrealistic price expectations — add note for Jake review

## Inputs
- Deal details: address, asking price, ARV, repair estimate, property type, photos link
- Buyer contact info and inquiry source
- Existing buyer list (optional, for bulk outreach)

## Outputs
- Qualified buyer summary: Name, contact, criteria, POF status, interest level (Hot/Warm/Cold)
- Conversation log
- Recommended next action: "Send package" / "Schedule showing" / "Skip" / "Escalate to Jake"
- Updated buyer CRM entry (GHL)

## GHL Integration
```
POST /contacts/{contact_id}/notes
{
  "body": "Disposition bot: [Qualified/Not Qualified] — [summary of conversation]"
}

// Move to pipeline stage:
POST /opportunities/{opp_id}
{
  "stage_id": "BUYER_QUALIFIED_STAGE_ID"
}
```

## Outreach Templates

### Initial Buyer Outreach (new deal blast)
```
Subject: New deal — [address] | [ARV] ARV | Asking [price]

Hey [Name],

Just locked up a deal I think fits your buy box:

📍 [Address]
💰 Asking: $[price]
🏚️ ARV: $[ARV]
🔨 Repairs: $[repair range]
📦 Profit Potential: $[spread]

Full package (photos, comps, financials) available — reply "SEND" and I'll get it over.

— Jake
RE Reset
```

### Follow-Up (no response in 24h)
```
Hey [Name] — just bumped this to the top of your inbox. Got another buyer circling so wanted to give you first look. Interested?
```

### Closing Nudge (buyer expressed interest, no contract)
```
[Name] — this one's moving. If you want to lock it up, I need a signed contract + $1k EMD by [date]. Ready to proceed?
```

## Notes
- This skill is conversational logic — it guides Marcus on WHAT to say, not a standalone bot
- For fully automated SMS/email bot behavior, integrate with GHL workflows or a Twilio/OpenAI Voice layer
- Always verify buyer info lands in GHL CRM under correct deal/pipeline
