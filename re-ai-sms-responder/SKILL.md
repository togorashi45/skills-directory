# AI SMS Responder for Seller Leads — Skill #27

## Description
Handles inbound seller texts automatically. Qualifies leads via conversational SMS — asks about motivation, timeline, and condition — then escalates to you when the seller is ready to set an appointment. Runs 24/7 so no lead goes cold from a slow response.

## When to Use
- Inbound seller texts from direct mail, bandit signs, PPC, or cold outreach
- You can't answer texts during business hours
- You want to pre-qualify before calling
- You're running high-volume campaigns and can't manually respond to every lead
- You want consistent, on-brand follow-up at any hour

## Inputs
- Seller's inbound text message
- Property address (if provided)
- Campaign source (direct mail, PPC, cold SMS, etc.)
- Your name + brand + phone
- GHL contact info

## Outputs
- Conversational SMS qualification sequence
- Extracted data: motivation, timeline, condition, asking price (if mentioned)
- Escalation alert when appointment-ready
- GHL contact update with qualification data

## Conversation Flow

### Stage 1: Initial Response (< 60 seconds)
**Trigger:** Any inbound text to your seller line

```
Hey {first_name}! Thanks for reaching out about your property. 
I'm {your_name} with {your_company}. 

Quick question — are you the owner of the property, or reaching 
out on behalf of someone?
```

*If no name in the message:*
```
Hey there! This is {your_name} with {your_company}. 
Thanks for texting in. What's your name?
```

---

### Stage 2: Property Confirmation
```
Got it, {first_name}. Is this about the property at {address}, 
or a different one?
```

*If address not provided:*
```
What's the address of the property you're reaching out about?
```

---

### Stage 3: Motivation Discovery
```
{first_name}, what's got you thinking about selling right now? 
Just want to understand your situation so I can give you 
the best info.
```

*Listen for:* inherited, behind on payments, divorce, moving, tired landlord, job loss, repairs needed, downsizing, relocation

---

### Stage 4: Timeline
```
That makes sense. Are you looking to sell soon (next 30-60 days) 
or is this more of a "whenever the right offer comes" situation?
```

---

### Stage 5: Condition
```
One more quick one — what's the condition of the property? 
Move-in ready, needs some work, or a full rehab situation?
```

---

### Stage 6: Appointment Set or Soft Out
**If motivated + timeline < 60 days:**
```
{first_name}, based on what you're telling me, I think we can 
help. I'd love to get you an offer — would it work to jump on 
a quick 10-minute call to go over the numbers?
```

**If timeline > 90 days or uncertain:**
```
Totally understand — you're not in a rush. Here's what I'll do: 
I'll note your info and follow up in a few weeks. If anything 
changes sooner, just text me here. Sound good?
```

**If investor / realtor / not the owner:**
```
Got it — thanks for reaching out. If you ever have a deal that 
fits our buy box, send it our way. What markets are you working in?
```

---

### Escalation Trigger (Internal alert to you)
```
🔥 HOT LEAD: {first_name} ({phone}) — {address}
Motivation: {motivation}
Timeline: {timeline}  
Condition: {condition}
Ready for appointment. Respond now or they may cool off.
```

## Objection Handlers

### "I'm just testing the waters"
```
Totally fair — no pressure here. Would it help to just get an 
idea of what cash buyers are paying in your area right now? 
No commitment, just info.
```

### "What do you pay for houses?"
```
It really depends on the property — location, condition, how 
fast you need to close. I'd rather give you a real number than 
a guess. Can I ask a couple quick questions about the house?
```

### "Are you a realtor?"
```
No, I'm an investor — we buy properties directly, so there are 
no commissions and we pay closing costs. Closes in 2-3 weeks 
typically. Is that something that might work for you?
```

### "How did you get my number?"
```
We work with public records in the area — property tax data, 
county records. If you'd prefer not to be contacted, just say 
the word and I'll remove you right away.
```

## GHL Setup

### Workflow: "AI SMS Lead Responder"
1. **Trigger:** Inbound SMS to seller number
2. **Action:** Send Stage 1 response immediately
3. **Wait for reply** (GHL: use "Wait for Contact Reply" action)
4. **Branch by reply content:**
   - Contains "yes" / affirmative → move to Stage 2
   - Contains "stop" / "remove" / "unsubscribe" → add DNC tag, end
   - No reply in 4 hours → send soft re-engage: "Still interested in a cash offer on your property?"
5. Continue through stages 2-6 with Wait for Reply between each
6. **Tag qualified leads:** `motivated-seller` + `appointment-ready`
7. **Internal notification:** SMS/email alert when lead reaches Stage 6

### Custom Fields to Capture
- `seller_motivation`
- `timeline_to_sell`
- `property_condition`
- `asking_price` (if mentioned)
- `campaign_source`
- `qualification_stage`

### Contact Tags
- `sms-qualified` — completed qualification flow
- `motivated-seller` — timeline < 60 days + clear motivation
- `appointment-ready` — said yes to call
- `long-term-follow-up` — timeline > 90 days
- `dnc` — requested removal

## Response Time Standards
- First response: **under 5 minutes** (ideally under 60 seconds)
- Stage progression: wait up to **4 hours** for reply before soft nudge
- Appointment setting: if no response to Stage 6 within 2 hours, send one follow-up then route to email drip (#21)

## Integration Map
- **GHL:** Primary SMS workflow engine
- **AI Layer (OpenClaw/Claude):** Can generate custom responses for unusual replies
- **Email Drip (#21):** Route non-responsive leads into 7-touch email sequence
- **Adaptive Follow-Up (#23):** Escalate warm leads into multi-touch sequencer

## Quality Rules
- Never promise a specific price via SMS
- Never use high-pressure language ("you need to decide today")
- Always confirm you're texting the owner (not a tenant or family member)
- Log all conversations in GHL — do not delete threads
- Re-read lead's messages before each reply — don't miss context clues
