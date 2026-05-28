# Skill: AI Disposition Matchmaker (#71)

## Description
Scores every buyer 1–10 for a specific wholesale deal, then sends targeted outreach only to buyers scoring 7+. Replaces spray-and-pray blasts with precision matching that closes faster and builds buyer trust.

## When to Use
- New deal locked up and ready to dispo
- Jake wants to send targeted buyer outreach (not mass blast)
- Need to identify which buyers in the database match a specific deal profile
- Prioritizing which buyers to call first on a new deal

## How It Works

### Step 1 — Gather Deal Profile
Collect these deal details:
- **Address** and market/submarket
- **Property type** (SFR, duplex, MF, land, commercial)
- **Asking price** and **ARV**
- **Repair estimate** (light/medium/heavy)
- **Exit strategy fit**: flip, rental, BRRRR, wholesale double-close
- **Key deal features**: size, beds/baths, lot size, school district, HOA

### Step 2 — Score Buyers Against Deal
For each buyer in the database, calculate a match score (1–10) based on:

| Factor | Weight | Scoring Logic |
|---|---|---|
| **Buy box match** | 30% | Does property type, price range, market overlap with buyer criteria? |
| **Close speed** | 20% | Buyer's avg close timeline vs. deal urgency. Cash = higher score. |
| **Reliability** | 20% | Past close rate. Buyers who flake = score penalty. First-time buyer = neutral. |
| **Activity recency** | 15% | Last deal closed or last contact within 90 days = high. >6 months = penalty. |
| **Strategy fit** | 15% | Buyer's primary strategy (flip, rental, BRRRR) aligns with deal's best exit. |

**Score thresholds:**
- **8–10**: Priority buyer. Call immediately + send full package.
- **7**: Strong fit. Send deal blast, follow up in 24h.
- **5–6**: Possible fit. Include in secondary blast but don't chase.
- **1–4**: Skip. Don't waste their time or yours.

### Step 3 — Generate Outreach List
Output a ranked list:

```
DEAL: 123 Elm St, Fort Collins CO | Asking $180K | ARV $260K | Repairs ~$40K

PRIORITY BUYERS (8-10):
1. Mike Chen (Score: 9) — Flip buyer, Fort Collins focus, 14-day avg close, 90% close rate
   → CALL NOW + send full package
2. Sarah Thompson (Score: 8) — BRRRR investor, $150-250K range, cash buyer, active last month
   → Send package + schedule callback

STRONG FIT (7):
3. David Rodriguez (Score: 7) — Landlord buyer, buys Larimer County, 30-day close, solid POF
   → Include in deal blast

SECONDARY (5-6):
4. Lisa Park (Score: 6) — Flips in Loveland, price range match but no recent activity
5. James Howard (Score: 5) — New buyer, hasn't closed yet, but criteria match
```

### Step 4 — Personalized Outreach
For each buyer scoring 7+, draft a personalized message based on their strategy:

**For flip buyers:**
> "Hey [Name] — just locked up a deal at [address]. ARV is $[ARV], asking $[price], with about $[repairs] in work. That's a $[spread] spread. You were my first call. Want the full package?"

**For rental/BRRRR buyers:**
> "Hey [Name] — got a [beds/baths] at [address] that would cash flow well as a rental. Asking $[price], market rent is $[rent range]. All-in you'd be at $[price+repairs]. Want to take a look?"

**For wholesale flippers:**
> "Hey [Name] — have a deal under contract at [address]. Asking $[price]. Plenty of meat on the bone for your buyer. Assignment available, clean title. Interested?"

## Inputs
- **Deal details**: address, type, asking price, ARV, repairs, exit strategy fit
- **Buyer database**: criteria (markets, price range, property types, strategies), close history, POF status, last activity date
- Source: GHL contacts with buyer pipeline tags, or buyer-list-manager output

## Outputs
- **Ranked buyer list** with match scores and reasoning
- **Personalized outreach messages** for top buyers (7+ score)
- **Skip list** with brief explanation (why each buyer scored low)
- **Summary stats**: X buyers scored, Y qualified, Z outreach messages ready

## GHL Integration
```bash
# Pull buyers from pipeline
GET /pipelines/{pipeline_id}/opportunities?stageId=ACTIVE_BUYERS

# After outreach sent, log activity
POST /contacts/{contact_id}/notes
{
  "body": "Dispo matchmaker: Scored 8/10 for [address]. Sent priority deal package."
}

# Move high-score buyers to deal-specific pipeline
POST /opportunities
{
  "pipelineId": "DISPO_PIPELINE_ID",
  "stageId": "DEAL_SENT",
  "contactId": "{contact_id}",
  "name": "[address] - [buyer_name]"
}
```

## Notes
- Run this EVERY time a new deal is locked up. Never send blind blasts.
- Scoring weights can be tuned per market — e.g., in hot markets, weight close speed higher.
- If fewer than 3 buyers score 7+, expand criteria or flag deal as "needs wider marketing."
- Always update buyer profiles with deal response data after outreach — feeds future scoring accuracy.
