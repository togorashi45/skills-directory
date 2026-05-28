---
name: expired-listings-hunter
description: Identify and pursue expired, withdrawn, and canceled MLS listings where sellers may still be motivated but no longer have listing agent representation. Use when sourcing deals from sellers who tried the traditional route without success, targeting owners who may now be open to cash offers or creative terms. Outputs a prioritized list of expired listings with owner contact info and outreach strategy.
---

# Expired Listings Hunter

Target expired, withdrawn, and canceled MLS listings to find motivated sellers who tried the traditional route without success and may now be open to cash offers or creative terms.

## When to Use

- Weekly prospecting routine
- Building targeted lead lists
- Finding sellers without agent representation
- Sourcing off-MLS inventory
- Geographic farming strategy

## Understanding Expired Listings

### Types of Expired Listings

| Type | Definition | Opportunity Level |
|------|------------|-------------------|
| **Expired** | Listing agreement ended without sale | High |
| **Withdrawn** | Seller pulled listing before expiration | High |
| **Canceled** | Listing agreement terminated early | Medium |
| **Temporarily Off Market** | Paused for repairs/season | Medium |
| **Pending Expired** | Went pending but deal fell through | Very High |

### Why Listings Expire

1. **Overpriced** (60% of cases) - Seller expected too much
2. **Poor condition** - Deferred maintenance scared retail buyers
3. **Bad marketing** - Poor photos, no staging, limited exposure
4. **Agent issues** - Inexperienced agent, poor communication
5. **Market shift** - Prices dropped during listing period
6. **Seller motivation** - Changed mind or found alternative

## Data Sources

### MLS Access (Best)
- Direct MLS expired/withdrawn reports
- Filter by: Expiration date, price range, zip codes
- Access requires agent license or MLS subscription

### Third-Party Data Providers
1. **PropStream** - Expired listings with owner contact info
2. **Foreclosure.com** - Includes expired and distressed
3. **ListSource** - Custom expired lists by criteria
4. **ATTOM Data** - Comprehensive property data
5. **REISift** - Investor-focused expired data

### Public Records
- County assessor records
- Tax records (often delayed)
- Recorder's office for ownership verification

## Targeting Criteria

### Ideal Expired Targets

| Criteria | Ideal Range | Why |
|----------|-------------|-----|
| Days since expired | 1-30 days | Fresh motivation, less competition |
| Original list price | 200K-600K | Sweet spot for investor activity |
| Days on market (before expire) | 90+ days | Indicates overpricing or condition issues |
| Price reductions | 1+ | Seller showing flexibility |
| Property condition | Fair/Poor | Less retail competition |
| Equity position | 30%+ | Room for cash offer or creative terms |
| Absentee owner | Yes | Higher motivation (vacant = carrying costs) |
| Previous expired count | 2+ times | Clearly motivated, traditional route failed |

### Geographic Targeting
- Focus on 3-5 zip codes max
- Know your farm area intimately
- Target neighborhoods with investor activity
- Avoid areas with heavy new construction competition

## The Expired Listing Timeline

### Day 0-3: Immediate Window
- Agent likely calling for relist
- Seller emotionally disappointed
- **Strategy:** Wait, let agent pressure fade

### Day 4-14: Sweet Spot
- Seller realizes relisting means price cut
- Open to alternatives
- **Strategy:** Direct mail + phone outreach

### Day 15-30: Motivation Window
- Carrying costs accumulating
- Open to creative solutions
- **Strategy:** Aggressive follow-up, multiple touchpoints

### Day 31-90: Nurture Phase
- May have relisted with new agent
- Still monitoring for next expiration
- **Strategy:** Monthly mailer, quarterly check-in

### Day 90+: Long-term Nurture
- Some never relist
- Timing is everything
- **Strategy:** Stay in touch, market updates

## Outreach Sequence

### Touch 1: Direct Mail (Day 4-7 after expiration)
**"I Noticed Your Listing Expired" Letter**
- Acknowledge their situation without judgment
- Offer alternative to relisting
- Include proof of funds or credibility
- Clear call to action

