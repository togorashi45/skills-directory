#!/usr/bin/env python3
"""Market snapshot helper.

Aggregates MLS or data feed rows into weekly stats: new listings, pendings,
price change counts, average DOM, median price, etc.
"""
from __future__ import annotations

import argparse
import csv
import json
from statistics import mean, median
from pathlib import Path
from typing import Dict, List


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Compute weekly market snapshot")
    p.add_argument("--input", required=True, help="CSV/JSON market feed")
    p.add_argument("--market", default="DFW", help="Market label")
    p.add_argument("--period", default="7d", help="Reporting window label (used in output only)")
    p.add_argument("--status-field", dest="status_field", default="status")
    p.add_argument("--price-field", dest="price_field", default="list_price")
    p.add_argument("--dom-field", dest="dom_field", default="dom")
    p.add_argument("--change-flag-field", dest="change_field", default="price_changed")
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


def compute(rows: List[Dict[str, str]], args: argparse.Namespace) -> Dict:
    stats = {
        "market": args.market,
        "period": args.period,
        "new_listings": 0,
        "pendings": 0,
        "closed": 0,
        "price_changes": 0,
        "avg_dom": 0.0,
        "median_price": 0.0
    }
    dom_values = []
    price_values = []
    for row in rows:
        status = (row.get(args.status_field) or "").lower()
        if status in {"active", "new"}:
            stats["new_listings"] += 1
        if status in {"pending", "under contract"}:
            stats["pendings"] += 1
        if status in {"closed", "sold"}:
            stats["closed"] += 1
        if str(row.get(args.change_field, "")).lower() in {"1", "true", "yes"}:
            stats["price_changes"] += 1
        dom = safe_float(row.get(args.dom_field, 0))
        if dom:
            dom_values.append(dom)
        price = safe_float(row.get(args.price_field, 0))
        if price:
            price_values.append(price)
    stats["avg_dom"] = round(mean(dom_values), 1) if dom_values else 0.0
    stats["median_price"] = round(median(price_values), 0) if price_values else 0.0
    return stats


def main() -> None:
    args = parse_args()
    rows = load_rows(Path(args.input))
    print(json.dumps(compute(rows, args), indent=2))


if __name__ == "__main__":
    main()
