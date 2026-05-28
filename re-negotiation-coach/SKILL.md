# Skill: Negotiation Coach (#49)

## Description
AI-powered negotiation preparation for real estate investors — analyzes seller personality and motivation, builds deal-specific negotiation strategies, and provides real-time coaching on offers and counteroffers. Use before any seller call, offer presentation, or counter-offer situation.

**Triggers on:** negotiation, how do I negotiate, seller won't budge, how to make offer, counter offer, seller pushback, price too high, motivation analysis

## Inputs
- **Deal details:** Address, asking price, your target price, ARV, repair estimate
- **What you know about the seller:** Motivation (financial stress, divorce, moving, inherited, tired landlord, etc.), timeline, urgency level
- **Conversation history:** What's been said so far
- **Your walk-away number:** MAO (Maximum Allowable Offer)
- **Deal type:** Wholesale, flip, rental acquisition, creative finance

## Outputs
- Seller personality profile and motivation map
- Opening offer strategy (anchor point and rationale)
- Concession schedule (what to give and in what order)
- Specific scripts for common pushback scenarios
- Walk-away preparation
- Creative terms alternatives (if price is stuck)

## Steps

### Step 1 — Seller Motivation Analysis
Before any negotiation, categorize the seller:

**Motivation Tiers:**
| Tier | Signal | Your Leverage |
|------|--------|---------------|
| 🔥 Distressed | Foreclosure, eviction, divorce, job loss | Speed + certainty > price |
| 🟡 Motivated | Probate, absentee, tired landlord, relocation | Convenience + fair price |
| 🟢 Testing Market | No urgency, just curious | Price must be close to market |

**Personality Types (DiSC-adjacent for negotiations):**
- **Driver (D):** Direct, impatient, wants bottom line fast → Get to numbers quickly, don't over-explain
- **Influencer (I):** Friendly, emotional, wants to feel good about the deal → Build rapport, tell stories
- **Steady (S):** Risk-averse, loyal to family/home → Emphasize certainty, reliability, no surprises
- **Conscientious (C):** Detail-oriented, skeptical → Bring data, comps, written proof

### Step 2 — MAO Calculation
Before entering any negotiation, know your walk-away number:

**Fix & Flip MAO Formula:**
```
MAO = (ARV × 0.70) − Repair Costs − Wholesale Fee (if applicable)

Example:
ARV = $150,000
Repairs = $25,000
MAO = ($150,000 × 0.70) − $25,000 = $80,000
```

**Rental Acquisition MAO:**
```
MAO = Annual Net Rent ÷ Target Cap Rate

Example:
Monthly rent = $1,200 → Annual = $14,400
Expenses (50% rule) = $7,200
NOI = $7,200
Target cap rate = 8%
MAO = $7,200 ÷ 0.08 = $90,000
```

### Step 3 — Opening Offer Strategy

**Anchor Low — Walk Up:**
- Start at 65-75% of your MAO, never at MAO
- Gives you room to "concede" while staying in your range
- Example: MAO = $80K → Open at $65K

**Justify Your Number:**
Never just say a number. Say a number + reason:
```
"Based on the work it needs and what I've seen sell recently in the 
area, the best I can do today is $65,000. I know that's lower than 
you hoped — here's why that number makes sense for both of us..."
```

**The Reluctant Buyer Move:**
Act like you're doing them a favor, not trying to win:
```
"Honestly, I'm already stretching on this one. My partner 
is going to push back on me, but if we can get this done 
today, I can make it happen at $65K..."
```

### Step 4 — Concession Strategy

Give concessions slowly and in decreasing amounts:
| Concession # | Amount | Message |
|-------------|--------|---------|
| 1st | $3,000 | "Let me see what I can do..." → $68K |
| 2nd | $2,000 | "This is really my limit..." → $70K |
| 3rd | $500 | "I literally cannot go higher..." → $70,500 |

The pattern signals you're near your real limit. Never give equal-sized concessions — it looks like you have unlimited room.

**Never bid against yourself.** If they say "that's not enough" — ask: "What number would work for you?" Make them move first.

### Step 5 — Common Seller Objections & Responses

| Seller Says | Your Response |
|-------------|---------------|
| "I need more than that" | "I understand. What number would make this work for you?" (Get their number first) |
| "My neighbor sold for more" | "Every house is different — condition, timing, financing all affect it. Let me show you what's actually closed recently..." |
| "I'm going to list with a realtor" | "That's absolutely your right. Just be aware after commission (6%), closing costs, and time on market, your net might be similar or less. Want me to run those numbers?" |
| "I have another offer" | "Great! If their offer is solid, take it. If anything changes, I'm here. What is their offer, out of curiosity?" |
| "I need [X] — that's my bottom line" | "I hear you. If I could hit [X], what would need to be true on my end? Closing date? No contingencies? Help me understand what makes [X] work." |
| "I need to think about it" | "Of course. What specifically do you need to think through? I want to make sure you have everything you need to decide." |

### Step 6 — Creative Terms as Price Alternatives
When price is stuck, pivot to terms:

- **Closing timeline:** "If I can close in 7 days instead of 30, would that change the number?"
- **Cash vs. subject-to:** "What if I take over your payments and you get relieved of the debt?"
- **Seller carry:** "What if I paid you over time at a better total price?"
- **Leaseback:** "Would it help if you could stay in the home for 60 days after closing rent-free?"
- **Moving allowance:** "I'll cover your moving costs up to $2,000 — that effectively adds to your net."

### Step 7 — Walk-Away Discipline
Prepare your walk-away before you get on the call:

1. Know your MAO cold — no calculating under pressure
2. Say this out loud before the call: "If it's above $X, I walk. And that's okay."
3. If above MAO: "I appreciate your time. I'm not the right buyer at that price. If anything changes, please call me first."
4. Leave your card/number — deals fall through all the time

**The power of walking away:** Sellers who say no often call back. Sometimes the same day.

## Example Prompts

**Pre-call strategy session:**
> "I'm calling a seller tomorrow. Property at 123 Main St, Lubbock. ARV $140K, needs $35K in work. Seller is behind on taxes, inherited the house 2 years ago, lives in another state. Build me a negotiation plan — opening offer, concession schedule, and key scripts."

**Objection handling practice:**
> "Roleplay as a stubborn seller who wants $120K on a house worth $90K ARV as-is. I'll practice my negotiation. Push back hard."

**Counter-offer analysis:**
> "Seller countered at $95K. My MAO is $82K. What's my next move? What should I say?"

**Creative terms pivot:**
> "Seller won't go below $100K but I can only pay $82K cash. What creative finance structures could bridge this gap?"

## Notes
- Best negotiators are curious, not combative — ask questions more than you talk
- Silence is a tool. After making an offer, shut up and let it sit
- The person who says a number first is usually at a disadvantage — try to make them go first
- Never negotiate against yourself — always get their counter before you move
- Empathy is leverage. Understanding their pain point is how you find the win-win
- Track outcomes: which scripts produce the most closed deals
