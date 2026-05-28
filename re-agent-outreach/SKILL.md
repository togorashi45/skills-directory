---
name: agent-outreach-automator
description: Automate outreach to listing agents for off-market and pre-market deals. Generates email templates, call scripts, and follow-up sequences to build agent relationships and get early access to deals. Use when building an agent referral network or targeting agents with specific listings.
---

# Agent Outreach Automator — Skill #43

Build your agent network and get deal flow before properties hit the MLS. This skill generates outreach campaigns, email templates, and scripts for contacting listing agents.

## Why Agent Outreach

- Agents know who's motivated before the listing goes live
- Pre-market / pocket listings = less competition
- Agent referral network = consistent deal flow
- Relationships beat cold calling every time

## Outreach Strategy

### Tier 1: Target Agents (High Value)
Agents who list in your farm area AND have sold distressed/as-is properties

```bash
# Find target agents via MLS/Zillow search:
# - Search sold properties in your area (last 90 days)
# - Filter: "as-is", "estate sale", "investor special", "needs work"
# - Note the listing agent on each deal
# - These agents already work with your buyer profile
```

### Tier 2: Volume Agents
Top agents in your target zip codes by transaction count

### Tier 3: New Agents
Newer agents (0-3 years) — more likely to work with investors, less gatekeeping

---

## Email Templates

### Initial Outreach — Distressed Property Focus

```
Subject: Off-market buyers for your distressed listings in [City/Area]

Hi [Agent First Name],

My name is [Your Name] — I'm a real estate investor in [City] who buys properties as-is, cash, fast close.

I noticed you listed [Address] (or: you've worked several investment properties in [Area]) — that tells me you work with sellers who sometimes need a different kind of buyer.

Here's what I offer:
• Cash offers within 24 hours
• Close in 7-14 days (or your seller's timeline)
• Buy as-is — no repairs, no inspections that kill deals
• No financing contingencies
• Full commission to you — I never cut agent fees

If you ever have a seller who needs speed, certainty, or who can't/won't do repairs — I'd love to be your first call.

Would a quick 10-minute call this week work? Or if email is easier, happy to keep it here.

Thanks,
[Your Name]
[Phone] | [Email]
[Company / Website]
```

---

### Follow-Up (No Reply — 5 Days Later)

```
Subject: RE: Off-market buyers for your distressed listings

Hi [First Name],

Just following up on my note from last week. No worries if the timing isn't right.

Quick reminder: I buy cash, close fast, pay your full commission, and don't waste your time with offers that fall through.

If you have anything coming up — or a current listing that's sitting — I'd love to take a look.

[Your Name]
[Phone]
```

---

### Value-First Email (Cold Agent, No Previous Deal)

```
Subject: Something that might help your listings in [Area]

Hi [First Name],

I work with sellers in [Area] who need to sell quickly or can't prep their home for the market. I wanted to reach out because you're one of the top agents in [Zip/Area] and I figured it's worth connecting.

I'm not trying to steal your listings — I'm a buyer. If you ever have a situation where a seller is stressed, behind on payments, or just can't do the work a traditional listing requires, I can make the problem go away fast.

Full commission. Cash. No drama.

Worth a quick call?

[Your Name]
[Phone]
```

---

### After Closing Together (Relationship Builder)

```
Subject: Thank you — and future deals

Hi [First Name],

Really enjoyed working with you on [Address]. That went smoothly because of how you handled it — thank you.

I'm always looking for my next deal in [Area]. If anything crosses your desk — pre-market, distressed, estate, or a seller who just wants certainty — please keep me in mind. You'll always get your full commission and a smooth close.

Looking forward to the next one.

[Your Name]
```

---

## Call Script

```
YOU: "Hi, is this [Agent Name]? Great — this is [Your Name], I'm a real estate investor in [City]. Do you have about 60 seconds?

[If yes]: Perfect. I buy homes as-is for cash, close quickly, and I pay full agent commissions. I'm building relationships with agents who sometimes have sellers that need a different kind of buyer — not a flipper that will lowball, but someone who can actually perform fast and clean. Are you ever in that situation with your listings?

[If they say yes / interested]: Awesome. Can we set up a quick call this week? I'll send you my criteria and proof of funds so you know exactly what I'm looking for.

[If no reply needed]: No worries at all — I'll send you a quick email so you have my contact info whenever it comes up. What's the best email for you?"
```

---

## CRM Tracking (GoHighLevel)

```bash
GHL_KEY="<from TOOLS.md>"

# Create agent contact
curl -X POST "https://rest.gohighlevel.com/v1/contacts/" \
  -H "Authorization: Bearer $GHL_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "Sarah",
    "lastName": "Johnson",
    "phone": "+18065559876",
    "email": "sarah@realty.com",
    "tags": ["listing-agent", "target-area-lubbock"],
    "source": "agent-outreach",
    "customField": {
      "brokerage": "Keller Williams",
      "area": "Lubbock TX",
      "relationship_stage": "cold"
    }
  }'
```

**Track stages:** Cold → Contacted → Replied → Met → First Deal → Active Partner

---

## Weekly Outreach Plan

| Day | Action |
|-----|--------|
| Monday | Pull 10 new target agents from MLS (distressed sales) |
| Tuesday | Send 10 initial emails |
| Thursday | Follow up any replies; send 5 day follow-up to Monday's sends |
| Friday | 5 cold calls to unresponsive agents |

**Goal:** 3 new agent conversations per week → 1 active agent partner per month

---

## Notes

- Always pay full commission — never negotiate agent fees down
- Lead with their interests: "more closings, less drama" resonates
- Never ask agents to pocket-list illegally — just ask to be called first
- Follow RESPA: no kickbacks, no referral fees to unlicensed parties
- Keep a running list of agent partners with deal notes in GHL
