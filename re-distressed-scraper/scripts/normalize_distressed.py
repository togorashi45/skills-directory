#!/usr/bin/env python3
"""
normalize_distressed.py — Merge multiple distress data sources, deduplicate, score leads.
Usage: python3 normalize_distressed.py <source1.csv> [source2.csv ...] <output.csv>

Each source CSV should have at minimum: address, zip, distress_signals, distress_score
"""

import csv
import sys
from collections import defaultdict

DISTRESS_WEIGHTS = {
    "extended_dom": 25,
    "price_reduction": 20,
    "code_violation": 30,
    "tax_delinquent": 35,
    "vacant_registration": 20,
    "pre_foreclosure": 40,
    "absentee_owner": 15,
    "high_equity": 10,
}


def normalize_and_score(source_files: list[str], output_file: str):
    by_address = defaultdict(
        lambda: {
            "address": "",
            "city": "",
            "state": "",
            "zip": "",
            "owner_name": "",
            "distress_signals": [],
            "distress_score": 0,
            "sources": [],
        }
    )

    for source_file in source_files:
        try:
            with open(source_file, newline="") as f:
                for record in csv.DictReader(f):
                    addr_key = f"{record.get('address','').strip().lower()}_{record.get('zip','').strip()}"
                    if not addr_key.strip("_"):
                        continue

                    entry = by_address[addr_key]
                    for field in ["address", "city", "state", "zip", "owner_name"]:
                        if record.get(field) and not entry[field]:
                            entry[field] = record[field]

                    # Accumulate signals (avoid duplicates)
                    raw_signals = record.get("distress_signals", "")
                    new_signals = (
                        [s.strip() for s in raw_signals.split(",")]
                        if isinstance(raw_signals, str)
                        else raw_signals
                    )
                    for signal in new_signals:
                        if signal and signal not in entry["distress_signals"]:
                            entry["distress_signals"].append(signal)
                            # Add weight for this signal
                            entry["distress_score"] += DISTRESS_WEIGHTS.get(signal, 10)

                    src = record.get("source", source_file)
                    if src not in entry["sources"]:
                        entry["sources"].append(src)
        except FileNotFoundError:
            print(f"WARNING: Source file not found: {source_file}")

    results = sorted(
        by_address.values(), key=lambda x: x["distress_score"], reverse=True
    )

    for r in results:
        score = r["distress_score"]
        r["tier"] = "HIGH" if score >= 70 else ("MEDIUM" if score >= 40 else "LOW")
        r["distress_signals"] = ", ".join(r["distress_signals"])
        r["sources"] = ", ".join(set(r["sources"]))

    if results:
        with open(output_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)

    high = sum(1 for r in results if r["tier"] == "HIGH")
    med = sum(1 for r in results if r["tier"] == "MEDIUM")
    low = sum(1 for r in results if r["tier"] == "LOW")
    print(f"Distressed leads: {len(results)} total")
    print(f"  🔴 HIGH (70+ pts): {high}")
    print(f"  🟡 MEDIUM (40-69): {med}")
    print(f"  🟢 LOW (<40):      {low}")
    print(f"Output: {output_file}")
    return results


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 normalize_distressed.py <source1.csv> [source2.csv ...] <output.csv>")
        sys.exit(1)
    # Last arg is output, rest are sources
    sources = sys.argv[1:-1]
    output = sys.argv[-1]
    normalize_and_score(sources, output)
