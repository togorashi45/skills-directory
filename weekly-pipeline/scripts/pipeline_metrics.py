#!/usr/bin/env python3
"""Pipeline metrics helper.

Loads CRM pipeline data from CSV or JSON and emits:
1. Stage-by-stage counts
2. Conversion rates between each stage
3. Stuck deal list based on inactivity days

Usage:
    python pipeline_metrics.py --input pipeline.csv --stage-field stage --date-field last_activity --stuck-threshold 14

CSV headers expected (customizable via CLI flags):
    deal_id,name,stage,last_activity,value
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Sequence

DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d", "%Y-%m-%d %H:%M:%S", "%m/%d/%Y %H:%M"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compute weekly pipeline metrics")
    parser.add_argument("--input", required=True, help="Path to CSV or JSON file")
    parser.add_argument("--stage-field", default="stage", help="Column name for stage")
    parser.add_argument("--date-field", default="last_activity", help="Column containing last-touched date")
    parser.add_argument("--value-field", default="value", help="Column containing deal value")
    parser.add_argument("--stuck-threshold", type=int, default=14, help="Days without activity before a deal is considered stuck")
    parser.add_argument("--ordered-stages", nargs="*", help="Explicit stage order, e.g. lead nurtured hot proposal contract closed")
    return parser.parse_args()


def load_rows(path: Path) -> List[Dict[str, str]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text())
        if isinstance(data, dict) and "rows" in data:
            data = data["rows"]
        if not isinstance(data, list):
            raise ValueError("JSON input must be a list or have a top-level 'rows' list")
        return data
    # assume CSV
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        return list(reader)


def parse_date(raw: str) -> datetime | None:
    if not raw:
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            continue
    return None


def stage_counts(rows: Sequence[Dict[str, str]], stage_field: str) -> Counter:
    return Counter(row.get(stage_field, "Unknown") or "Unknown" for row in rows)


def conversion_rates(rows: Sequence[Dict[str, str]], ordered_stages: Sequence[str], stage_field: str) -> Dict[str, float]:
    """Simple conversion math: downstream count / upstream count."""
    counts = stage_counts(rows, stage_field)
    rates: Dict[str, float] = {}
    for idx in range(1, len(ordered_stages)):
        downstream = ordered_stages[idx]
        upstream = ordered_stages[idx - 1]
        upstream_count = counts.get(upstream, 0)
        downstream_count = counts.get(downstream, 0)
        rates[f"{upstream}→{downstream}"] = round((downstream_count / upstream_count) * 100, 1) if upstream_count else 0.0
    return rates


def stuck_deals(rows: Sequence[Dict[str, str]], *, date_field: str, threshold_days: int) -> List[Dict[str, str]]:
    cutoff = datetime.utcnow() - timedelta(days=threshold_days)
    stuck: List[Dict[str, str]] = []
    for row in rows:
        last_touch = parse_date(row.get(date_field, ""))
        if not last_touch or last_touch <= cutoff:
            stuck.append(row)
    return stuck


def total_value(rows: Sequence[Dict[str, str]], stage_field: str, value_field: str) -> Dict[str, float]:
    totals: Dict[str, float] = defaultdict(float)
    for row in rows:
        stage = row.get(stage_field, "Unknown") or "Unknown"
        try:
            value = float(row.get(value_field, 0) or 0)
        except ValueError:
            value = 0.0
        totals[stage] += value
    return {stage: round(val, 2) for stage, val in totals.items()}


def main() -> None:
    args = parse_args()
    rows = load_rows(Path(args.input))
    if not rows:
        raise SystemExit("No rows found in input")

    counts = stage_counts(rows, args.stage_field)
    totals = total_value(rows, args.stage_field, args.value_field)
    ordered = args.ordered_stages or list(counts.keys())
    rates = conversion_rates(rows, ordered, args.stage_field) if len(ordered) > 1 else {}
    stuck = stuck_deals(rows, date_field=args.date_field, threshold_days=args.stuck_threshold)

    output = {
        "stage_counts": counts,
        "stage_value_totals": totals,
        "conversion_rates": rates,
        "stuck_deals": stuck,
        "generated_at": datetime.utcnow().isoformat()
    }
    print(json.dumps(output, indent=2, default=list))


if __name__ == "__main__":
    main()
