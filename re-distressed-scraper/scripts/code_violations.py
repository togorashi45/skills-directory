#!/usr/bin/env python3
"""
code_violations.py — Pull active code violations from city open data portals (Socrata).
Usage: python3 code_violations.py <city> [zip_code] [output.csv]

Supported cities: denver, aurora, colorado_springs, lakewood, pueblo
Add more by finding their Socrata endpoint at: data.cityname.gov
"""

import csv
import sys
from datetime import date

import requests

# Socrata open data endpoints (add more as needed)
CITY_ENDPOINTS = {
    "denver": "https://data.denvergov.org/resource/vqr3-j4px.json",
    "aurora": "https://data.auroragov.org/resource/code-violations.json",
    "colorado_springs": "https://data.coloradosprings.gov/resource/code-violations.json",
    "lakewood": "https://data.lakewood.org/resource/code-cases.json",
}


def get_code_violations(city: str, zip_code: str = None, limit: int = 500) -> list[dict]:
    endpoint = CITY_ENDPOINTS.get(city.lower().replace(" ", "_"))
    if not endpoint:
        print(f"No Socrata endpoint for '{city}'.")
        print(f"Find it at: https://data.{city.lower().replace(' ', '')}.gov")
        print(f"Add to CITY_ENDPOINTS dict and re-run.")
        return []

    params = {"$limit": limit, "$where": "status='Open'"}
    if zip_code:
        params["$where"] += f" AND zip_code='{zip_code}'"

    try:
        resp = requests.get(endpoint, params=params, timeout=20)
        resp.raise_for_status()
        violations = resp.json()

        results = []
        for v in violations:
            results.append(
                {
                    "address": v.get("address", ""),
                    "city": city.title(),
                    "state": "CO",
                    "zip": v.get("zip_code", zip_code or ""),
                    "owner_name": "",
                    "violation_type": v.get("violation_type", ""),
                    "open_date": v.get("open_date", ""),
                    "status": v.get("status", "Open"),
                    "distress_signals": "code_violation",
                    "distress_score": 30,
                    "source": f"City of {city.title()} Open Data",
                }
            )
        print(f"Found {len(results)} open code violations in {city.title()}")
        return results
    except requests.RequestException as e:
        print(f"Error fetching code violations for {city}: {e}")
        return []


def main():
    city = sys.argv[1] if len(sys.argv) > 1 else "denver"
    zip_code = sys.argv[2] if len(sys.argv) > 2 else None
    output_file = sys.argv[3] if len(sys.argv) > 3 else f"code_violations_{city}_{date.today()}.csv"

    violations = get_code_violations(city, zip_code)
    if violations:
        with open(output_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=violations[0].keys())
            writer.writeheader()
            writer.writerows(violations)
        print(f"Saved to: {output_file}")
    else:
        print("No violations found.")


if __name__ == "__main__":
    main()
