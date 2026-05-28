"""
LegiScan API Client
Searches for wholesaling-related legislation across all 50 states.
Requires LEGISCAN_API_KEY environment variable.
"""

import os
import time
import requests
from typing import Optional

LEGISCAN_BASE = "https://api.legiscan.com/"

SEARCH_TERMS = [
    "wholesale real estate",
    "real estate assignment",
    "equitable interest",
    "contract assignment",
    "predatory wholesaler",
    "unlicensed real estate",
]

STATE_CODES = [
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
    "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
    "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
    "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
    "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"
]


class LegiScanClient:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("LEGISCAN_API_KEY")
        if not self.api_key:
            raise ValueError(
                "LegiScan API key required. Set LEGISCAN_API_KEY env var.\n"
                "Get your free key at: https://legiscan.com/legiscan"
            )
        self.session = requests.Session()
        self._call_count = 0

    def _get(self, op: str, params: dict) -> dict:
        """Make a LegiScan API call."""
        params["key"] = self.api_key
        params["op"] = op
        try:
            response = self.session.get(LEGISCAN_BASE, params=params, timeout=15)
            response.raise_for_status()
            self._call_count += 1
            time.sleep(0.2)  # Rate limit: 5 req/sec max
            return response.json()
        except requests.RequestException as e:
            return {"status": "ERROR", "alert": {"message": str(e)}}

    def search(self, query: str, state: str = "ALL", year: int = 2) -> list:
        """
        Search bills by keyword.
        year: 1=all years, 2=current session (default), 3=recent years
        Returns list of bill summaries.
        """
        result = self._get("getSearch", {"query": query, "state": state, "year": year})
        if result.get("status") != "OK":
            return []
        search_result = result.get("searchresult", {})
        bills = []
        for key, value in search_result.items():
            if key == "summary":
                continue
            if isinstance(value, dict) and "bill_id" in value:
                bills.append(value)
        return bills

    def get_bill(self, bill_id: int) -> dict:
        """Get full bill details."""
        result = self._get("getBill", {"id": bill_id})
        if result.get("status") != "OK":
            return {}
        return result.get("bill", {})

    def scan_all_states(self, verbose: bool = True) -> dict:
        """
        Run all search terms across all states.
        Returns dict: {state_code: [bill_summaries]}
        """
        hits_by_state = {state: [] for state in STATE_CODES}

        for term in SEARCH_TERMS:
            if verbose:
                print(f"  Searching: '{term}'...")
            bills = self.search(term, state="ALL")
            for bill in bills:
                state = bill.get("state", "")
                if state in hits_by_state:
                    # Avoid duplicates by bill_id
                    existing_ids = [b.get("bill_id") for b in hits_by_state[state]]
                    if bill.get("bill_id") not in existing_ids:
                        hits_by_state[state].append(bill)

        if verbose:
            total = sum(len(v) for v in hits_by_state.values())
            print(f"  LegiScan: {total} bill hits across {self._call_count} API calls")

        return hits_by_state

    def get_bill_details_for_hits(self, hits_by_state: dict, max_per_state: int = 5) -> dict:
        """
        Fetch full bill details for the most relevant hits.
        Limits to max_per_state to control API usage.
        """
        details_by_state = {}
        for state, bills in hits_by_state.items():
            if not bills:
                continue
            state_details = []
            for bill in bills[:max_per_state]:
                bill_id = bill.get("bill_id")
                if bill_id:
                    detail = self.get_bill(bill_id)
                    if detail:
                        state_details.append(detail)
            if state_details:
                details_by_state[state] = state_details
        return details_by_state

    @property
    def call_count(self):
        return self._call_count
