#!/usr/bin/env python3
"""
filter_results.py — Score and filter skip trace results.
Usage: python3 filter_results.py leads_enriched.csv leads_final.csv [min_score]
"""

import csv
import sys


def score_record(row: dict) -> int:
    score = 0
    if row.get("phone_1"):
        score += 40
    if row.get("phone_2"):
        score += 10
    if row.get("phone_3"):
        score += 5
    if row.get("email_1"):
        score += 30
    if row.get("email_2"):
        score += 10
    # Penalize DNC
    if row.get("do_not_call", "").lower() in ("true", "yes", "1"):
        score -= 20
    return max(score, 0)


def filter_results(input_file: str, output_file: str, min_score: int = 30):
    with open(input_file, newline="") as f:
        rows = list(csv.DictReader(f))

    scored = [(score_record(r), r) for r in rows]
    filtered = [
        (s, r) for s, r in scored if s >= min_score and r.get("phone_1")
    ]
    filtered.sort(key=lambda x: x[0], reverse=True)

    high = sum(1 for s, _ in filtered if s >= 70)
    med = sum(1 for s, _ in filtered if 40 <= s < 70)
    low = sum(1 for s, _ in filtered if s < 40)

    print(f"Input: {len(rows)} total records")
    print(f"Filtered (score >= {min_score} + has phone): {len(filtered)} actionable leads")
    print(f"  🔴 HIGH confidence (70+): {high}")
    print(f"  🟡 MEDIUM confidence (40-69): {med}")
    print(f"  🟢 LOW confidence (<40): {low}")

    if filtered:
        fieldnames = list(filtered[0][1].keys()) + ["confidence_score", "confidence_tier"]
        with open(output_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for score, row in filtered:
                row["confidence_score"] = score
                row["confidence_tier"] = (
                    "HIGH" if score >= 70 else ("MEDIUM" if score >= 40 else "LOW")
                )
                writer.writerow(row)

    print(f"\nOutput: {output_file}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 filter_results.py <enriched.csv> <output.csv> [min_score]")
        sys.exit(1)
    min_score = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    filter_results(sys.argv[1], sys.argv[2], min_score)
