"""
Diff Engine for Wholesaling Regulatory Monitor
Compares current month's state snapshot to previous month's snapshot.
Detects zone changes, new bills, new laws, new enforcement actions.
"""

import json
import os
from datetime import datetime
from typing import Optional


SNAPSHOT_DIR = os.path.join(
    os.path.dirname(__file__), "..", "data", "snapshots"
)


def load_snapshot(year: int, month: int) -> Optional[dict]:
    """Load a snapshot file for the given year/month. Returns None if not found."""
    filename = f"snapshot-{year:04d}-{month:02d}.json"
    path = os.path.join(SNAPSHOT_DIR, filename)
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None


def save_snapshot(data: dict, year: int, month: int):
    """Save a snapshot for the given year/month."""
    os.makedirs(SNAPSHOT_DIR, exist_ok=True)
    filename = f"snapshot-{year:04d}-{month:02d}.json"
    path = os.path.join(SNAPSHOT_DIR, filename)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    return path


def get_previous_month(year: int, month: int) -> tuple:
    """Return (year, month) for the previous month."""
    if month == 1:
        return year - 1, 12
    return year, month - 1


def diff_states(prev_snapshot: dict, curr_snapshot: dict) -> dict:
    """
    Compare two snapshots and return detected changes.
    Returns: {
        "zone_changes": [...],
        "new_bills": {...},
        "new_laws": {...},
        "new_enforcement": {...},
        "summary": {...}
    }
    """
    changes = {
        "zone_changes": [],
        "new_bills": {},
        "new_laws": {},
        "new_enforcement": {},
        "summary": {
            "total_changes": 0,
            "states_with_changes": [],
            "red_count": 0,
            "yellow_count": 0,
            "green_count": 0,
        }
    }

    prev_states = prev_snapshot.get("states", {}) if prev_snapshot else {}
    curr_states = curr_snapshot.get("states", {})

    for state_code, curr in curr_states.items():
        prev = prev_states.get(state_code, {})
        state_name = curr.get("name", state_code)
        has_change = False

        # Zone change
        prev_zone = prev.get("zone", "unknown")
        curr_zone = curr.get("zone", "unknown")
        if prev_zone != curr_zone and prev_snapshot is not None:
            changes["zone_changes"].append({
                "state": state_name,
                "state_code": state_code,
                "previous_zone": prev_zone,
                "new_zone": curr_zone,
                "reason": curr.get("summary", ""),
                "effective_date": curr.get("zone_since", ""),
            })
            has_change = True

        # New bills
        prev_bills = set(prev.get("active_bills", []))
        curr_bills = set(curr.get("active_bills", []))
        new_bills = curr_bills - prev_bills
        if new_bills:
            changes["new_bills"][state_code] = {
                "state": state_name,
                "bills": list(new_bills)
            }
            has_change = True

        # New laws in effect
        prev_laws = set(prev.get("laws_in_effect", []))
        curr_laws = set(curr.get("laws_in_effect", []))
        new_laws = curr_laws - prev_laws
        if new_laws:
            changes["new_laws"][state_code] = {
                "state": state_name,
                "laws": list(new_laws)
            }
            has_change = True

        # New enforcement actions
        prev_enf = set(prev.get("enforcement_actions", []))
        curr_enf = set(curr.get("enforcement_actions", []))
        new_enf = curr_enf - prev_enf
        if new_enf:
            changes["new_enforcement"][state_code] = {
                "state": state_name,
                "actions": list(new_enf)
            }
            has_change = True

        if has_change:
            changes["summary"]["states_with_changes"].append(state_code)

        # Zone counts
        zone = curr_zone
        if zone == "red":
            changes["summary"]["red_count"] += 1
        elif zone == "yellow":
            changes["summary"]["yellow_count"] += 1
        else:
            changes["summary"]["green_count"] += 1

    changes["summary"]["total_changes"] = (
        len(changes["zone_changes"]) +
        len(changes["new_bills"]) +
        len(changes["new_laws"]) +
        len(changes["new_enforcement"])
    )

    return changes


def build_snapshot_from_signals(
    current_state_table: dict,
    legiscan_hits: dict,
    web_signals: dict,
    reddit_hits: list,
    news_results: dict,
    run_date: str
) -> dict:
    """
    Build a new monthly snapshot by merging:
    - Current state table (baseline)
    - LegiScan bill hits
    - Web scrape signals
    - Reddit flags
    - News results
    
    Returns updated state snapshot dict.
    """
    import copy
    snapshot = {
        "generated": run_date,
        "states": copy.deepcopy(current_state_table.get("states", {}))
    }

    # Integrate LegiScan hits
    for state_code, bills in legiscan_hits.items():
        if state_code not in snapshot["states"]:
            continue
        bill_numbers = []
        for bill in bills:
            bill_number = bill.get("bill_number", "")
            bill_title = bill.get("title", "")[:80]
            if bill_number:
                entry = f"{bill_number}: {bill_title}"
                existing = snapshot["states"][state_code].get("active_bills", [])
                if entry not in existing:
                    existing.append(entry)
                    snapshot["states"][state_code]["active_bills"] = existing

    # Update last_updated for all states
    for state_code in snapshot["states"]:
        snapshot["states"][state_code]["last_updated"] = run_date

    return snapshot
