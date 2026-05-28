# Neighborhood Scoring — Skill #23

## Description
Score neighborhoods on investment potential using a composite of schools, crime, growth signals, walkability, employment proximity, and demographic trends. Produces a 0-100 investor score with breakdown by category — cuts through gut-feel and turns neighborhood selection into a data-driven decision.

## When to Use
- Evaluating a deal in an unfamiliar neighborhood
- Comparing multiple markets or target areas
- Vetting a new acquisition market for a client
- Building a market intelligence layer for the Brookhaven portal demo

## Inputs
- Target address, zip code, or neighborhood name
- Investment strategy (flip / buy-and-hold / wholesale)
- Investor priorities (weight toward appreciation vs. cash flow vs. liquidity)

## Outputs
- Neighborhood Score: 0-100 (with letter grade A-F)
- Category breakdown: Schools, Safety, Growth, Employment, Walkability, Rental Demand
- Strategy fit rating: Flip / Hold / Avoid
- Key risks and opportunities (bullet points)
- Comparable neighborhood suggestions

## Scoring Framework

### Category Weights (Adjustable by Strategy)

| Category | Flip Weight | Hold Weight | Wholesale Weight |
|----------|-------------|-------------|-----------------|
| Schools (GreatSchools) | 20% | 25% | 15% |
| Safety/Crime | 20% | 25% | 20% |
| Appreciation Trend | 25% | 15% | 20% |
| Employment/Jobs | 10% | 15% | 10% |
| Walkability/Transit | 10% | 10% | 10% |
| Rental Demand | 5% | 20% | 10% |
| Investor Liquidity | 10% | 5% | 15% |

### Score Interpretation
- 80-100 (A): Prime — best possible returns, low risk
- 65-79 (B): Strong — good investment fundamentals, minor cautions
- 50-64 (C): Moderate — requires careful underwriting, some risk factors
- 35-49 (D): Weak — significant risks, limited buyer pool
- 0-34 (F): Avoid — distressed market, exit strategy challenges

## Steps

### Step 1 — Schools (GreatSchools Score)
```
Look up the GreatSchools ratings for elementary, middle, and high schools serving [ADDRESS/ZIP].
Score this on a 1-10 scale. Anything above 6 is positive for resale.
Schools heavily influence buyer demand and resale velocity in residential markets.
```
Data source: `greatschools.org`, Zillow school ratings

### Step 2 — Safety/Crime Index
```
Pull crime statistics for [NEIGHBORHOOD/ZIP]. I need: 
- Overall crime rate vs. national average
- Violent crime index
- Property crime index
- Crime trend (improving / stable / worsening vs. last 3 years)

Use NeighborhoodScout, CrimeGrade.org, or local police department stats.
```

### Step 3 — Appreciation & Growth Signals
```
Assess the growth trajectory of [NEIGHBORHOOD]:
- Home price appreciation last 3 years vs. metro average
- New construction permits in last 12 months
- Commercial development activity (new businesses opening)
- Population trend (growing / stable / shrinking)
- Any major employers moving in or out

Use Zillow ZHVI, Census data, local news for development signals.
```

### Step 4 — Employment Base
```
Evaluate the employment foundation for [NEIGHBORHOOD/CITY]:
- Major employers within 15-mile radius
- Employment diversity (avoid single-industry towns)
- Unemployment rate vs. state average
- Remote work resilience (educated workforce that can work from anywhere)
```

### Step 5 — Walkability & Transit
- Walk Score: `walkscore.com` API
- Transit Score for rentals (tenants value transit access)
- Drive time to CBD and major employment centers

### Step 6 — Rental Demand (for Hold Strategy)
```
Assess rental market health in [ZIP/NEIGHBORHOOD]:
- Vacancy rate (below 5% = strong demand)
- Rent-to-price ratio (annual rent / home price — above 7% = good cash flow potential)
- Renter percentage of housing stock
- Rent growth trend (last 12 months)

Use CoStar, Rentometer, or Zillow Rent Index.
```

### Step 7 — Investor Liquidity
```
How easy is it to exit this market?
- Average DOM for similar properties
- Number of active buyers (MLS showing requests, cash buyer presence)
- Presence of other flippers (active market = proven buyer demand)
- Likelihood of finding a cash buyer within 30 days
```

## Scripts

