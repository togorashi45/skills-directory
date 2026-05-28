#!/usr/bin/env python3
"""Lead source ROI helper.

Ingests marketing spend + deal outcomes to compute cost per lead, cost per
appointment, cost per deal, and ROI per channel.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from typing import Dict, List


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Compute lead source ROI")
    p.add_argument("--input", required=True, help="CSV/JSON marketing performance export")
    p.add_argument("--channel-field", dest="channel_field", default="channel")
    p.add_argument("--spend-field", dest="spend_field", default="spend")
    p.add_argument("--lead-field", dest="lead_field", default="leads")
    p.add_argument("--deal-field", dest="deal_field", default="deals")
    p.add_argument("--revenue-field", dest="revenue_field", default="revenue")
    return p.parse_args()


def load_rows(path: Path) -> List[Dict[str, str]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text())
        return data["rows"] if isinstance(data, dict) and "rows" in data else data
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def safe_float(value, default: float = 0.0) -> float:
    try:
        return float(value)
    except Exception:
        return default


def safe_int(value, default: int = 0) -> int:
    try:
        return int(float(value))
    except Exception:
        return default


def compute(rows: List[Dict[str, str]], args: argparse.Namespace) -> Dict[str, Dict[str, float]]:
    stats: Dict[str, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for row in rows:
        channel = row.get(args.channel_field, "Unknown") or "Unknown"
        stats[channel]["spend"] += safe_float(row.get(args.spend_field, 0))
        stats[channel]["leads"] += safe_int(row.get(args.lead_field, 0))
        stats[channel]["deals"] += safe_int(row.get(args.deal_field, 0))
        stats[channel]["revenue"] += safe_float(row.get(args.revenue_field, 0))

    for channel, metrics in stats.items():
        leads = metrics.get("leads", 0) or 0
        deals = metrics.get("deals", 0) or 0
        spend = metrics.get("spend", 0) or 0.0
        revenue = metrics.get("revenue", 0) or 0.0
        metrics["cpl"] = round(spend / leads, 2) if leads else 0.0
        metrics["cpd"] = round(spend / deals, 2) if deals else 0.0
        metrics["deal_rate"] = round((deals / leads) * 100, 1) if leads else 0.0
        metrics["roi"] = round(((revenue - spend) / spend) * 100, 1) if spend else 0.0
        metrics["revenue_per_deal"] = round(revenue / deals, 2) if deals else 0.0
    return stats


def main() -> None:
    args = parse_args()
    rows = load_rows(Path(args.input))
    print(json.dumps(compute(rows, args), indent=2))


if __name__ == "__main__":
    main()
