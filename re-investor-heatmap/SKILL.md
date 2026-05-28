# Investor Activity Heatmap — Skill #24

## Description
Map where investors are buying in target markets using transaction data, permit activity, and cash sale concentrations. Produces a geographic visualization of investor activity density — showing hot pockets before they get priced out and cold zones worth investigating for off-market deals.

## When to Use
- Identifying underserved neighborhoods where investors haven't moved yet
- Finding the hot zip codes where competition is highest (price accordingly)
- Building a visual market intelligence layer for client demos (Brookhaven portal)
- Deciding where to focus direct mail, driving for dollars, or data pulling

## Inputs
- Target metro/market area
- Date range (last 30 / 90 / 180 days)
- Property type (SFR, MFR, all)
- Price range filter (optional)
- Heat metric: cash sale volume / flip activity / permit density / new investor purchases

## Outputs
- CSV feed: address, lat/lng, investor activity score, heat value
- Heatmap HTML file (Leaflet.js or Google Maps embed)
- Top 10 zip codes by investor activity (ranked table)
- Cold zones (low investor activity, potential off-market opportunity)
- Summary narrative: where is the money moving and why

## Steps

### Step 1 — Aggregate Transaction Data by Geography
Pull cash sale / investor purchase data aggregated by zip code or census tract:
```
For the [METRO] market, give me investor purchase activity by zip code for the last [TIMEFRAME].
For each zip code, I need: total transactions, cash transaction count, % cash sales, 
average purchase price, investor entity count (unique LLC buyers).
Sort by highest investor activity concentration.
```

Data sources:
- ATTOM Bulk Data: `property/saleshistory` with geography rollup
- PropStream: Area statistics by zip
- County Recorder: Cash deed transfers by zip (free, requires parsing)

### Step 2 — Normalize Activity Score
Calculate a 0-100 heat score per zip:
```python
heat_score = (
    (cash_sale_pct * 0.4) +
    (unique_investor_count / max_investors_in_area * 100 * 0.3) +
    (transaction_volume / max_volume * 100 * 0.3)
)
```

### Step 3 — Geocode for Mapping
Convert zip codes / addresses to lat/lng coordinates:
- Use Google Maps Geocoding API
- Or Python `geopy` library (free Nominatim geocoder)
- Or static zip code centroid lookup table (included in scripts)

### Step 4 — Generate Heatmap
**Option A: Quick HTML Map (no server needed)**
```python
# Uses Folium (Python) to generate standalone HTML heatmap
import folium
from folium.plugins import HeatMap
```

**Option B: Google Maps Embed**
Export data as JSON → load into Google Maps JavaScript API with HeatMap layer

**Option C: Datawrapper (No-Code)**
Export CSV → upload to Datawrapper → use choropleth map template

### Step 5 — Identify Hot Pockets and Cold Zones
```
From the heatmap data, identify:
1. TOP 5 HOT POCKETS: Highest investor concentration — competition is high, prices reflect demand
2. TOP 5 COLD ZONES: Low investor activity but strong fundamentals (check neighborhood score)
   — these are potential deals before the market finds them
3. EMERGING ZONES: Investor activity up 30%+ vs. prior period — money is moving here now

For cold zones with good neighborhood scores, flag as priority for off-market outreach.
```

## Scripts