### `scripts/neighborhood-score-calculator.py`
```python
#!/usr/bin/env python3
"""
Neighborhood Scoring Calculator
Computes weighted investment score from category inputs.
"""

def calculate_neighborhood_score(
    schools: float,          # 1-10 GreatSchools avg
    crime_index: float,      # 1-10 (10 = safest)
    appreciation_pct: float, # 3-year appreciation %
    employment_score: float, # 1-10 analyst assessment
    walkability: float,      # 0-100 Walk Score
    vacancy_rate: float,     # % (lower is better for rentals)
    avg_dom: int,            # Days on market
    strategy: str = 'flip'   # 'flip', 'hold', 'wholesale'
) -> dict:
    """Calculate composite neighborhood investment score."""
    
    # Normalize inputs to 0-100 scale
    school_score = schools * 10  # 1-10 → 0-100
    
    safety_score = crime_index * 10  # 1-10 → 0-100
    
    # Appreciation: 0% = 0, 5% = 50, 10%+ = 100
    appreciation_score = min(100, max(0, appreciation_pct * 10))
    
    employment_score_norm = employment_score * 10  # 1-10 → 0-100
    
    # Walkability already 0-100
    walk_score = walkability
    
    # Vacancy: 2% = 100, 5% = 75, 10% = 50, 15%+ = 0
    vacancy_score = max(0, 100 - (vacancy_rate * 6.67))
    
    # Liquidity: 7 DOM = 100, 30 DOM = 70, 90 DOM = 30, 180+ DOM = 0
    liquidity_score = max(0, 100 - (avg_dom * 0.55))
    
    # Weights by strategy
    weights = {
        'flip': {
            'schools': 0.20, 'safety': 0.20, 'appreciation': 0.25,
            'employment': 0.10, 'walkability': 0.10, 'vacancy': 0.05, 'liquidity': 0.10
        },
        'hold': {
            'schools': 0.25, 'safety': 0.25, 'appreciation': 0.15,
            'employment': 0.15, 'walkability': 0.10, 'vacancy': 0.05, 'liquidity': 0.05
        },
        'wholesale': {
            'schools': 0.15, 'safety': 0.20, 'appreciation': 0.20,
            'employment': 0.10, 'walkability': 0.10, 'vacancy': 0.10, 'liquidity': 0.15
        }
    }
    
    w = weights.get(strategy, weights['flip'])
    
    composite = (
        school_score * w['schools'] +
        safety_score * w['safety'] +
        appreciation_score * w['appreciation'] +
        employment_score_norm * w['employment'] +
        walk_score * w['walkability'] +
        vacancy_score * w['vacancy'] +
        liquidity_score * w['liquidity']
    )
    
    # Letter grade
    if composite >= 80: grade = 'A'
    elif composite >= 65: grade = 'B'
    elif composite >= 50: grade = 'C'
    elif composite >= 35: grade = 'D'
    else: grade = 'F'
    
    return {
        'composite_score': round(composite, 1),
        'grade': grade,
        'strategy': strategy,
        'breakdown': {
            'schools': round(school_score, 1),
            'safety': round(safety_score, 1),
            'appreciation': round(appreciation_score, 1),
            'employment': round(employment_score_norm, 1),
            'walkability': round(walk_score, 1),
            'vacancy': round(vacancy_score, 1),
            'liquidity': round(liquidity_score, 1)
        }
    }

def format_score_report(score_data: dict, neighborhood: str) -> str:
    """Format neighborhood score as readable report."""
    s = score_data
    b = s['breakdown']
    
    strategy_labels = {'flip': 'Fix & Flip', 'hold': 'Buy & Hold', 'wholesale': 'Wholesale'}
    strategy_label = strategy_labels.get(s['strategy'], s['strategy'].title())
    
    report = f"""
NEIGHBORHOOD SCORE — {neighborhood}
Strategy: {strategy_label}
{'='*50}
OVERALL SCORE: {s['composite_score']}/100  ({s['grade']})

CATEGORY BREAKDOWN:
  Schools:              {b['schools']:>5.1f}/100
  Safety/Crime:         {b['safety']:>5.1f}/100
  Price Appreciation:   {b['appreciation']:>5.1f}/100
  Employment Base:      {b['employment']:>5.1f}/100
  Walkability:          {b['walkability']:>5.1f}/100
  Rental Demand:        {b['vacancy']:>5.1f}/100
  Investor Liquidity:   {b['liquidity']:>5.1f}/100

RECOMMENDATION: """
    
    if s['composite_score'] >= 70:
        report += "STRONG BUY — Top-tier neighborhood for this strategy"
    elif s['composite_score'] >= 55:
        report += "BUY WITH CONFIDENCE — Good fundamentals, standard caution"
    elif s['composite_score'] >= 40:
        report += "PROCEED WITH CAUTION — Underwrite conservatively"
    else:
        report += "AVOID — Fundamental risks outweigh opportunity"
    
    return report

if __name__ == '__main__':
    # Example: Atlanta suburb analysis
    result = calculate_neighborhood_score(
        schools=7.2, crime_index=7.0, appreciation_pct=8.5,
        employment_score=8.0, walkability=45, vacancy_rate=4.2,
        avg_dom=18, strategy='flip'
    )
    print(format_score_report(result, "East Atlanta Village"))
```

## Example Prompts

**Quick Neighborhood Assessment:**
```
Score [NEIGHBORHOOD/ZIP] as an investment market for [FLIP/RENTAL]. 
Pull GreatSchools ratings, CrimeGrade.org score, Zillow appreciation data, and Walk Score.
Calculate a composite investment score on a 1-100 scale and tell me: 
Is this a buy, proceed with caution, or avoid? Give me the 3 biggest risks and 
3 biggest opportunities for an investor in this area.
```

**Market Comparison:**
```
Compare these 3 neighborhoods for buy-and-hold investing: [A], [B], [C].
Score each on: schools, safety, appreciation, rental demand, and employment base.
Rank them 1-3 with a clear recommendation on which to target first.
```

**Portal Demo Prompt (Brookhaven):**
```
Generate a Neighborhood Intelligence Report for [NEIGHBORHOOD] in the Brookhaven portal format.
Include: investor score (0-100), grade (A-F), category breakdown, strategy fit, and 
key risk/opportunity bullets. Format as a structured data card suitable for dashboard display.
```

## Related Skills
- #20 Competitor Flip Tracker — adds investor activity data layer
- #21 Market Trend Analyzer — adds market velocity to the picture
- #24 Investor Activity Heatmap — visualizes where scores are highest
