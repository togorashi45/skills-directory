# Skill: AI Cold Caller (#102)

## Description
AI voice agent for outbound seller calls. Scripts, objection handling, and integration logic for automated cold calling on motivated seller leads. Covers both human-assisted scripts (Marcus writes → Jake delivers) and API-based automation (Bland AI / Vapi / ElevenLabs for fully autonomous calling).

## When to Use
- Working a batch of scored leads and need to make outbound calls
- Setting up an automated dialer campaign for motivated sellers
- Writing call scripts for Jake or a VA to use manually
- Building a 24/7 AI voice caller integration

## Two Modes

### Mode A: Script-Assisted (Human Caller)
Marcus generates the script. Jake or a VA dials. Best for high-priority A-list leads where a human touch matters.

### Mode B: AI Voice Automation
Marcus generates the campaign config + scripts for Bland AI or Vapi. Fully automated dialing. Best for B/C-list volume outreach.

---

## Mode A: Cold Call Scripts

### Opening (first 10 seconds — get permission to talk)
```
"Hey, is this [Owner Name]? 

Hey [Name], my name is Jake — I'm a local real estate investor here in [city]. 
I'm not trying to sell you anything — I'm actually looking to buy properties in your area. 
I saw you own the property over on [address] and I wanted to reach out and see if you'd ever 
considered selling. Do you have like 2 minutes?"
```

**If they say "who gave you my number?"**
> "Totally fair question — your name and number came up in public property records. I reach out to property owners directly. Is this a bad time?"

**If they say "not interested"**
> "Totally respect that. Quick question before I let you go — is it more that the timing isn't right, or you'd never want to sell that property?"
> *(If timing: "When might be a better time to follow up? I'd love to circle back.")*
> *(If never: "Got it — I'll take you off my list. Sorry to bother you.")*

### Discovery Questions (once they're talking)
1. "How long have you owned the place?"
2. "Is it currently rented out, or is it sitting empty?"
3. "Any repairs or updates it needs, or is it in pretty good shape?"
4. "If the price was right, is selling something you'd be open to?"
5. "What would 'right price' look like for you?"

### Offer Setup / Close
```
"Based on what you're telling me, I'd love to run some quick numbers and get you an actual offer — 
no obligation, just a starting point for a conversation. 

What's the best way to send that over? I can do email or text."
```

### Objection Handling

| Objection | Response |
|---|---|
| "I want retail price" | "I totally get that. I can't pay retail because I'm buying as-is, cash, quick close — that's my value. But let me run numbers and show you what we can do — you can always say no." |
| "I have an agent" | "That's great. My offer wouldn't involve an agent so there's no commission on your end — you'd keep more. Want me to just send you numbers to compare?" |
| "I need to talk to my spouse/partner" | "Of course. Would it help if I sent over a written offer you could both look at?" |
| "How do I know you're legit?" | "Fair. I can send you references from other sellers I've bought from, our LLC info, and you'd use a licensed title company — same as any sale." |
| "I'm not in a rush" | "No pressure at all. Would you mind if I checked in every few months? Markets move and sometimes the timing just clicks." |

---

## Mode B: AI Voice Automation (Bland AI / Vapi)

### Bland AI Integration
```bash
# Install
pip install bland-ai  # or use curl API directly

# API Base
https://api.bland.ai/v1

# Send a call
curl -X POST https://api.bland.ai/v1/calls \
  -H "Authorization: YOUR_BLAND_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+18065551234",
    "task": "You are Jake, a real estate investor. Your goal is to find out if the property owner at 1234 Oak St would consider selling. Be friendly and conversational. Get their asking price if they are interested.",
    "voice": "nat",
    "reduce_latency": true,
    "first_sentence": "Hey, is this [owner name]?",
    "webhook": "https://your-webhook.com/call-result"
  }'
```

### Vapi Integration
```javascript
// Vapi call config
const callConfig = {
  assistant: {
    model: {
      provider: "openai",
      model: "gpt-4o",
      systemPrompt: `You are Jake from RE Reset, a real estate investor based in [city].
        Your goal: Find out if the property owner is open to selling their property at {address}.
        Be friendly, not pushy. Ask discovery questions. Get a price expectation if interested.
        If they say not interested, politely ask if timing is the issue or if they'd never sell.
        Always be respectful of their time.`
    },
    voice: {
      provider: "11labs",
      voiceId: "jake_voice_id"
    },
    firstMessage: "Hey, is this {owner_name}?"
  },
  phoneNumberId: "your_phone_number_id",
  customer: {
    number: "{lead_phone}",
    name: "{owner_name}"
  }
}
```

### Call Result Webhook — What to Capture
When call completes, extract and log to GHL:
- `call_outcome`: Interested / Not Interested / No Answer / Callback Requested / Wrong Number
- `price_expectation`: If seller mentioned a number
- `property_condition`: Any notes on repairs needed
- `timeline`: How soon they'd want to sell
- `follow_up_date`: If callback requested
- `transcript`: Full conversation log

### GHL Logging
```bash
# After call completes, push result to GHL contact note
curl -X POST "https://rest.gohighlevel.com/v1/contacts/{contact_id}/notes" \
  -H "Authorization: Bearer GHL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "body": "AI Call Result — [date]\nOutcome: [outcome]\nPrice Expectation: [price]\nNotes: [summary]\nFull Transcript: [link]"
  }'
```

## Call Cadence (Automated Sequence)
| Day | Action |
|---|---|
| Day 1 | AI call attempt 1 (morning, 9-11am) |
| Day 1 | If no answer: voicemail drop |
| Day 3 | AI call attempt 2 (afternoon, 2-4pm) |
| Day 5 | AI call attempt 3 (morning) |
| Day 7 | SMS follow-up: "Hey [name], Jake here — tried calling about your property on [street]. Text me back if you'd ever consider selling." |
| Day 14 | Final call attempt + mark as "Not Reached" if still no response |

## Notes
- Bland AI: simpler setup, better for volume calling, $0.09/min
- Vapi: more customizable, better for complex conversations, $0.05/min + voice costs
- Always scrub against DNC list before dialing
- Comply with TCPA — only call between 8am-9pm local time
- Never use AI calling on leads you didn't originate (no purchased DNC-violated lists)
