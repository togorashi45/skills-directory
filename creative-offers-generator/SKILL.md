# Creative Offers Generator — Skill #40

## Description
Generate multiple creative offer structures for any property scenario. Analyzes seller motivation, property condition, equity position, and market conditions to recommend optimal deal structures. Produces 2-4 distinct offer options with terms, risks, and projected returns for each.

Use when: you need to structure offers beyond cash purchases — especially for motivated sellers, distressed properties, or deals requiring creative financing.

## Inputs
- Property address and key details (beds, baths, sqft, lot size, year built)
- ARV (After Repair Value) or estimated market value
- Current condition: `excellent` | `good` | `fair` | `poor` | `distressed`
- Estimated repair budget (if known)
- Seller situation/motivation: `distressed` | `tired landlord` | `inherited` | `divorce` | `job relocation` | `financial hardship` | `unknown`
- Existing mortgage balance (if known)
- Monthly payment amount (if known)
- Seller's asking price (if any)
- Timeline urgency: `immediate` | `30 days` | `60 days` | `90 days` | `flexible`
- Your investment strategy: `wholesale` | `fix-and-flip` | `rental` | `seller finance` | `sub-to` | `hybrid`
- Your available cash for down payment
- Target profit margin or return

## Outputs
- 2-4 structured offer options with specific terms
- Risk assessment for each structure
- Projected profit/return analysis
- Recommended negotiation positioning
- Next steps for each offer type

## Trigger Phrases
- "generate creative offers for [address]"
- "structure a sub-to deal on this property"
- "what offer types work for a tired landlord"
- "seller finance deal structure"
- "creative financing options for this deal"
- "help me structure multiple offers"

---

## Steps

### Step 1 — Gather Deal Parameters

Collect all inputs. If any critical data is missing, ask the user:

> "To generate the best offer structures, I need a few details:
> - What's the estimated ARV or market value?
> - What's the property condition?
> - What's the seller's situation/motivation?
> - Any existing mortgage balance and monthly payment?
> - What's your target exit strategy?"

### Step 2 — Analyze the Deal Profile

Marcus categorizes the deal along four dimensions:

**Equity Position:**
- High equity (>30%): More options available
- Moderate equity (10-30%): Creative structures needed
- Low/no equity (<10%): Subject-to or lease-option structures
- Underwater: Short sale or lease-option only

**Seller Motivation Level:**
- High (distress, urgency): Maximum creative flexibility
- Medium (tired landlord, inherited): Moderate flexibility
- Low (testing market): Limited to cash or hard money

**Property Condition vs. Strategy Fit:**
| Condition | Best Strategies |
|-----------|-----------------|
| Distressed | Fix-and-flip, wholesale |
| Poor | Fix-and-flip, BRRRR |
| Fair | BRRRR, seller finance |
| Good | Rental, seller finance |
| Excellent | Rental, sub-to, wholesale |

**Market Conditions:**
- Hot market: Quick close premiums, assignment fees possible
- Normal market: Standard creative structures
- Cold market: Seller finance, lease-options, extended terms

### Step 3 — Generate Offer Options

Marcus produces 2-4 offer structures based on the analysis.

---

## Offer Structure Templates

### Option A: Cash/Hard Money Purchase
**Best for:** High equity, motivated seller, quick close needed

**Structure:**
- Purchase price: [MAO calculation: ARV × 0.70 - repairs]
- Closing: 7-14 days
- Earnest money: $100-1,000
- Inspection period: 5-7 days (or waive for deep discount)

**When to use:**
- Seller needs immediate debt relief
- Property is distressed (major repairs needed)
- Wholesale opportunity exists
- Your exit is fix-and-flip

**Negotiation angle:** "I can close in 10 days with no financing contingencies."

---

### Option B: Subject-To (Sub-To)
**Best for:** Low equity, seller wants to walk away, existing loan has favorable terms

**Structure:**
- Purchase price: Balance owed on existing loan(s)
- Down payment: $0-5,000 (nominal)
- Buyer takes over payments on existing loan
- Deed transfers, mortgage stays in seller's name
- Due-on-sale risk acknowledged and managed

**When to use:**
- Seller has little/no equity
- Existing loan has low interest rate (under 6%)
- Seller wants to preserve credit
- You plan to hold as rental or assign to cash buyer

**Critical disclosures:**
- Seller must understand loan remains in their name
- Insurance must be updated (buyer as additional insured)
- Servicer notification strategy (silent or formal)
- Due-on-sale clause: low risk but non-zero

