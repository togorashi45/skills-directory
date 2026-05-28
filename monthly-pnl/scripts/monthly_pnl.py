#!/usr/bin/env python3
"""Monthly P&L helper.

Aggregates ledger data into monthly income/expense summaries, including
category totals and year-to-date comparisons.

Usage:
    python monthly_pnl.py --input ledger.csv --month 2026-03 --compare 2026-02

CSV schema expectation (customizable via flags):
    date,property,category,type,amount,notes
where `type` is `income` or `expense`.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Dict, List

DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Aggregate monthly P&L numbers")
    parser.add_argument("--input", required=True, help="CSV or JSON ledger export")
    parser.add_argument("--month", required=True, help="Target month in YYYY-MM format")
    parser.add_argument("--compare", help="Optional comparison month YYYY-MM")
    parser.add_argument("--date-field", default="date")
    parser.add_argument("--type-field", default="type")
    parser.add_argument("--category-field", default="category")
    parser.add_argument("--amount-field", default="amount")
    parser.add_argument("--property-field", default="property")
    return parser.parse_args()


def load_rows(path: Path) -> List[Dict[str, str]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text())
        if isinstance(data, dict) and "rows" in data:
            data = data["rows"]
        if not isinstance(data, list):
            raise ValueError("JSON input must be a list or have a 'rows' key")
        return data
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


def bucket_month(rows: List[Dict[str, str]], date_field: str) -> Dict[str, List[Dict[str, str]]]:
    buckets: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    for row in rows:
        dt = parse_date(row.get(date_field, ""))
        if not dt:
            continue
        key = dt.strftime("%Y-%m")
        buckets[key].append(row)
    return buckets


def summarize(rows: List[Dict[str, str]], *, type_field: str, category_field: str, amount_field: str, property_field: str) -> Dict[str, Dict[str, float]]:
    summary: Dict[str, Dict[str, float]] = {
        "income": defaultdict(float),
        "expense": defaultdict(float),
        "property_totals": defaultdict(float)
    }
    for row in rows:
        try:
            amount = float(row.get(amount_field, 0) or 0)
        except ValueError:
            amount = 0.0
        txn_type = (row.get(type_field) or "expense").lower()
        category = row.get(category_field, "Uncategorized") or "Uncategorized"
        prop = row.get(property_field, "General") or "General"
        summary.setdefault(txn_type, defaultdict(float))[category] += amount
        summary["property_totals"][prop] += amount if txn_type == "income" else -amount
    # finalize rounding
    return {
        key: {cat: round(val, 2) for cat, val in mapping.items()}
        for key, mapping in summary.items()
    }


def ytd_totals(rows: List[Dict[str, str]], target_month: str, *, type_field: str, amount_field: str) -> Dict[str, float]:
    year = target_month.split("-")[0]
    total_income = 0.0
    total_expense = 0.0
    for row in rows:
        dt = parse_date(row.get("date", ""))
        if not dt or str(dt.year) != year:
            continue
        try:
            amount = float(row.get(amount_field, 0) or 0)
        except ValueError:
            amount = 0.0
        txn_type = (row.get(type_field) or "expense").lower()
        if txn_type == "income":
            total_income += amount
        else:
            total_expense += amount
    return {"income": round(total_income, 2), "expense": round(total_expense, 2), "net": round(total_income - total_expense, 2)}


def main() -> None:
    args = parse_args()
    rows = load_rows(Path(args.input))
    if not rows:
        raise SystemExit("No ledger rows found")

    buckets = bucket_month(rows, args.date_field)
    current_rows = buckets.get(args.month, [])
    if not current_rows:
        raise SystemExit(f"No transactions found for {args.month}")
    summary = summarize(current_rows, type_field=args.type_field, category_field=args.category_field,
                        amount_field=args.amount_field, property_field=args.property_field)
    result = {
        "month": args.month,
        "income_by_category": summary.get("income", {}),
        "expense_by_category": summary.get("expense", {}),
        "property_totals": summary.get("property_totals", {}),
        "net": round(sum(summary.get("property_totals", {}).values()), 2),
        "ytd": ytd_totals(rows, args.month, type_field=args.type_field, amount_field=args.amount_field)
    }

    if args.compare and args.compare in buckets:
        comp_summary = summarize(buckets[args.compare], type_field=args.type_field, category_field=args.category_field,
                                 amount_field=args.amount_field, property_field=args.property_field)
        result["comparison"] = {
            "month": args.compare,
            "income": comp_summary.get("income", {}),
            "expense": comp_summary.get("expense", {}),
            "net": round(sum(comp_summary.get("property_totals", {}).values()), 2)
        }

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
