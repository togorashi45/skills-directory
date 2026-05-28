"""
Reddit Scanner for Wholesaling Regulatory Monitor
Uses the reddit-scrapper skill approach: public JSON endpoints.
No API key required — read-only public access.
"""

import time
import requests
from typing import Optional

SUBREDDITS = [
    "WholesaleRealestate",
    "realestateinvesting",
    "Flipping",
]

KEYWORDS = [
    "law", "legal", "illegal", "regulation", "banned", "license",
    "disclosure", "fine", "cease and desist", "attorney general",
    "enforcement", "prohibited", "wholesaling ban", "license required",
    "predatory", "SB ", "HB ", "bill ", "legislation"
]

HEADERS = {
    "User-Agent": "RegulatoryMonitor/1.0 (RE Reset AI; research only)"
}


def search_subreddit(subreddit: str, query: str, limit: int = 25) -> list:
    """Search a subreddit using Reddit's public search JSON endpoint."""
    url = f"https://www.reddit.com/r/{subreddit}/search.json"
    params = {
        "q": query,
        "restrict_sr": 1,
        "sort": "new",
        "t": "month",
        "limit": limit,
    }
    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=15)
        if response.status_code == 200:
            data = response.json()
            posts = data.get("data", {}).get("children", [])
            return [p["data"] for p in posts]
        elif response.status_code == 429:
            print("  ⚠️  Reddit rate limited — waiting 10s")
            time.sleep(10)
            return []
    except Exception as e:
        print(f"  ⚠️  Reddit error for r/{subreddit}: {e}")
    return []


def get_hot_posts(subreddit: str, limit: int = 50) -> list:
    """Get hot posts from a subreddit — broad sweep for keyword matching."""
    url = f"https://www.reddit.com/r/{subreddit}/new.json"
    params = {"limit": limit}
    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=15)
        if response.status_code == 200:
            data = response.json()
            posts = data.get("data", {}).get("children", [])
            return [p["data"] for p in posts]
    except Exception:
        pass
    return []


def filter_regulatory_posts(posts: list) -> list:
    """Filter posts that contain regulatory keywords."""
    hits = []
    for post in posts:
        title = post.get("title", "").lower()
        selftext = post.get("selftext", "").lower()
        combined = title + " " + selftext

        for keyword in KEYWORDS:
            if keyword.lower() in combined:
                hits.append({
                    "subreddit": post.get("subreddit"),
                    "title": post.get("title", ""),
                    "url": f"https://reddit.com{post.get('permalink', '')}",
                    "score": post.get("score", 0),
                    "created_utc": post.get("created_utc", 0),
                    "keyword_matched": keyword,
                    "snippet": post.get("selftext", "")[:300],
                })
                break

    return hits


def run_reddit_scan(verbose: bool = True) -> list:
    """
    Scan all target subreddits for regulatory posts from the past month.
    Returns list of flagged posts.
    """
    all_hits = []

    for subreddit in SUBREDDITS:
        if verbose:
            print(f"  Scanning r/{subreddit}...")

        # Search for regulatory terms
        search_queries = [
            "law regulation license",
            "banned illegal enforcement",
            "disclosure requirement",
            "attorney general wholesaling",
        ]

        all_posts = []
        for query in search_queries:
            posts = search_subreddit(subreddit, query)
            all_posts.extend(posts)
            time.sleep(1)

        # Also get recent posts for broader keyword sweep
        recent = get_hot_posts(subreddit, limit=50)
        all_posts.extend(recent)

        # Deduplicate by URL
        seen = set()
        unique_posts = []
        for post in all_posts:
            permalink = post.get("permalink", "")
            if permalink not in seen:
                seen.add(permalink)
                unique_posts.append(post)

        hits = filter_regulatory_posts(unique_posts)
        all_hits.extend(hits)

        if verbose:
            print(f"    → {len(hits)} regulatory posts flagged from {len(unique_posts)} scanned")

        time.sleep(2)  # Polite delay between subreddits

    if verbose:
        print(f"  Reddit scan complete: {len(all_hits)} total flagged posts")

    return all_hits