**Negotiation angle:** "I can solve this today with no out-of-pocket cost to you. Your credit stays protected."

---

### Option C: Seller Finance (Owner Carry)
**Best for:** Free-and-clear properties or high-equity sellers who want income

**Structure:**
- Purchase price: [Full retail to 90% ARV depending on terms]
- Down payment: 10-20% (negotiable)
- Interest rate: 6-10% (market to above-market)
- Term: 15-30 years amortization
- Balloon: 3-7 years typical

**When to use:**
- Seller owns property free-and-clear
- Seller wants monthly income vs. lump sum
- Tax benefits appeal to seller (installment sale)
- You want to minimize bank involvement

**Variations:**
- **Pure seller finance:** Seller carries entire purchase price
- **Wrap mortgage:** Seller carries difference between existing loan and purchase price
- **Second position:** Seller carries down payment portion

**Negotiation angle:** "You'll get [X] per month for [Y] years — better than a CD, and you keep the property as collateral."

---

### Option D: Lease Option / Lease Purchase
**Best for:** Uncertain sellers, need time to season deal, tenant-buyer strategy

**Structure:**
- Lease term: 1-3 years
- Monthly rent: Market rate
- Option consideration: $1,000-5,000 (non-refundable)
- Option purchase price: Locked at [ARV today or slight premium]
- Rent credits: Optional (e.g., $200/month toward purchase)

**When to use:**
- Seller unsure about selling
- You need time to find end buyer
- You're sandwich leasing to tenant-buyer
- Seller wants to "test" the tenant

**Exit strategies:**
- Exercise option and close
- Assign option to end buyer
- Extend option period
- Walk away (forfeit option consideration)

**Negotiation angle:** "Let's do a trial period. You keep the tax benefits, and I guarantee the rent. In 2 years, we close or I walk away."

---

### Option E: Hybrid/Creative Combo
**Best for:** Complex situations requiring custom structures

**Structure examples:**
- **Sub-to with seller carryback:** Take over loan, seller carries gap
- **Subject-to + lease option:** Take loan, lease back to seller (short sale alternative)
- **Seller finance with performance-based terms:** Lower rate if early payoff
- **Equity share partnership:** Split appreciation at sale

**When to use:**
- No single structure solves the problem
- Multiple stakeholders involved
- High-value property justifies complexity
- Long-term relationship with seller

---

## Output Format

For each generated offer, Marcus outputs:

```
OPTION [A/B/C/D]: [Name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Structure Summary:
- Purchase Price: $[amount]
- Down Payment: $[amount] ([X]%)
- Monthly Payment: $[amount]
- Interest Rate: [X]%
- Term: [X] years
- Balloon: [Yes/No — details]

Seller Benefits:
• [Benefit 1]
• [Benefit 2]
• [Benefit 3]

Buyer Benefits:
• [Benefit 1]
• [Benefit 2]

Risk Assessment:
🔴 High: [Risk factor]
🟡 Medium: [Risk factor]
🟢 Low: [Risk factor]

Projected Returns:
- Exit strategy: [flip/rental/wholesale]
- Timeline: [X] months
- Projected profit: $[amount] ([X]% ROI)

Recommended Positioning:
"[Exact script for presenting to seller]"

Next Steps:
1. [Action item]
2. [Action item]
3. [Action item]
```

---

## Example Session

**User:** "Generate offers for 123 Main St. ARV $300K, needs $20K repairs, seller owes $180K at 4.5%, paying $1,200/month. Tired landlord, wants out in 30 days."

**Marcus:**

Analyzing deal profile:
- Equity: $100K (33%) — strong equity position
- Motivation: High (tired landlord, 30-day timeline)
- Condition: Needs repairs — moderate rehab
- Existing loan: Favorable rate (4.5%)

Here are 3 recommended offer structures:

---

OPTION A: Cash Purchase (Wholesale/Flip)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Structure Summary:
- Purchase Price: $190,000 (MAO: $300K × 0.70 = $210K - $20K repairs)
- Closing: 10 days
- Earnest money: $500

Seller Benefits:
• Done in 10 days
• No repairs, no showings
• Cash in hand — clean break

Buyer Benefits:
• $90K gross margin ($300K ARV - $190K - $20K repairs)
• Clean title, no contingencies

Risk Assessment:
🟡 Medium: Rehab cost overrun
🟢 Low: Resale risk at $300K ARV

Projected Returns:
- Exit: Fix-and-flip
- Timeline: 4 months
- Projected profit: $55-65K

