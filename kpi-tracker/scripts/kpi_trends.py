#!/usr/bin/env python3
"""KPI trends helper for reporting skills."""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import median
from typing import Dict, List

DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d"]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Compute KPI trends")
    p.add_argument("--input", required=True, help="CSV/JSON dataset of opportunities")
    p.add_argument("--start", help="Start date inclusive (YYYY-MM-DD)")
    p.add_argument("--end", help="End date inclusive (YYYY-MM-DD)")
    p.add_argument("--offer-field", dest="offer_field", default="offers_made")
    p.add_argument("--accepted-field", dest="accepted_field", default="offers_accepted")
    p.add_argument("--profit-field", dest="profit_field", default="net_profit")
    p.add_argument("--close-date-field", dest="close_date_field", default="close_date")
    p.add_argument("--created-field", dest="created_field", default="created_at")
    p.add_argument("--response-min-field", dest="response_min_field", default="response_minutes")
    p.add_argument("--stage-field", dest="stage_field", default="stage")
    return p.parse_args()


def load_rows(path: Path) -> List[Dict[str, str]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text())
        return data["rows"] if isinstance(data, dict) and "rows" in data else data
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def parse_date(raw: str) -> datetime | None:
    if not raw:
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            continue
    return None


def filter_rows(rows: List[Dict[str, str]], start: str | None, end: str | None, created_field: str) -> List[Dict[str, str]]:
    if not start and not end:
        return rows
    start_dt = datetime.strptime(start, "%Y-%m-%d") if start else None
    end_dt = datetime.strptime(end, "%Y-%m-%d") if end else None
    filtered = []
    for row in rows:
        dt = parse_date(row.get(created_field, ""))
        if not dt:
            continue
        if start_dt and dt < start_dt:
            continue
        if end_dt and dt > end_dt:
            continue
        filtered.append(row)
    return filtered


def safe_float(value, default: float = 0.0) -> float:
    try:
        return float(value)
    except Exception:
        return default


def avg(values: List[float]) -> float:
    return round(sum(values) / len(values), 2) if values else 0.0


def compute(rows: List[Dict[str, str]], args: argparse.Namespace) -> Dict[str, float]:
    total_offers = sum(int(row.get(args.offer_field, 0) or 0) for row in rows)
    accepted = sum(int(row.get(args.accepted_field, 0) or 0) for row in rows)
    profits = [safe_float(row.get(args.profit_field, 0)) for row in rows if row.get(args.profit_field)]
    close_durations = []
    for row in rows:
        created = parse_date(row.get(args.created_field, ""))
        closed = parse_date(row.get(args.close_date_field, ""))
        if created and closed:
            close_durations.append((closed - created).days)
    response_times = [safe_float(row.get(args.response_min_field, 0)) for row in rows if row.get(args.response_min_field)]

    stage_counts = defaultdict(int)
    for row in rows:
        stage = row.get(args.stage_field)
        if stage:
            stage_counts[stage] += 1

    return {
        "records": len(rows),
        "offers_made": total_offers,
        "offers_accepted": accepted,
        "win_rate": round((accepted / total_offers) * 100, 1) if total_offers else 0.0,
        "avg_profit": avg(profits),
        "median_profit": round(median(profits), 2) if profits else 0.0,
        "avg_close_days": avg(close_durations),
        "avg_response_minutes": avg(response_times),
        "stage_counts": stage_counts,
    }


def main() -> None:
    args = parse_args()
    rows = load_rows(Path(args.input))
    rows = filter_rows(rows, args.start, args.end, args.created_field)
    print(json.dumps(compute(rows, args), indent=2, default=list))


if __name__ == "__main__":
    main()