### Touch 2: Phone Call (Day 7-10)
**Script Opening:**
```
"Hi [Name], this is [Your Name] with [Company]. I'm an investor who buys houses in [Area]. I noticed your listing on [Address] recently expired, and I wanted to reach out directly. I buy properties as-is for cash and can close quickly. Are you still looking to sell the property?"
```

### Touch 3: Text Follow-Up (Day 10-14)
```
"Hi [Name], [Your Name] again. I know having your listing expire is frustrating. I'm a cash buyer actively looking in [Area] and can make you a fair as-is offer without you having to fix anything or deal with showings. Worth a conversation? -[Your Name]"
```

### Touch 4: Second Mailer (Day 21-28)
**"Still Available?" Postcard**
- Simple, bold design
- "Cash for Houses" messaging
- Phone number and website

### Touch 5: Final Attempt (Day 30)
Phone call with different angle:
```
"Hi [Name], I wanted to try one more time. I specialize in helping homeowners who've had trouble selling traditionally. Sometimes a cash offer or flexible terms work better than relisting. Can I ask what your plans are for the property?"
```

## Objection Handling

### "I'm going to relist with another agent"
```
"That makes sense. Before you sign a new agreement, would it hurt to know what a cash buyer would pay? It might help you set expectations with your new agent, and if the cash offer works, you save the commission. No obligation either way."
```

### "I'm going to rent it instead"
```
"That's a smart option. Have you calculated the costs of getting it rental-ready and finding a tenant? I buy properties from landlords all the time who realized being a landlord is more work than expected. Happy to make you an offer if you change your mind."
```

### "I'll just wait for the market to improve"
```
"I understand. While you're waiting, you're still paying the mortgage, taxes, insurance, and maintenance. What if I could make you an offer today that eliminates all those carrying costs? Would that be worth a conversation?"
```

## Scripts

### Expired Alert Parser (scripts/expired-parser.md)
Standard format for extracting and organizing expired listing data from MLS exports.

### Day-Count Tracker (scripts/day-count-tracker.md)
Tracking system for knowing exactly how many days since each listing expired for timing outreach.

## Tracking System

### Expired Leads Spreadsheet

| Address | Expired Date | Original Price | DOM | Owner Name | Phone | Email | Days Since Exp | Status | Last Contact |
|---------|--------------|----------------|-----|------------|-------|-------|----------------|--------|--------------|

### Status Codes
- **New** - Freshly expired, no contact yet
- **Mailed** - First mailer sent
- **Called** - Phone contact attempted
- **Contacted** - Spoke with owner
- **Appointment** - Meeting scheduled
- **Offer Made** - Submitted offer
- **Contract** - Under contract
- **Nurture** - Not now, monthly follow-up
- **Dead** - Not interested, do not contact

## Key Performance Indicators

- Expired listings identified per week: 20-50
- Mailers sent per week: 20-50
- Contact rate (answer/live person): 15-25%
- Appointment set rate: 5-10%
- Offer made rate: 20-30% of appointments
- Contract rate: 10-20% of offers

## Legal Considerations

### Do Not Contact Lists
- Check against state/county do-not-call lists
- Respect "Do Not Mail" requests
- Honor opt-out requests immediately

### Agent Relationships
- Never interfere with active listings
- Verify listing is truly expired (not just "off market temporarily")
- Respect listing agreements that are still valid

## Best Practices

1. **Speed matters** - Contact within 7 days of expiration
2. **Be empathetic** - The seller just "failed" at selling
3. **Offer solutions** - Not just a lowball offer
4. **Build credibility** - Proof of funds, testimonials, website
5. **Follow up** - Most deals come from persistent follow-up
6. **Track everything** - Know your numbers, improve your process

## Sample Calculation

If you track 30 expired listings per week:
- 30 mailers × $0.60 = $18/week = $936/year
- 15% contact rate = 4-5 conversations/week
- 5% appointment rate = 1-2 appointments/month
- 15% contract rate = 2-3 contracts/year
- Average assignment fee $15K = $30-45K annual revenue
- ROI: 3,200%+