Recommended Positioning:
"I can buy this as-is for $190,000 and close next week. No repairs needed on your end — just sign and be done."

---

OPTION B: Subject-To (Sub-To)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Structure Summary:
- Purchase Price: $180,000 (balance owed)
- Down payment: $0
- Monthly payment: $1,200 (take over)
- Existing loan: 4.5% rate stays in place

Seller Benefits:
• No out-of-pocket cost
• Credit protected (loan stays current)
• Done immediately

Buyer Benefits:
• Acquire $300K property for $180K + closing costs
• Below-market 4.5% financing
• $120K equity day one

Risk Assessment:
🟡 Medium: Due-on-sale clause (manageable)
🟢 Low: Payment default (you control this)

Projected Returns:
- Exit: BRRRR or wholesale
- Timeline: 6 months seasoning, then refi
- Projected profit: $80K+ equity capture

Recommended Positioning:
"I'll take over your payments exactly as they are. Your loan stays in your name, but I'll make every payment on time and protect your credit. You walk away clean with zero cost."

Next Steps:
1. Verify loan balance with seller's mortgage statement
2. Confirm no HOA violations or liens
3. Draft sub-to purchase agreement
4. Schedule closing with title company experienced in sub-to

---

OPTION C: Seller Finance Wrap
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Structure Summary:
- Purchase Price: $250,000
- Down payment: $10,000 (4%)
- Seller carries $70K wrap at 8% over existing loan
- Monthly: $1,200 (existing) + $514 (wrap) = $1,714 total

Seller Benefits:
• $10K cash now
• $514/month income for 30 years
• Total return: $195K vs. $180K cash sale
• Installment sale tax treatment

Buyer Benefits:
• Low down payment
• 90% financing at blended rate
• $50K equity day one

Risk Assessment:
🟡 Medium: Wrap complexity (use experienced title co)
🟡 Medium: Seller concerns about underlying loan

Projected Returns:
- Exit: Rental or lease-option to tenant
- Cash flow: $300-400/month after all expenses
- Equity build: $50K immediate + appreciation

Recommended Positioning:
"Instead of $190K cash, I'll give you $10K now and pay you $514 every month for 30 years. That's $195,000 total — $15K more than a cash sale, plus you spread your taxes."
```

---

## Special Scenarios

### Distressed Seller / Pre-Foreclosure
**Recommended structures:** Sub-to, lease-option, short sale referral
**Key concern:** Solve their immediate crisis first
**Timeline:** Days, not weeks

### Inherited Property (Probate)
**Recommended structures:** Cash (if ready to sell), seller finance (if want income)
**Key concern:** Multiple heirs may need to agree
**Timeline:** Often 3-6 months for probate completion

### Tired Landlord
**Recommended structures:** Sub-to (if loan is good), seller finance, lease-option
**Key concern:** They're done with management, not necessarily desperate
**Timeline:** Flexible — 30-90 days typical

### Divorce Situation
**Recommended structures:** Cash (cleanest), sub-to (if one party keeping)
**Key concern:** Emotional, may need fast resolution
**Timeline:** Often court-dependent

### Underwater Property (Negative Equity)
**Recommended structures:** Lease-option, short sale referral, deed-in-lieu coordination
**Key concern:** No equity to work with
**Timeline:** Depends on lender cooperation

---

## Scripts & Templates

Located in `scripts/` directory:
- `offer-presentation-script.md` — How to present multiple offers
- `sub-to-disclosure-form.md` — Seller acknowledgment for subject-to
- `seller-finance-term-sheet.md` — Standard seller finance terms
- `lease-option-agreement-template.md` — Lease option contract framework

---

## Integration Notes

- Works with **Skill #27 (Creative Finance TC Coordination)** — pass deal type to generate closing checklist
- Works with **Skill #26 (TC Intro Email)** — auto-generate party intro for creative deals
- Works with **Skill #12 (ARV Calculator)** — confirm numbers before offer generation
- Works with **Skill #13 (Market Rent Bot)** — verify rental comps for lease-option structures

---

## Rules

1. **Always present multiple options** — sellers rarely accept the first offer
2. **Lead with seller benefits** — frame every structure around their needs
3. **Disclose risks clearly** — especially for sub-to (due-on-sale) and seller finance (collateral)
4. **Verify title status** — creative deals fail on title issues; always pull title first
5. **Use experienced title companies** — creative structures require specialized knowledge

---

*Last updated: 2026-04-09*
