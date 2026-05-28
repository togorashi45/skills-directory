#!/usr/bin/env python3
"""
prep_leads.py — Clean and standardize lead list for skip tracing.
Usage: python3 prep_leads.py leads_raw.csv leads_clean.csv
"""

import csv
import re
import sys


def prep_leads(input_file, output_file):
    """Clean and standardize lead list for skip tracing."""
    seen = set()
    clean_rows = []
    skipped = 0

    with open(input_file, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Deduplicate on address+zip
            key = f"{row.get('address', '').strip().lower()}_{row.get('zip', '').strip()}"
            if key in seen:
                skipped += 1
                continue
            seen.add(key)

            # Skip PO boxes
            addr = row.get("address", "")
            if re.search(r"\bP\.?O\.?\s*BOX\b", addr, re.IGNORECASE):
                skipped += 1
                continue

            # Skip empty addresses
            if not addr.strip():
                skipped += 1
                continue

            # Standardize state
            row["state"] = row.get("state", "").upper().strip()

            # Normalize zip (5 digits)
            zip_raw = row.get("zip", "").strip()
            row["zip"] = zip_raw[:5] if len(zip_raw) >= 5 else zip_raw

            clean_rows.append(row)

    if clean_rows:
        with open(output_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=clean_rows[0].keys())
            writer.writeheader()
            writer.writerows(clean_rows)

    print(f"Input: {len(clean_rows) + skipped} rows")
    print(f"Skipped (dupe/PO Box/empty): {skipped}")
    print(f"Output: {len(clean_rows)} clean rows → {output_file}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 prep_leads.py <input.csv> <output.csv>")
        sys.exit(1)
    prep_leads(sys.argv[1], sys.argv[2])