### `scripts/heatmap-generator.py`
```python
#!/usr/bin/env python3
"""
Investor Activity Heatmap Generator
Creates an interactive heatmap of investor activity by zip code.
Requires: folium (pip install folium), pandas
"""
import os
import json
import pandas as pd
try:
    import folium
    from folium.plugins import HeatMap
    FOLIUM_AVAILABLE = True
except ImportError:
    FOLIUM_AVAILABLE = False
    print("Install folium: pip install folium")

# Sample zip code centroids (extend as needed)
ZIP_CENTROIDS = {
    '30301': (33.7490, -84.3880),  # Atlanta
    '30303': (33.7490, -84.3920),
    '30306': (33.7701, -84.3536),
    '30307': (33.7635, -84.3364),
    '30312': (33.7361, -84.3730),
    '30316': (33.7203, -84.3418),
    '30317': (33.7539, -84.3113),
    '30032': (33.7393, -84.2756),
    # Add your target market zips here
}

def calculate_heat_score(cash_pct: float, investor_count: int, 
                          max_investors: int, volume: int, max_volume: int) -> float:
    """Calculate normalized heat score 0-100."""
    investor_norm = (investor_count / max(max_investors, 1)) * 100
    volume_norm = (volume / max(max_volume, 1)) * 100
    return round((cash_pct * 0.4) + (investor_norm * 0.3) + (volume_norm * 0.3), 1)

def generate_heatmap(data: list, center_lat: float, center_lng: float, 
                      output_file: str = 'investor_heatmap.html') -> str:
    """
    Generate interactive heatmap HTML file.
    data: list of dicts with keys: zip, lat, lng, heat_score, label
    """
    if not FOLIUM_AVAILABLE:
        return "Error: folium not installed. Run: pip install folium"
    
    # Create base map
    m = folium.Map(location=[center_lat, center_lng], zoom_start=11,
                   tiles='CartoDB positron')
    
    # Prepare heat data: [lat, lng, weight]
    heat_data = [[d['lat'], d['lng'], d['heat_score'] / 100] for d in data]
    
    # Add heatmap layer
    HeatMap(heat_data, radius=30, blur=20, max_zoom=13, 
            gradient={0.4: 'blue', 0.65: 'lime', 1: 'red'}).add_to(m)
    
    # Add markers for top 10 zip codes
    top_zips = sorted(data, key=lambda x: x['heat_score'], reverse=True)[:10]
    for z in top_zips:
        folium.Marker(
            location=[z['lat'], z['lng']],
            popup=folium.Popup(
                f"<b>ZIP: {z['zip']}</b><br>"
                f"Heat Score: {z['heat_score']}<br>"
                f"Cash Sales: {z.get('cash_sales', 'N/A')}<br>"
                f"Unique Investors: {z.get('investor_count', 'N/A')}",
                max_width=200
            ),
            icon=folium.Icon(color='red' if z['heat_score'] > 70 else 'orange', icon='home')
        ).add_to(m)
    
    # Add title
    title_html = f'''
    <h3 align="center" style="font-size:16px; font-family:Arial">
        Investor Activity Heatmap — Last 90 Days
    </h3>'''
    m.get_root().html.add_child(folium.Element(title_html))
    
    m.save(output_file)
    return f"Heatmap saved to {output_file}"

def export_ranking_table(data: list, output_file: str = 'zip_rankings.csv') -> str:
    """Export zip code rankings as CSV."""
    df = pd.DataFrame(data)
    df_sorted = df.sort_values('heat_score', ascending=False)
    df_sorted.to_csv(output_file, index=False)
    return f"Rankings exported to {output_file}"

def identify_opportunity_zones(data: list, 
                                heat_threshold: float = 30.0,
                                neighborhood_score_min: float = 60.0) -> list:
    """
    Identify cold zones with good fundamentals — potential opportunity areas.
    These are under the radar of most investors but have solid investment metrics.
    """
    cold_zones = [d for d in data if d['heat_score'] < heat_threshold]
    # Would cross-reference with neighborhood scores if available
    return sorted(cold_zones, key=lambda x: x.get('neighborhood_score', 0), reverse=True)

if __name__ == '__main__':
    # Example dataset — replace with real pulled data
    sample_data = [
        {'zip': '30316', 'lat': 33.7203, 'lng': -84.3418, 'heat_score': 82.0, 
         'cash_sales': 47, 'investor_count': 23, 'avg_price': 187000},
        {'zip': '30317', 'lat': 33.7539, 'lng': -84.3113, 'heat_score': 71.5, 
         'cash_sales': 31, 'investor_count': 15, 'avg_price': 225000},
        {'zip': '30032', 'lat': 33.7393, 'lng': -84.2756, 'heat_score': 88.3, 
         'cash_sales': 62, 'investor_count': 31, 'avg_price': 165000},
    ]
    
    result = generate_heatmap(sample_data, 33.749, -84.388, 'investor_heatmap.html')
    print(result)
    
    cold = identify_opportunity_zones(sample_data)
    print(f"\nOpportunity zones (low heat): {[z['zip'] for z in cold]}")
```

