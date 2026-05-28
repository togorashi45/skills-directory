# Creative Offers Generator — Skill #DS-02

## Description
Generate multiple structured offer options for a motivated seller — including cash, seller finance, subject-to, novation, lease option, and hybrid structures. Presents each option with the seller's net benefit, buyer's advantage, and a plain-language pitch. Designed for investors working with Phil Gore (curative title + creative finance) and any RE Reset investor running creative deal structures.

Use when: a seller wants more than market cash, has a mortgage that can't easily be paid off, is behind on payments, has tax issues, or has expressed any openness to "creative" arrangements.

## Trigger Phrases
- "Generate creative offers for this seller"
- "What offers can I make on this property?"
- "Seller has equity but can't sell traditionally"
- "Put together a term sheet for this seller"
- "Multiple offer presentation"
- "What are my options on this deal?"
- "Seller is open to terms"

## Inputs
- Property address
- Estimated ARV (After Repair Value)
- Estimated repairs needed (if any)
- Existing mortgage balance (if known)
- Monthly mortgage payment (if known)
- Seller's asking price
- Seller's motivation: (behind on payments / divorce / probate / tired landlord / downsizing / other)
- Target purchase price (your budget)
- Your exit strategy: (flip / wholesale / hold / sub-to and rent / seller finance and hold)
- Closing timeline preference

## Outputs
1. **3–5 Offer Structures** — each with clear terms, buyer/seller breakdown, and pitch
2. **Offer Comparison Table** — side-by-side of all options
3. **Recommended Lead Offer** — the one most likely to get accepted
4. **Seller Objection Handlers** — responses to common pushbacks on each structure

---

## Offer Structure Library

Generate whichever structures apply based on inputs. Qualify each:

### Option A — All-Cash Below Market
**Best when:** Seller needs fast close, doesn't care about price as much as certainty.
- Price: [Calculated based on ARV and repair model — typically 65–75% of ARV minus repairs]
- Close: 7–21 days
- Seller net: [Purchase price minus payoff minus closing costs]
- Pitch: "We close fast, no contingencies, no bank. You get certainty."

### Option B — Seller Financing (Owner Carry)
**Best when:** Seller has equity, doesn't need immediate cash, wants income stream.
- Price: Closer to or above market (seller gets more over time)
- Down payment: 5–15%
- Rate: 5–8%
- Term: 3–7 year balloon / 20–30 year amortization
- Seller net: Monthly income + principal + lump sum at balloon/sale
- Pitch: "You become the bank. You get monthly checks, higher effective price, and potential tax advantages."
- Note: Run full calculation via `seller-financing-calculator` skill

### Option C — Subject-To Existing Financing
**Best when:** Seller is behind or has low-rate mortgage we want to preserve; seller has little equity.
- Buyer takes title, seller's mortgage stays in seller's name
- Seller gets relief from payment obligations
- Works when: loan balance ≈ or exceeds market value (upside-down), or seller just needs out
- Pitch: "We take over your payments. Your mortgage gets paid, your credit protected. You walk away clean."
- Risk flag: Due-on-sale clause — explain to seller but note practical enforcement is rare
- Coordinate with: `tc-creative-finance` skill for closing

### Option D — Novation Agreement
**Best when:** Seller wants a clean exit but property needs work; investor wants assignment-like deal with title control.
- Seller and buyer enter a novation — buyer steps into seller's position on an existing listing or contract
- Buyer controls the property and makes improvements; proceeds distributed at sale
- Pitch: "We handle everything — repairs, marketing, sale. You get your price without the hassle."
- Best for: Tired landlords or sellers who want retail price but can't deliver a retail-ready property

### Option E — Lease-Option (Rent-to-Own)
**Best when:** Seller needs monthly income, open to future sale, property cash-flows.
- Option price: locked in at today's value (or slight premium)
- Monthly lease payment: covers seller's costs + small premium
- Option period: 12–36 months
- Buyer (investor) sandwiches or assigns option
- Pitch: "You get monthly income now, a guaranteed sale price later. No risk. No realtor commissions."

### Option F — Hybrid: Sub-To + Seller Carryback
**Best when:** Loan balance is high but seller has some equity they want; buyer needs to minimize cash in.
- Buyer takes title subject-to existing first mortgage
- Seller carries a second note for their equity
- Buyer pays seller's first mortgage + second note payment
- Pitch: "You get out clean AND you keep getting paid on your equity over time."

---

## Offer Comparison Table Format

| Structure | Price | Cash at Close | Monthly to Seller | Seller Total Net | Close Timeline |
|-----------|-------|--------------|------------------|-----------------|----------------|
| All Cash | $X | $X | — | $X | 7–21 days |
| Seller Finance | $X | $X (down) | $X/mo | $X over term | 30 days |
| Subject-To | $X | $0 | Mortgage paid | Mortgage relief | 14–21 days |
| Novation | $X (after sale) | $0 | — | $X at sale | 60–180 days |
| Lease-Option | $X (option) | $X (option fee) | $X/mo | $X at exercise | 30 days |
| Hybrid Sub/Carry | $X | $0 | $X/mo (equity) | $X over term | 21 days |

---

## Recommended Lead Offer Logic

Select lead offer based on:
1. **Seller motivation first** — behind on payments → sub-to; wants income → seller finance; wants out fast → cash
2. **Equity position** — low/no equity → sub-to or novation; high equity → seller finance or hybrid
3. **Investor exit** — flip → cash or novation; hold → sub-to or seller finance; wholesale → novation or assignment

Always present 2–3 options. Never just one — it turns a yes/no into a choice.

---

## Objection Handlers

**"I don't want my name on the mortgage anymore" (sub-to objection)**
→ "The deed transfers immediately — you no longer own the property. We're responsible for making the payments. Your name on the loan is administrative and stays until we refinance or sell."

**"What if you stop paying?" (seller finance objection)**
→ "Great question — that's exactly why we use a recorded deed of trust / mortgage. If we default, you foreclose and get the property back. You're actually in a stronger position than most sellers."

**"I want full price" (cash offer objection)**
→ "We can get close to full price — just structured over time. With seller financing, you'd get [X] total vs. [Y] cash today, plus monthly income. Let me show you the numbers."

**"I've never heard of this" (general creative finance objection)**
→ "These are common structures — most sellers just haven't been offered them. Real estate attorneys do these weekly. Want to loop in your attorney to review? We're happy to work with them."

---

## Output Format

```
=== CREATIVE OFFER ANALYSIS ===
Property: [address]
ARV: $[X] | Repairs: $[X] | Existing Loan: $[X]
Seller Motivation: [X]
Your Exit: [X]

--- OFFER OPTIONS ---

OPTION 1 — [Structure Name]
Price: $[X]
Terms: [key terms]
Seller nets: $[X] [timeline]
Best for seller because: [1-line reason]
Pitch: "[script]"

OPTION 2 — ...
OPTION 3 — ...

--- COMPARISON TABLE ---
[table]

--- RECOMMENDED LEAD OFFER ---
[Option X] — because [reason based on seller motivation + equity + your exit]

--- OBJECTION HANDLERS ---
[Relevant handlers for this seller's likely objections]
```

---

## Related Skills
- `seller-financing-calculator` — Full amortization + yield analysis for Option B
- `creative-finance-tc` — TC coordination once offer is accepted
- `loi-builder` — Draft LOI with chosen offer terms
- `negotiation-coach` — Live negotiation support during seller call
- `seller-script` — Full seller phone script leading up to presenting offers
- `tc-creative-finance` — Closing workflow for sub-to and seller carry deals
