# Data Sources — Market Intelligence Brief

## Primary Sources

### PropStream
- Distressed filters: Pre-foreclosure, Tax Delinquent, Code Violation, Vacant, Probate
- Cash buyer history: Filter by "Cash" financing type + last 30/90 days
- Export: CSV → feed into brief template

### BatchLeads / BatchDriven
- List stacking: overlay delinquency + vacancy + equity position
- Cash buyer identification: county recording + financing type filter
- API available for automation

### ATTOM Data
- Property characteristics, AVM, transaction history
- REST API: `https://api.attomdata.com/propertyapi/v1.0.0/`
- Use for: DOM data, price trends, cash transaction volume

### County Recorder / Tax Records (free)
- Cash transactions: Deeds without mortgage recording
- Grantor/Grantee search for specific investors
- Typically 30-90 day lag; supplement with PropStream for recency

### MLS (via agent or IDX feed)
- Active/Sold DOM
- Price reduction history
- "As-Is", "Motivated Seller", "Investor Special" keyword filtering

## Automation Patterns

### Weekly Pull Script (BatchLeads API)
```python
# See scripts/pull_market_data.py
# Pulls: distressed count, cash buyers, DOM averages for target ZIPs
# Output: JSON → feed into brief generator
```

### Zapier / Make Automation
- Trigger: Monday 6 AM
- Step 1: Pull PropStream export (or API call)
- Step 2: Run through brief template
- Step 3: Send to investor via email/Slack/Telegram

## Competitor Tracking

Track specific investors by:
1. Searching county records for LLC/entity names
2. Cross-referencing with Zillow "Recently Sold" for rehab turnaround
3. PropStream "Sold by Owner Type" → filter investor sales

Key signals:
- Acquisition pace (accelerating = heating up)
- Rehab time (slowing = overextended)
- Exit price vs. purchase (margin compression = market softening)
- Geographic clustering (what neighborhoods are they targeting?)
