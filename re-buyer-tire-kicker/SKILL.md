# Skill: Buyer Tire-Kicker Identifier (#74)

## Description
Flags buyers who claim interest but never close. Prevents wasted time on fake buyers by analyzing behavior patterns, response data, and close history to score buyer reliability.

## When to Use
- Cleaning up the buyer list — who's real and who's noise
- Before sending deal packages to "interested" buyers
- A buyer keeps asking for deals but never submits offers
- Quarterly buyer list audit
- When a deal has multiple "interested" parties but no contracts

## How It Works

### Step 1 — Pull Buyer Activity Data
For each buyer in the database, gather:
- **Deals sent**: How many deal packages they've received
- **Responses**: How many they responded to (any response counts)
- **Offers made**: How many times they submitted a written offer or LOI
- **Deals closed**: Actual closings with dates
- **Time on list**: How long they've been on the buyer list
- **Last activity**: Date of last meaningful interaction (not just opening an email)
- **POF status**: Have they ever provided proof of funds?

### Step 2 — Score Buyer Reliability (0–100)

| Factor | Points | Logic |
|---|---|---|
| **Close rate** | 0–30 | (Deals closed / Deals sent) × 30. Zero closes after 10+ deals = 0 points. |
| **Response rate** | 0–20 | (Responses / Deals sent) × 20. Ghost = 0 points. |
| **Offer rate** | 0–20 | (Offers made / Deals responded to) × 20. All talk no offer = 0 points. |
| **POF provided** | 0–15 | Verified POF = 15. Claimed but not sent = 5. Never = 0. |
| **Recency** | 0–15 | Active in last 30 days = 15. 30–90 days = 10. 90–180 = 5. >180 = 0. |

### Step 3 — Classify Buyers

| Score | Classification | Action |
|---|---|---|
| **80–100** | **Verified Buyer** | Priority list. Call first on every deal. |
| **60–79** | **Active Buyer** | Include in deal blasts. Standard follow-up. |
| **40–59** | **Lukewarm** | Send deals but don't chase. One follow-up max. |
| **20–39** | **Tire-Kicker** | ⚠️ Flag for review. Consider removing from priority list. |
| **0–19** | **Dead Weight** | 🚫 Remove from active list. Move to archive. |

### Step 4 — Red Flag Patterns
Automatically flag buyers who exhibit these behaviors:

**🚩 Serial Window Shopper**
- Received 10+ deals, responded to 5+, made 0 offers
- "I'm interested" → sends nothing → repeat

**🚩 POF Dodger**
- Claims to be cash buyer but never sends POF when requested
- Multiple requests → excuses each time

**🚩 Price Fantasist**
- Consistently offers 30%+ below asking on every deal
- Never adjusts expectations despite market data

**🚩 Ghost Pattern**
- Goes dark after expressing strong interest
- Pattern: excited message → requests package → disappears → resurfaces on next deal

**🚩 Wholesaler Pretender**
- Tries to assign your assignment (daisy chain)
- Asks for longer inspection period + no EMD
- No track record of own closings

### Step 5 — Generate Report

```
BUYER LIST AUDIT — [Date]
Total buyers reviewed: [X]

VERIFIED (80-100): [count]
  ✅ Mike Chen — Score: 92 — Closed 4/6 deals sent, cash, 12-day avg
  ✅ Sarah Thompson — Score: 85 — Closed 3/5, BRRRR investor, reliable

ACTIVE (60-79): [count]
  [list]

TIRE-KICKERS FLAGGED (20-39): [count]
  ⚠️ Dave Roberts — Score: 25 — 15 deals sent, 8 responses, 0 offers, 0 closes
     Red flags: Serial window shopper, POF dodger
     Recommendation: Move to archive, stop sending deals

DEAD WEIGHT (0-19): [count]
  🚫 [list with recommendation to remove]

SUMMARY:
- [X] buyers should be removed from active list
- [Y] buyers flagged for one more chance before removal
- [Z] buyers upgraded based on recent activity
```

## Inputs
- Buyer database with activity history (GHL contacts + pipeline data)
- Deal send history and response tracking
- Close records and EMD receipts

## Outputs
- **Buyer reliability report** with scores, classifications, and red flags
- **Recommended actions**: remove, archive, flag, keep, upgrade
- **Updated buyer tags** in GHL (Verified, Active, Tire-Kicker, Archive)

## GHL Integration
```bash
# Tag tire-kickers
POST /contacts/{contact_id}/tags
{"tags": ["tire-kicker"]}

# Remove from active pipeline
DELETE /opportunities/{opp_id}

# Log audit note
POST /contacts/{contact_id}/notes
{"body": "Buyer audit: Score [X]/100 — [classification]. [flags if any]"}
```

## Notes
- Run this audit quarterly at minimum, monthly in active markets
- Give new buyers (< 3 months on list) a grace period before scoring harshly
- One close resets everything — a buyer who finally closes after 10 deals might be slow but real
- Don't burn bridges — archived buyers get a "We're updating our buyer list, are you still actively buying?" email before full removal
- Feed results back into dispo-matchmaker to improve future scoring accuracy
