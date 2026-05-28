# Creative Finance AI Narrative Report — Skill #137

## Description
Generates a monthly narrative summary of Jake's creative finance portfolio — written in plain English, investment-grade prose. Converts raw portfolio data (from Skill #136) into a readable report Jake can use for lender conversations, investor updates, or personal portfolio review. Surfaces performance, risk signals, upcoming events, and strategic recommendations in narrative form.

Use when: doing monthly portfolio review, preparing for a lender or JV partner conversation, or wanting a plain-English summary of all creative deals with context and forward-looking insight.

## Trigger Phrases
- "Write my creative finance monthly report"
- "Portfolio narrative for [Month Year]"
- "Creative finance summary — investor update"
- "Narrative report on my creative deals"
- "Monthly creative finance briefing"
- "Write up my portfolio for the lender"
- "Creative finance portfolio — plain English"
- "Summarize my creative finance performance this month"

## Inputs Required
```
From Skill #136 Dashboard (required):
- Portfolio summary table (all deals)
- Risk flags
- Upcoming events (balloon dates, option expirations)
- Monthly cash flow totals
- Equity totals

Optional context:
- Month/year for the report
- Any deals added or exited since last report
- Audience: Internal | Lender | JV Partner | Jake Only
- Any specific deals to highlight or explain
- Performance vs. last month (if available)
```

## What This Skill Produces

### 1. Executive Summary (3-5 sentences)
Plain-English overview: portfolio size, total cash flow, overall health, and one headline item (biggest win, biggest risk, or upcoming milestone).

### 2. Portfolio Performance Narrative
Month-over-month story for the portfolio. Written as a paragraph, not a table.

### 3. Deal-by-Deal Highlights
For each active deal: 2-3 sentences covering status, what happened this month, and anything notable. Flags deals needing attention with a short explanation of why and what action is planned.

### 4. Risk & Exposure Summary
Plain-English version of the risk map from Skill #136. How much is at risk, what types of risk, and what's being done about it.

### 5. Upcoming Events (Next 90 Days)
Narrative-style calendar: "In March, the option on 456 Oak Ave expires. Jake should reach out to the tenant-buyer in the next 2 weeks to assess their financing status."

### 6. Strategic Recommendations
2-4 bullets:
- Deals to watch closely
- Opportunities to act on (refinance, sell, extend)
- Deals approaching profitable exit
- Any gaps in portfolio structure worth noting

### 7. Closing Statement
One-paragraph "state of the portfolio" wrap-up. Appropriate for sharing with a JV partner or lender.

---

## Step-by-Step Process

### Step 1 — Gather Portfolio Data
Run Skill #136 first (Creative Finance Portfolio Health Dashboard) or accept the data if already provided.

If data is incomplete, ask for:
- List of active deals with type, address, monthly cash flow, equity, key dates
- Any deals closed or added this month
- Any issues with current payers (late, in default, in workout)

### Step 2 — Identify the Audience
Adjust tone and depth based on who will read this:

**Jake Only (Internal):** Candid, direct, no sugarcoating. Flag problems clearly.
**Lender:** Confidence-forward. Lead with equity and cash flow stability. Risk exists but is managed.
**JV Partner:** Balanced. Performance + transparency. Forward-looking.

### Step 3 — Draft the Narrative Sections
Follow the output structure above. Write in Jake's voice:
- Confident, direct, no jargon walls
- Short paragraphs (3-5 sentences max)
- Numbers included but explained in plain English
- Always include "so what" context after data points

**Example section — Deal Highlight:**
> "456 Oak Ave is a sandwich wrap mortgage we've held for 14 months. The underlying payment to the original lender is $1,140/month; our buyer pays us $1,850. The $710 spread has been consistent. The buyer is in month 8 of a 24-month agreement. No issues."

**Example section — Risk:**
> "321 Elm is the one I'm watching. The underlying loan has a variable rate that adjusts in August. If rates move up, our spread compresses from $290 to potentially $180. We're monitoring and have a conversation scheduled with the seller about a potential payoff or assignment."

### Step 4 — Add Upcoming Events
Pull the 90-day window from the portfolio data. Write each event as an action sentence, not just a date.

### Step 5 — Strategic Layer
Based on portfolio data, add at least 2 concrete recommendations. These should be specific — "consider exercising the option on 910 Birch before June to lock in the equity position before the market softens" beats "review the market."

### Step 6 — Format for Audience
- Jake Only: Bullet + paragraph hybrid. Informal headers.
- Lender / JV Partner: Full narrative paragraphs. Clean professional header.
- If requested as a document: Format for .docx with RE Reset brand (header, footer, terracotta headings).

---

## Output Format

**Default (Jake Internal):**
```
CREATIVE FINANCE MONTHLY NARRATIVE
[Month Year] — Prepared by Marcus

EXECUTIVE SUMMARY
[3-5 sentence overview]

PORTFOLIO PERFORMANCE
[2-3 paragraph story of the month]

DEAL HIGHLIGHTS
[Address by address — 2-3 sentences each]

RISK & EXPOSURE
[Plain English risk summary]

NEXT 90 DAYS
[Events + actions needed]

STRATEGIC RECOMMENDATIONS
• [Rec 1]
• [Rec 2]
• [Rec 3]

CLOSING STATEMENT
[1 paragraph]
```

---

## Integration Points

- **Skill #136** (Creative Finance Portfolio Health Dashboard): Primary data source — always run this first
- **Skill #134** (Lease-Option Manager): Pull current lease-option deal status from here
- **Skill #135** (Tenant-Buyer Financing Pipeline): Include pipeline status in deal highlights where relevant
- **Skill #138** (Creative Finance Seller Conversation Scripts): If narrative reveals a deal that needs a seller conversation, route to #138
- **re-creative-finance-dashboard** / **int-daily-briefing**: Condensed version can be included in weekly briefing

---

## Notes
- This is a narrative layer ON TOP of Skill #136. Don't rebuild the table — transform it into prose.
- Always use Jake's voice. This should sound like Jake wrote it (or dictated it), not like a corporate analyst.
- If the portfolio has zero active deals, produce a "clean slate" narrative noting readiness for new positions.
- Save the output as a monthly record in the content library when generating formal versions.
