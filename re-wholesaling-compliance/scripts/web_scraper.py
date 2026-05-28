"""
Web Scraper for Wholesaling Regulatory Monitor
Scrapes 5 curated sources using Firecrawl (fallback: web_fetch via requests).
Extracts state-level regulatory signals.
"""

import os
import re
import time
import requests
from typing import Optional

SOURCES = [
    {
        "url": "https://resimpli.com/blog/wholesaling-laws-and-regulations/",
        "name": "ReSimpli",
        "focus": "State-by-state overview"
    },
    {
        "url": "https://www.realestateskills.com/blog/wholesaling-real-estate-legal",
        "name": "RealEstateSkills",
        "focus": "Legal status by state"
    },
    {
        "url": "https://leoninepublicaffairs.com/new-state-laws-for-real-estate-wholesaling-in-2025/",
        "name": "LeoninePR",
        "focus": "2025+ legislative updates"
    },
    {
        "url": "https://www.landbuyersalliance.com/real-estate-wholesaling-laws",
        "name": "LandBuyersAlliance",
        "focus": "State law summaries"
    },
    {
        "url": "https://realestatebees.com/statistics/is-wholesaling-real-estate-legal/",
        "name": "RealEstateBees",
        "focus": "Legality status data"
    }
]

STATE_RE_COMMISSION_URLS = {
    "IL": "https://idfpr.illinois.gov/LIC/realtors.asp",
    "KY": "https://krec.ky.gov/",
    "SC": "https://llr.sc.gov/rec/",
    "OK": "https://orec.ok.gov/",
    "AZ": "https://www.azre.gov/",
    "NY": "https://dos.ny.gov/licensing/real-estate-broker-salesperson",
    "MD": "https://www.dllr.state.md.us/license/rec/",
    "OH": "https://com.ohio.gov/divisions-and-programs/real-estate-and-professional-licensing",
    "CT": "https://portal.ct.gov/DCP/License-Services-Division/All-License-Applications/Real-Estate-Broker",
    "ND": "https://www.realestate.nd.gov/",
    "TN": "https://www.tn.gov/commerce/regboards/trec.html",
    "TX": "https://www.trec.texas.gov/",
    "FL": "https://www.myfloridalicense.com/DBPR/real-estate-commission/",
    "GA": "https://grec.state.ga.us/",
    "CO": "https://dre.colorado.gov/",
}

REGULATORY_KEYWORDS = [
    "wholesale", "wholesaling", "assignment", "equitable interest",
    "license required", "ban", "banned", "prohibited", "prohibited",
    "disclosure", "registration", "enforcement", "attorney general",
    "cease and desist", "fine", "penalty", "illegal"
]

STATE_NAMES = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR",
    "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE",
    "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID",
    "Illinois": "IL", "Indiana": "IN", "Iowa": "IA", "Kansas": "KS",
    "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
    "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS",
    "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV",
    "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY",
    "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK",
    "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC",
    "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT",
    "Vermont": "VT", "Virginia": "VA", "Washington": "WA", "West Virginia": "WV",
    "Wisconsin": "WI", "Wyoming": "WY"
}


def _fetch_with_firecrawl(url: str, api_key: str) -> Optional[str]:
    """Fetch page content via Firecrawl API."""
    try:
        response = requests.post(
            "https://api.firecrawl.dev/v1/scrape",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={"url": url, "formats": ["markdown"]},
            timeout=30
        )
        if response.status_code == 200:
            data = response.json()
            return data.get("data", {}).get("markdown", "")
    except Exception:
        pass
    return None


def _fetch_fallback(url: str) -> Optional[str]:
    """Simple HTTP fallback — extracts visible text."""
    try:
        headers = {"User-Agent": "Mozilla/5.0 (compatible; RegulatoryMonitor/1.0)"}
        response = requests.get(url, headers=headers, timeout=20)
        if response.status_code == 200:
            # Strip HTML tags simply
            text = re.sub(r'<[^>]+>', ' ', response.text)
            text = re.sub(r'\s+', ' ', text)
            return text[:50000]  # Cap at 50k chars
    except Exception:
        pass
    return None


def extract_regulatory_signals(text: str, source_name: str) -> list:
    """
    Extract state + regulatory keyword combinations from text.
    Returns list of signal dicts: {state, state_code, snippet, source}
    """
    signals = []
    text_lower = text.lower()

    for state_name, state_code in STATE_NAMES.items():
        # Find state mentions
        pattern = re.compile(re.escape(state_name), re.IGNORECASE)
        for match in pattern.finditer(text):
            pos = match.start()
            # Get 300-char window around state mention
            window_start = max(0, pos - 50)
            window_end = min(len(text), pos + 300)
            window = text[window_start:window_end]
            window_lower = window.lower()

            # Check if any regulatory keyword is in the window
            for keyword in REGULATORY_KEYWORDS:
                if keyword in window_lower:
                    signals.append({
                        "state": state_name,
                        "state_code": state_code,
                        "keyword": keyword,
                        "snippet": window.strip()[:250],
                        "source": source_name
                    })
                    break  # One signal per state mention is enough

    return signals


def scrape_all_sources(verbose: bool = True) -> dict:
    """
    Scrape all 5 sources and extract regulatory signals.
    Returns dict: {state_code: [signals]}
    """
    firecrawl_key = os.environ.get("FIRECRAWL_API_KEY")
    signals_by_state = {}

    for source in SOURCES:
        url = source["url"]
        name = source["name"]
        if verbose:
            print(f"  Scraping {name}...")

        text = None
        if firecrawl_key:
            text = _fetch_with_firecrawl(url, firecrawl_key)
        if not text:
            text = _fetch_fallback(url)

        if not text:
            if verbose:
                print(f"    ⚠️  Failed to fetch {name}")
            continue

        signals = extract_regulatory_signals(text, name)
        if verbose:
            print(f"    → {len(signals)} regulatory signals found")

        for signal in signals:
            state_code = signal["state_code"]
            if state_code not in signals_by_state:
                signals_by_state[state_code] = []
            signals_by_state[state_code].append(signal)

        time.sleep(1)  # Polite crawl delay

    return signals_by_state


def scrape_state_commissions(states: list = None, verbose: bool = True) -> dict:
    """
    Scrape state RE commission advisory pages for the given states.
    Returns dict: {state_code: text_content}
    """
    if states is None:
        states = list(STATE_RE_COMMISSION_URLS.keys())

    firecrawl_key = os.environ.get("FIRECRAWL_API_KEY")
    commission_content = {}

    for state in states:
        url = STATE_RE_COMMISSION_URLS.get(state)
        if not url:
            continue

        if verbose:
            print(f"  Checking {state} RE Commission...")

        text = None
        if firecrawl_key:
            text = _fetch_with_firecrawl(url, firecrawl_key)
        if not text:
            text = _fetch_fallback(url)

        if text:
            # Check for wholesaling-related content
            has_signal = any(kw in text.lower() for kw in REGULATORY_KEYWORDS)
            if has_signal:
                commission_content[state] = text[:5000]
                if verbose:
                    print(f"    → Wholesaling content found")
        time.sleep(1)

    return commission_content
