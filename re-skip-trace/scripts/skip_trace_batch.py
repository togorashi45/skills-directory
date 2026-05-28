#!/usr/bin/env python3
"""
skip_trace_batch.py — Submit lead list to BatchSkipTracing API.
Usage: BATCH_SKIP_TRACING_KEY=your_key python3 skip_trace_batch.py leads_clean.csv leads_enriched.csv

API docs: https://batchskiptracing.com/api-docs
Cost: ~$0.12-0.18/record
"""

import csv
import json
import os
import sys
import time

import requests

BST_API_KEY = os.environ.get("BATCH_SKIP_TRACING_KEY", "")
BST_BASE = "https://api.batchskiptracing.com/api"


def submit_batch(records: list[dict]) -> list[dict]:
    """Submit a batch of records to BatchSkipTracing."""
    payload = {
        "list": [
            {
                "propertyAddress": r.get("address", ""),
                "propertyCity": r.get("city", ""),
                "propertyState": r.get("state", ""),
                "propertyZip": r.get("zip", ""),
                "firstName": r.get("owner_name", "").split()[0]
                if r.get("owner_name")
                else "",
                "lastName": " ".join(r.get("owner_name", "").split()[1:])
                if r.get("owner_name")
                else "",
            }
            for r in records
        ]
    }
    resp = requests.post(
        f"{BST_BASE}/batch",
        headers={"x-api-key": BST_API_KEY, "Content-Type": "application/json"},
        json=payload,
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json().get("results", [])


def run_skip_trace(input_file: str, output_file: str, batch_size: int = 100):
    if not BST_API_KEY:
        print("ERROR: BATCH_SKIP_TRACING_KEY environment variable not set.")
        print("Get your key at: https://batchskiptracing.com")
        sys.exit(1)

    with open(input_file, newline="") as f:
        rows = list(csv.DictReader(f))

    print(f"Processing {len(rows)} records in batches of {batch_size}...")
    total_batches = (len(rows) + batch_size - 1) // batch_size
    estimated_cost = len(rows) * 0.15
    print(f"Estimated cost: ${estimated_cost:.2f} ({len(rows)} records × $0.15 avg)")

    all_results = []
    for i in range(0, len(rows), batch_size):
        batch = rows[i : i + batch_size]
        batch_num = i // batch_size + 1
        print(f"  Batch {batch_num}/{total_batches} ({len(batch)} records)...")
        try:
            results = submit_batch(batch)
            all_results.extend(results)
        except requests.HTTPError as e:
            print(f"  ERROR in batch {batch_num}: {e}")
        time.sleep(1)  # Rate limit courtesy

    if all_results:
        with open(output_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=all_results[0].keys())
            writer.writeheader()
            writer.writerows(all_results)

    print(f"\nDone. {len(all_results)} records enriched → {output_file}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: BATCH_SKIP_TRACING_KEY=key python3 skip_trace_batch.py <input.csv> <output.csv> [batch_size]")
        sys.exit(1)
    batch_size = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    run_skip_trace(sys.argv[1], sys.argv[2], batch_size)
