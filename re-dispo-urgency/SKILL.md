# Skill: Wholesale Dispo Urgency System (#75)

## Description
Creates genuine scarcity and urgency in buyer communications without being dishonest about deal status. Moves buyers from "interested" to "contract signed" by using real deal dynamics and time-based pressure.

## When to Use
- Deal has been on the market 24+ hours with no contracts
- Multiple buyers expressed interest but nobody's pulled the trigger
- Need to accelerate disposition on a time-sensitive deal
- Running a deal that has real urgency factors (EMD deadline, seller pressure, competing offers)

## How It Works

### Urgency Triggers (Real, Not Fabricated)

**Never lie about deal status.** These are real urgency factors to leverage:

| Trigger | When It's Real | How to Use It |
|---|---|---|
| **Multiple interested buyers** | 2+ buyers have requested the package | "We've had [X] buyers request the package on this one." |
| **Closing timeline** | Seller wants fast close or contract has drop-dead date | "Seller needs to close by [date] — need signed contract by [deadline]." |
| **Holding costs** | Every day costs money (taxes, insurance, utilities) | "We're carrying this at $[X]/day — pricing reflects a quick close." |
| **Market velocity** | Comps show fast absorption in this area | "Similar properties are going under contract in [X] days in this market." |
| **Price bump incoming** | If no contract by date, price increases to cover holding | "If this isn't under contract by [date], we're adjusting price to $[new price]." |
| **Competing offers** | Another buyer has submitted an offer | "We have an offer on the table. Countering — but wanted to give you first right." |

### Urgency Sequence (3-Touch Maximum)

**Touch 1 — Deal Drop (Day 0)**
Standard outreach via deal-email-personalizer. Include subtle urgency cue:
> "Sending to our priority buyer list first before opening to the wider market."

**Touch 2 — Status Update (Day 1–2)**
Only send if real activity has happened:
> "Quick update on [address] — we've had [X] buyers request packages and [Y] are running numbers. If you're interested, now's the time to submit."

If an offer came in:
> "[Name], heads up — we received an offer on [address]. Haven't accepted yet. If you want to compete, send your best number today."

**Touch 3 — Final Call (Day 3–5)**
> "[Name], this is the last touch on [address]. [Real status: under contract / price adjusting / sending to wider list]. No pressure — just didn't want you to miss it if it's a fit."

### Rules of Engagement

1. **Three touches max per deal per buyer.** After that, they're out.
2. **Never say "multiple offers" unless there are actually multiple offers.** "Multiple interested parties" is fine if true.
3. **Never create false deadlines.** If there's no real deadline, don't invent one.
4. **It's okay to say nothing.** Sometimes the best urgency is silence — if a buyer is interested, not hearing from you creates its own FOMO.
5. **Real scarcity > manufactured scarcity.** If the deal is genuinely hot, let the numbers speak. If it's not, don't pretend it is.

### Urgency Messaging by Deal Stage

**Stage: Fresh Deal (Day 0–1)**
Tone: Confident, exclusive access
> "Just locked this up. Sending to our top 5 buyers before we blast it."

**Stage: Active Interest (Day 1–3)**
Tone: Informative, momentum-building
> "Getting solid interest on this one. [Specific fact — e.g., 'Two buyers are running their repair estimates.']"

**Stage: Offer Received (Day 2–7)**
Tone: Direct, decision-forcing
> "We have a signed offer. If you want to beat it, send your best number by [time/date]."

**Stage: Getting Stale (Day 7+)**
Tone: Honest, price-adjustment framing
> "This one's been on the board for a week. If pricing is the issue, let's talk — we'd rather move it than sit on it."

### Anti-Patterns (What NOT to Do)
- ❌ "This deal won't last!" (when it's been sitting for 2 weeks)
- ❌ "I have 10 buyers fighting over this" (when you have 2 lukewarm inquiries)
- ❌ Artificial countdown timers or fake "offer deadlines"
- ❌ Sending the same "last chance" message three times
- ❌ Making every deal sound urgent — this kills credibility when real urgency hits

## Inputs
- Deal details and current status
- Buyer list and outreach history (from dispo-matchmaker)
- Real urgency factors: timeline, competing interest, holding costs
- Previous touches sent to each buyer

## Outputs
- **Urgency-calibrated messages** for each touch point
- **Touch tracking log** — who got what message and when
- **Recommended next action** per buyer: send touch, wait, skip, mark cold
- **Deal status dashboard** — days active, interest level, touches remaining

## Integration with Other Skills
- **dispo-matchmaker** → provides scored buyer list
- **deal-email-personalizer** → handles initial outreach templates
- **buyer-tire-kicker-id** → identifies which buyers to stop touching

## Notes
- Credibility is the most valuable asset in disposition. One lie = buyer never trusts you again.
- Top wholesalers have such good reputations that the urgency is built-in: their buyers know deals go fast.
- Track response rates by urgency level. If Touch 2 is getting ignored, the deal might be priced wrong — not a messaging problem.
- If a deal genuinely isn't moving after 7 days, the issue is price or deal quality. Urgency messaging won't fix a bad deal.
