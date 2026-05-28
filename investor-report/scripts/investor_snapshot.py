#!/usr/bin/env python3
"""Investor snapshot formatter.

Combines project, capital, and distribution data into an investor-facing
summary dict (progress %, capital deployed, pref returns, next milestones).
"""
from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List

DATE_FORMAT = "%Y-%m-%d"


@dataclass
class Project:
    project: str
    status: str
    capital_committed: float
    capital_called: float
    pref_rate: float
    distributions_paid: float
    timeline_phase: str
    next_milestone: str
    milestone_date: str


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Format investor snapshot data")
    p.add_argument("--input", required=True, help="CSV/JSON file with project rows")
    p.add_argument("--investor", help="Filter rows to a specific investor name/email")
    return p.parse_args()


def load_rows(path: Path) -> List[Dict[str, str]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text())
        return data["rows"] if isinstance(data, dict) and "rows" in data else data
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def to_project(row: Dict[str, str]) -> Project:
    def f(name: str, default: float = 0.0) -> float:
        try:
            return float(row.get(name, default) or default)
        except ValueError:
            return default

    return Project(
        project=row.get("project", "Unnamed"),
        status=row.get("status", ""),
        capital_committed=f("capital_committed"),
        capital_called=f("capital_called"),
        pref_rate=f("pref_rate"),
        distributions_paid=f("distributions_paid"),
        timeline_phase=row.get("timeline_phase", ""),
        next_milestone=row.get("next_milestone", ""),
        milestone_date=row.get("milestone_date", "")
    )


def summarize(projects: List[Project]) -> Dict:
    total_committed = sum(p.capital_committed for p in projects)
    total_called = sum(p.capital_called for p in projects)
    total_paid = sum(p.distributions_paid for p in projects)
    pref_due = sum((p.capital_called * (p.pref_rate / 100)) for p in projects)
    return {
        "generated_at": datetime.utcnow().isoformat(),
        "totals": {
            "capital_committed": round(total_committed, 2),
            "capital_called": round(total_called, 2),
            "distributions_paid": round(total_paid, 2),
            "pref_accrued": round(pref_due, 2),
            "pref_gap": round(max(pref_due - total_paid, 0), 2)
        },
        "projects": [p.__dict__ for p in projects]
    }


def main() -> None:
    args = parse_args()
    rows = load_rows(Path(args.input))
    if args.investor:
        rows = [row for row in rows if row.get("investor") == args.investor]
    projects = [to_project(row) for row in rows]
    if not projects:
        raise SystemExit("No projects found for snapshot")
    print(json.dumps(summarize(projects), indent=2))


if __name__ == "__main__":
    main()
