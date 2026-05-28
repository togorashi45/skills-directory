---
name: re-arv-drift-alert
description: Monitor comp sales after a real estate deal has been underwritten and alert when ARV has shifted more than a threshold (default 5%). Prevents stale underwrites on active deals under contract or in due diligence. Use when ARV was set weeks/months ago, checking if market moved before closing, or when wanting automated comp refresh. Triggers on: check my ARV, has the market moved on this deal, re-run comps, ARV drift check, market shifted since I underwrote this, refresh comps, stale ARV.
---

# ARV Drift Alert — Skill #16

## Description
Monitors market comp sales after a deal has been underwritten and alerts the investor when ARV has shifted more than a defined threshold (default: 5%). Prevents holding a stale underwrite while market conditions change beneath your feet.

**Use when:**
- You have active deals under contract or in due diligence
- You want automated comp refresh checks on a schedule
- ARV was set weeks/months ago and market may have moved
- You want a go/no-go re-score before closing

**Triggers on:** "check my ARV", "has the market moved on this deal", "re-run comps", "ARV drift check", "market shifted since I underwrote this"

---

## Inputs Required

| Field | Description | Example |
|-------|-------------|---------|
| Property Address | Subject property full address | 1234 Elm St, Lubbock TX 79401 |
| Original ARV | ARV set at time of underwriting | $185,000 |
| Original Comp Date | When comps were pulled | 2026-01-15 |
| Comps Used | 3-5 addresses of original comps | 1100 Oak, 1200 Maple, etc. |
| Alert Threshold | % shift that triggers alert | 5% (default) |
| Deal Type | Flip, BRRRR, wholesale | Flip |
| MAO / Offer Price | What you paid or offered | $115,000 |

---

## Outputs Delivered

1. **Updated Comp Set** — 3-5 fresh comparable sales from the last 90 days
2. **ARV Delta Report** — Original ARV vs. current ARV, % change, dollar change
3. **Deal Re-Score** — Updated MAO, profit margin, and go/no-go recommendation
4. **Alert Classification** — GREEN / YELLOW / RED based on drift severity
5. **Action Recommendation** — Renegotiate, proceed, exit, or hold

---

## Alert Classification

| Status | Drift | Meaning |
|--------|-------|---------|
| 🟢 GREEN | < 3% | Market stable. Proceed as underwritten. |
| 🟡 YELLOW | 3–7% | Moderate drift. Re-run numbers. May need renegotiation. |
| 🔴 RED | > 7% | Significant drift. Deal metrics materially changed. Escalate. |

---

## Steps

### Step 1 — Pull Fresh Comps
Use any available data source to pull recent closed sales within:
- 0.5 mile radius (tighten to 0.25 if needed in dense markets)
- Last 90 days
- Similar bed/bath/sqft (within 15% of subject)
- Similar condition (if known)

**Sources (in priority order):**
1. MLS access (Zillow, Redfin, Realtor.com for consumer-grade)
2. PropStream, BatchLeads, or ATTOM (investor-grade)
3. County assessor sold records
4. Agent pull (call your agent for off-MLS)

**Comp Refresh Prompt:**
```
I need fresh comparable sales for an ARV re-evaluation.

Property: [ADDRESS]
Original ARV: $[AMOUNT] (set on [DATE])
Original comps: [LIST COMP ADDRESSES]

Please pull 3-5 closed sales from the last 90 days that best match this property:
- Beds/baths within 1 of subject
- Square footage within 15%
- Condition similar to [CONDITION: distressed/updated/average]
- Within [RADIUS] miles

For each comp, provide:
- Address
- Sold price
- Sold date
- Bed/bath/sqft
- Price per sqft
- Days on market
- Any notable condition notes
```

---

### Step 2 — Calculate ARV Delta

**Delta Calculator Logic:**
```
New ARV = weighted average of fresh comp prices per sqft × subject sqft
         (weight recent sales higher; exclude outliers beyond 2 SD)

ARV Delta ($) = New ARV - Original ARV
ARV Delta (%) = (ARV Delta / Original ARV) × 100

If ARV Delta (%) is negative → market has softened
If ARV Delta (%) is positive → market has appreciated
```

**ARV Delta Prompt:**
```
Given these fresh comps and the original ARV, calculate the updated ARV.

Original ARV: $[AMOUNT]
Subject property sqft: [SQFT]

Fresh comps:
[COMP TABLE with price/sqft]

Steps:
1. Calculate price per sqft for each comp
2. Average the price per sqft (exclude outliers)
3. Multiply by subject sqft → New ARV
4. Calculate the delta vs. original ARV
5. Classify as GREEN/YELLOW/RED using the alert thresholds

Show your work.
```

---

### Step 3 — Deal Re-Score

Once you have the new ARV, re-run deal math:

**Re-Score Prompt:**
```
Re-underwrite this deal with the updated ARV.

Deal type: [FLIP / BRRRR / WHOLESALE]
Purchase price: $[AMOUNT]
Rehab estimate: $[AMOUNT]
Holding costs (est.): $[AMOUNT]
Closing costs (est.): $[AMOUNT]
Original ARV: $[ORIGINAL]
New ARV: $[NEW]

Calculate:
1. Updated MAO (70% Rule: New ARV × 0.70 - Rehab)
2. Updated net profit at current purchase price
3. Updated profit margin %
4. Updated ROI
5. Minimum ARV needed to break even
6. Recommendation: PROCEED / RENEGOTIATE / EXIT

Flag if profit margin drops below 15% or net profit below $20,000.
```

---

### Step 4 — Alert & Action Recommendation

Based on the alert classification, recommend action:

**GREEN (< 3% drift):**
> Market is stable. ARV supported by current comps. Proceed as underwritten. Monitor again at close if >30 days out.

**YELLOW (3–7% drift):**
> Market has shifted [X]%. Updated ARV is $[NEW] vs. original $[OLD]. Recommend:
> - Re-run your numbers at the new ARV
> - Consider requesting price reduction of $[AMOUNT] to maintain target margin
> - Confirm with agent whether the comp data reflects true market or outliers

**RED (> 7% drift):**
> Significant ARV change detected. Updated ARV is $[NEW] — a [X]% [decline/increase] from original. Deal metrics are materially different.
> - Immediate action required
> - If softening: renegotiate or exercise inspection contingency to exit
> - If appreciation: adjust offer cap if still negotiating, or confirm proceeds

---

## Automation Setup (Optional)

### Cron-Based Monitoring
Set a recurring check for all active deals using OpenClaw cron:

```
Schedule: Every 14 days (bi-weekly comp refresh)
Payload: systemEvent → "Run ARV drift check on active deal pipeline"
```

### Deal Pipeline Input
Maintain a simple JSON file of active deals at:
`workspace/data/active-deals.json`

```json
[
  {
    "id": "deal-001",
    "address": "1234 Elm St, Lubbock TX 79401",
    "original_arv": 185000,
    "comp_date": "2026-01-15",
    "offer_price": 115000,
    "rehab_estimate": 35000,
    "deal_type": "flip",
    "status": "under_contract"
  }
]
```

### Alert Notification
When RED or YELLOW alert fires, send Telegram notification:
```
🚨 ARV DRIFT ALERT — [ADDRESS]
Original ARV: $[X] | New ARV: $[Y] | Drift: [Z]%
Status: 🔴 RED — ACTION REQUIRED
Deal margin dropped to [X]%. Renegotiate or exit.
```

---

## Scripts

### comp-refresh-trigger.md
Checklist for triggering a comp refresh manually:
- [ ] Pull sold comps from last 90 days (Zillow/Redfin/PropStream)
- [ ] Verify comps match bed/bath/sqft criteria (±15%)
- [ ] Filter to within 0.5 mile radius
- [ ] Exclude REO, short sales, and condition-outliers unless market-norm
- [ ] Run ARV delta calculation
- [ ] Update active-deals.json with new ARV and check date

### delta-calculator.py
```python
def calculate_arv_delta(original_arv, new_arv, threshold=0.05):
    """
    Calculate ARV drift and classify alert level.
    
    Args:
        original_arv: Original ARV at time of underwrite
        new_arv: Updated ARV from fresh comps
        threshold: Alert threshold (default 5%)
    
    Returns:
        dict with delta, pct_change, and alert_level
    """
    delta = new_arv - original_arv
    pct_change = delta / original_arv
    abs_pct = abs(pct_change)
    
    if abs_pct < 0.03:
        alert = "GREEN"
    elif abs_pct < 0.07:
        alert = "YELLOW"
    else:
        alert = "RED"
    
    return {
        "original_arv": original_arv,
        "new_arv": new_arv,
        "delta_dollars": delta,
        "delta_pct": round(pct_change * 100, 2),
        "alert_level": alert,
        "direction": "appreciation" if delta > 0 else "softening"
    }


def rescore_deal(purchase_price, rehab, arv, deal_type="flip", 
                  holding_costs=5000, closing_costs=8000):
    """
    Re-underwrite deal at new ARV.
    
    Returns updated profit, margin, MAO, and recommendation.
    """
    mao = (arv * 0.70) - rehab
    all_in = purchase_price + rehab + holding_costs + closing_costs
    net_profit = arv - all_in
    margin = net_profit / arv if arv > 0 else 0
    
    if margin >= 0.15 and net_profit >= 20000:
        recommendation = "PROCEED"
    elif margin >= 0.10 and net_profit >= 10000:
        recommendation = "RENEGOTIATE"
    else:
        recommendation = "EXIT"
    
    return {
        "mao": round(mao, 0),
        "all_in_cost": round(all_in, 0),
        "net_profit": round(net_profit, 0),
        "profit_margin_pct": round(margin * 100, 2),
        "recommendation": recommendation
    }


# Example usage:
if __name__ == "__main__":
    result = calculate_arv_delta(185000, 172000)
    print(f"ARV Drift: {result['delta_pct']}% — {result['alert_level']}")
    
    rescore = rescore_deal(
        purchase_price=115000,
        rehab=35000,
        arv=172000
    )
    print(f"Net Profit: ${rescore['net_profit']} | Margin: {rescore['profit_margin_pct']}%")
    print(f"Recommendation: {rescore['recommendation']}")
```

---

## Example Prompts

**Quick check:**
> "Run an ARV drift check on 1234 Elm St, Lubbock TX. I underwrote it at $185k ARV on Jan 15th. My offer was $115k and I'm estimating $35k rehab."

**Batch refresh:**
> "I have 3 deals under contract. Pull current comps and tell me if any ARVs have drifted more than 5% from my original underwrite. Deal list: [PASTE active-deals.json]"

**Renegotiation brief:**
> "My ARV dropped 8% on 456 Oak Ave. My purchase price is $127k. What should I renegotiate to, and what's my updated MAO?"

---

## Integration with Other Skills
- **#11 One-Click Comp Pull** — Use to pull the fresh comps in Step 1
- **#12 AI ARV Calculator** — Use to calculate updated ARV in Step 2
- **#19 Quick Underwrite Bot** — Use to re-score the deal in Step 3
- **#101 Weekly Pipeline Report** — Include ARV drift status in weekly reporting
