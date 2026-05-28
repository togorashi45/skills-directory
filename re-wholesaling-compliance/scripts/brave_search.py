"""
Brave Search News Scanner for Wholesaling Regulatory Monitor
Searches for recent legislation and enforcement news.
"""

import os
import time
import requests
from typing import Optional

BRAVE_API_KEY = os.environ.get("BRAVE_SEARCH_API_KEY", "BSAAwGvzLgZb3c9NVfKuCCsGiRvgWnD")
BRAVE_BASE = "https://api.search.brave.com/res/v1/news/search"

BASE_QUERIES = [
    '"wholesaling real estate law 2026"',
    '"real estate assignment regulation"',
    '"predatory wholesaler legislation"',
    '"real estate wholesaling license requirement"',
    '"wholesaling real estate banned"',
    '"equitable interest real estate law"',
]

RED_YELLOW_STATES = [
    "Illinois", "Kentucky", "South Carolina", "Oklahoma", "Arizona", "New York",
    "Maryland", "Ohio", "Connecticut", "North Dakota", "Tennessee"
]


def search_news(query: str, freshness: str = "pm") -> list:
    """
    Search Brave News.
    freshness: pd=day, pw=week, pm=month, py=year
    Returns list of article dicts.
    """
    headers = {
        "Accept": "application/json",
        "Accept-Encoding": "gzip",
        "X-Subscription-Token": BRAVE_API_KEY,
    }
    params = {
        "q": query,
        "count": 10,
        "freshness": freshness,
        "country": "US",
        "search_lang": "en",
    }
    try:
        response = requests.get(BRAVE_BASE, headers=headers, params=params, timeout=15)
        if response.status_code == 200:
            data = response.json()
            return data.get("results", [])
        elif response.status_code == 429:
            print("  ⚠️  Brave Search rate limited — waiting 5s")
            time.sleep(5)
            return []
    except Exception as e:
        print(f"  ⚠️  Brave Search error: {e}")
    return []


def run_news_scan(verbose: bool = True) -> dict:
    """
    Run all base queries + per-state queries for red/yellow states.
    Returns dict: {state_code_or_"general": [articles]}
    """
    results = {"general": []}

    # Base queries
    for query in BASE_QUERIES:
        if verbose:
            print(f"  Searching: {query[:60]}...")
        articles = search_news(query)
        results["general"].extend(articles)
        if verbose:
            print(f"    → {len(articles)} articles")
        time.sleep(0.5)

    # Per-state queries for at-risk states
    state_abbrev = {
        "Illinois": "IL", "Kentucky": "KY", "South Carolina": "SC",
        "Oklahoma": "OK", "Arizona": "AZ", "New York": "NY",
        "Maryland": "MD", "Ohio": "OH", "Connecticut": "CT",
        "North Dakota": "ND", "Tennessee": "TN"
    }

    for state in RED_YELLOW_STATES:
        query = f'"wholesaling real estate" "{state}" law OR regulation OR ban OR enforcement'
        if verbose:
            print(f"  {state} news scan...")
        articles = search_news(query)
        if articles:
            code = state_abbrev.get(state, state[:2].upper())
            if code not in results:
                results[code] = []
            results[code].extend(articles)
            if verbose:
                print(f"    → {len(articles)} articles")
        time.sleep(0.5)

    total = sum(len(v) for v in results.values())
    if verbose:
        print(f"  News scan complete: {total} total articles")

    return results


def extract_relevant_snippets(articles: list, state_filter: Optional[str] = None) -> list:
    """
    Extract meaningful snippets from articles.
    Optionally filter to articles mentioning a specific state name.
    """
    snippets = []
    for article in articles:
        title = article.get("title", "")
        description = article.get("description", "")
        url = article.get("url", "")
        age = article.get("age", "")

        if state_filter and state_filter.lower() not in (title + description).lower():
            continue

        snippets.append({
            "title": title,
            "snippet": description[:300],
            "url": url,
            "age": age,
        })

    return snippets
