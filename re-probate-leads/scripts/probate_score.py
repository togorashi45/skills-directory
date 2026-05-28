#!/usr/bin/env python3
"""
probate_score.py — Score probate leads by motivation level.
Usage: python3 probate_score.py probate_leads.csv scored_leads.csv

Scoring factors:
  - Time since filing (30-180 days = sweet spot)
  - Estate value (mid-range heirs are more motivated to sell fast)
  - Number of heirs (more heirs = more motivation to just close)
  - Out-of-state heirs (can't manage the property)
  - Attorney assigned (more organized = faster process)
"""

import csv
import sys
from datetime import datetime


def score_probate_lead(record: dict) -> int:
    score = 0

    # Time since filing (sweet spot: 30-180 days)
    for date_fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m-%d-%Y"):
        try:
            filing_date = datetime.strptime(record.get("filing_date", ""), date_fmt)
            days_since = (datetime.now() - filing_date).days
            if 30 <= days_since <= 180:
                score += 30
            elif days_since < 30:
                score += 15  # Too early
            elif 180 < days_since <= 365:
                score += 25  # Getting stale but still motivated
            elif days_since > 365:
                score += 10  # Old, may be contested or complex
            break
        except ValueError:
            continue

    # Estate value (prefer mid-range $100k-$500k)
    try:
        value_str = str(record.get("estate_value", "0")).replace("$", "").replace(",", "").strip()
        value = float(value_str) if value_str else 0
        if 100_000 <= value <= 500_000:
            score += 25
        elif 500_000 < value <= 1_000_000:
            score += 15
        elif value > 0:
            score += 10
    except (ValueError, TypeError):
        pass

    # Number of heirs
    try:
        heir_count = int(record.get("heir_count", 1))
        if heir_count >= 3:
            score += 20
        elif heir_count == 2:
            score += 10
    except (ValueError, TypeError):
        pass

    # Out-of-state heirs (more motivated to sell)
    prop_state = record.get("property_state", record.get("state", "")).strip().upper()
    heir_state = record.get("heir_state", "").strip().upper()
    if heir_state and prop_state and heir_state != prop_state:
        score += 15

    # Attorney assigned (more organized process)
    if record.get("attorney", "").strip():
        score += 10

    return min(score, 100)


def score_all_leads(input_file: str, output_file: str):
    with open(input_file, newline="") as f:
        leads = list(csv.DictReader(f))

    for lead in leads:
        lead["probate_score"] = score_probate_lead(lead)
        score = lead["probate_score"]
        lead["tier"] = "HIGH" if score >= 65 else ("MEDIUM" if score >= 40 else "LOW")

    leads.sort(key=lambda x: int(x.get("probate_score", 0)), reverse=True)

    if leads:
        with open(output_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=leads[0].keys())
            writer.writeheader()
            writer.writerows(leads)

    high = sum(1 for l in leads if l["tier"] == "HIGH")
    med = sum(1 for l in leads if l["tier"] == "MEDIUM")
    low = sum(1 for l in leads if l["tier"] == "LOW")
    print(f"Scored {len(leads)} probate leads:")
    print(f"  🔴 HIGH priority (65+): {high} — contact first")
    print(f"  🟡 MEDIUM (40-64):      {med} — follow up within 7 days")
    print(f"  🟢 LOW (<40):           {low} — long-term nurture")
    print(f"Output: {output_file}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 probate_score.py <input.csv> <output.csv>")
        sys.exit(1)
    score_all_leads(sys.argv[1], sys.argv[2])