### `scripts/zip-centroid-lookup.py`
```python
#!/usr/bin/env python3
"""
ZIP Code to Lat/Lng Centroid Lookup
Uses free Nominatim geocoder (no API key required).
"""
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut
import time

def geocode_zip(zip_code: str, country: str = 'US') -> tuple:
    """Convert zip code to (lat, lng) using Nominatim (free)."""
    geolocator = Nominatim(user_agent="re_reset_market_intel")
    try:
        location = geolocator.geocode(f"{zip_code}, {country}")
        if location:
            return (location.latitude, location.longitude)
    except GeocoderTimedOut:
        time.sleep(1)
        return geocode_zip(zip_code, country)
    return (None, None)

def batch_geocode_zips(zip_list: list, delay: float = 1.1) -> dict:
    """Geocode a list of zip codes with rate limiting."""
    results = {}
    for zip_code in zip_list:
        lat, lng = geocode_zip(zip_code)
        results[zip_code] = {'lat': lat, 'lng': lng}
        print(f"  {zip_code}: ({lat}, {lng})")
        time.sleep(delay)  # Nominatim rate limit: 1 req/sec
    return results

if __name__ == '__main__':
    test_zips = ['30301', '30303', '30306']
    coords = batch_geocode_zips(test_zips)
    print(coords)
```

## Example Prompts

**Market Intelligence for Demo:**
```
Generate an Investor Activity Heatmap summary for [METRO AREA]. Using cash sale data from 
the last 90 days, identify: (1) top 5 hottest zip codes for investor activity, 
(2) top 5 cold zones with good fundamentals, (3) any emerging zones where investor activity 
is up significantly vs. last quarter. Format as a market intelligence briefing for the 
Brookhaven portal client demo.
```

**Deal Sourcing:**
```
I want to find neighborhoods in [CITY] where investors aren't active yet but the fundamentals 
are good. Pull cash sale data by zip, find zips with below-average investor activity, 
then cross-check against neighborhood scores above 60. Give me my top 3 "blue ocean" 
target zip codes for off-market deal sourcing.
```

**Where's the Money Moving:**
```
Compare investor activity in [CITY] for the last 90 days vs. the same 90-day period last year.
Which zip codes have seen the biggest increase in investor purchases? This tells me where smart 
money is moving before it gets priced out. Show me the top 5 fastest-growing investor hot spots.
```

## Portal/Dashboard Integration
Output JSON format for Brookhaven portal card:
```json
{
  "card_type": "investor_heatmap",
  "market": "Atlanta Metro",
  "as_of": "2026-03-19",
  "hot_zones": [
    {"zip": "30032", "score": 88.3, "cash_sales_90d": 62, "avg_price": 165000},
    {"zip": "30316", "score": 82.0, "cash_sales_90d": 47, "avg_price": 187000}
  ],
  "cold_opportunities": [
    {"zip": "30307", "score": 24.1, "neighborhood_score": 71, "label": "Underserved"}
  ],
  "map_embed_url": "heatmap_embed_link_here"
}
```

## Related Skills
- #20 Competitor Flip Tracker — the data that feeds the heatmap
- #21 Market Trend Analyzer — market velocity context
- #22 Permit Activity Monitor — adds rehab signal layer
- #23 Neighborhood Scoring — filters cold zones for hidden gems
