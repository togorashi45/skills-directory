# Email Drip Sequence — Skill #21

## Description
Build a 7-touch email sequence for motivated seller leads. Lead enters the sequence; 7 personalized emails go out over 28 days. The sequence pauses automatically when a lead replies. Designed for real estate investors following up on cold outreach, direct mail responses, and inbound leads.

## When to Use
- You have new leads (DM responses, form fills, RVM callbacks, direct mail) that need follow-up
- You want to automate follow-up without it feeling like bulk email
- You need to stay in front of motivated sellers over 28 days without manual effort
- You're building a client nurture sequence for a coaching client

## Inputs
- Lead name, address, source (direct mail, DFD, cold call, etc.)
- What you know about their situation (inherited, divorce, behind on payments, etc.)
- Your name / brand / phone number
- Market city or neighborhood (for local personalization)
- Optional: previous conversations or notes

## Outputs
- 7 complete email drafts with subject lines (Days 1, 3, 6, 10, 15, 21, 28)
- Each email: 3-5 sentences max, plain text, sounds human
- Subject line variations (A/B options for key touches)
- Recommended send times
- CRM notes on when to pause / trigger manual follow-up

## Sequence Structure

### Touch 1 — Day 1 (Immediate)
- Acknowledge the inquiry / connection
- Establish credibility without bragging
- One soft ask: "Are you still exploring your options?"
- Subject: "Re: [their street address]" or "Following up on your property"

### Touch 2 — Day 3
- Value-add: something useful to them (market insight, what cash buyers look for)
- No pressure close
- Subject: "Quick thought on [City] properties right now"

### Touch 3 — Day 6
- Social proof or story (another seller in a similar situation you helped)
- Reinforce: no obligation, fast close, as-is
- Subject: "A situation like yours we handled last month"

### Touch 4 — Day 10
- Address common objection (usually: "I can get more on the market")
- Be direct, not defensive — explain the trade-off
- Subject: "The honest truth about listing vs. selling direct"

### Touch 5 — Day 15
- Check-in — has anything changed?
- Short. Almost conversational.
- Subject: "Still thinking it over?"

### Touch 6 — Day 21
- Scarcity/urgency without being sleazy — "Our buying capacity in your area changes month to month"
- Re-anchor value: speed, simplicity, certainty
- Subject: "Last thing I'll say about this…"

### Touch 7 — Day 28
- Break-up email: "I'll stop reaching out unless I hear from you"
- Leaves door open — gives them a reason to reply
- Subject: "Closing out your file"

## Personalization Variables
Use these placeholders in email copy:
- `{first_name}` — lead's first name
- `{address}` — property street address
- `{city}` — property city
- `{source}` — how you connected (e.g., "your response to my letter")
- `{your_name}` — your name
- `{your_phone}` — your direct number
- `{your_company}` — your company or brand

## Platform Delivery Options
- **GoHighLevel (GHL):** Build as a Workflow → Add Contact trigger → Email action × 7 with time delays
- **ActiveCampaign / Mailchimp:** Automation sequence with conditional "has replied → exit"
- **Manual with CRM task reminders:** Create task in GHL/Pipedrive at each interval
- **n8n / Make.com:** Webhook trigger → wait nodes → Gmail send

## GHL Setup (Recommended)
1. Create new Workflow in GHL
2. Trigger: "Contact Added to List" or "Tag Added: email-sequence"
3. Add Email steps with delays: 0 days, +2 days, +3 days, +4 days, +5 days, +6 days, +7 days
4. After each email: add condition "If replied → End Workflow"
5. Use GHL's email templates populated with custom fields

## 7-Touch Angle Guide (from seven-touch-drip)

Use these distinct angles for each email touch — one concept per email:

| Touch | Day | Angle | Subject Line |
|-------|-----|-------|-------------|
| 1 | 1 | Soft Introduction | "Re: [Property Address / your property]" |
| 2 | 3 | Education (how cash buyers work) | "Most sellers don't know this…" |
| 3 | 6 | Social Proof (case study/testimonial) | "We helped a seller in [City] just like you" |
| 4 | 10 | Problem-Agitate (address their pain) | "Is [situation] keeping you up at night?" |
| 5 | 15 | Urgency (soft — market context) | "Still thinking it over?" |
| 6 | 21 | Direct Ask (Calendly link prominent) | "Ready to get you an offer?" |
| 7 | 28 | Breakup email | "This is my last email…" / "Closing out your file" |

**PS lines:** Add them — they're read almost as often as the subject line.
**Mobile-first:** Short paragraphs, big CTAs, under 120 words per email.

## Stop Conditions
- Lead replies to ANY email → pause sequence, flag for human follow-up
- Lead books appointment → exit sequence
- Lead says "not interested / remove me" → mark DNC, exit
- Deal goes under contract → exit

## Example Email — Touch 1

**Subject:** Re: [123 Main St] — quick question

Hi [Name],

Just wanted to circle back after [connecting last week / your response to my letter].

I buy houses in [City] as-is, any condition, and I can close in as few as 7 days — no repairs, no realtor fees.

Are you still exploring your options?

[Your Name]  
[Your Phone]

---

## Example Email — Touch 7 (Break-Up)

**Subject:** Closing out your file

Hi [Name],

I've reached out a few times about [123 Main St] and haven't heard back — so I'll assume the timing isn't right and I'll stop following up.

If anything changes — whether it's six weeks or six months from now — my number is [phone]. I'll always pick up.

Wishing you the best.

[Your Name]

---

## Integration with Other Skills
- **Lead Auto-Qualifier (#4):** Score leads before entering sequence; adjust tone for hot vs. cold
- **Adaptive Follow-Up Sequencer (#23):** Upgrade this static drip to AI-adjusted cadence based on open rates
- **SMS Follow-Up Bot (#22):** Run parallel SMS touches for non-responders after Touch 3
- **GHL CRM:** Tag contacts, log email engagement, trigger human follow-up
- **Meeting Prep Briefing (#24):** When lead books, auto-generate briefing with full sequence history

## Notes
- Keep emails SHORT. 3-5 sentences. Plain text outperforms HTML for cold leads.
- Test subject lines — "Re: [address]" consistently gets 30-50% open rates in RE
- Never send more than 1 email per day to the same lead
- In GHL, use "SMS + Email" combo for max touchpoints without spam risk
