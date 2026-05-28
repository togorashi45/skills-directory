#!/usr/bin/env python3
"""
Wholesaling Regulatory Monitor — Main Entrypoint
Runs the full monthly scan and delivers the report.

Usage:
    python run_scan.py              # Full scan
    python run_scan.py --dry-run    # Skip delivery, just generate report
    python run_scan.py --no-legiscan  # Skip LegiScan (use if no API key)

Requires:
    LEGISCAN_API_KEY — get free at https://legiscan.com/legiscan
    FIRECRAWL_API_KEY — already in env on Mac Mini
"""

import os
import sys
import json
import argparse
from datetime import datetime

# Add scripts dir to path
sys.path.insert(0, os.path.dirname(__file__))

from diff_engine import load_snapshot, save_snapshot, get_previous_month, diff_states, build_snapshot_from_signals
from web_scraper import scrape_all_sources, scrape_state_commissions
from brave_search import run_news_scan, extract_relevant_snippets
from reddit_scanner import run_reddit_scan
from report_generator import (
    generate_report, save_report_locally, push_to_notion, push_to_drive, send_telegram_summary
)

# Paths
WORKSPACE = os.path.join(os.path.dirname(__file__), "..")
STATE_TABLE_PATH = os.path.join(WORKSPACE, "data", "state-table.json")


def load_state_table() -> dict:
    with open(STATE_TABLE_PATH) as f:
        return json.load(f)


def save_state_table(data: dict):
    with open(STATE_TABLE_PATH, "w") as f:
        json.dump(data, f, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Wholesaling Regulatory Monitor")
    parser.add_argument("--dry-run", action="store_true", help="Skip delivery — just generate report")
    parser.add_argument("--no-legiscan", action="store_true", help="Skip LegiScan scan (use if no API key yet)")
    parser.add_argument("--no-reddit", action="store_true", help="Skip Reddit scan")
    parser.add_argument("--verbose", action="store_true", default=True, help="Verbose output")
    args = parser.parse_args()

    now = datetime.now()
    year, month = now.year, now.month
    prev_year, prev_month = get_previous_month(year, month)

    curr_month_label = now.strftime("%B %Y")
    prev_month_label = datetime(prev_year, prev_month, 1).strftime("%B %Y")

    print(f"\n{'='*60}")
    print(f"WHOLESALING REGULATORY MONITOR — {curr_month_label}")
    print(f"{'='*60}\n")

    # ─── STEP 1: Load previous snapshot ──────────────────────────
    print("📂 Loading previous snapshot...")
    prev_snapshot = load_snapshot(prev_year, prev_month)
    if prev_snapshot:
        print(f"  Found: snapshot-{prev_year:04d}-{prev_month:02d}.json")
    else:
        print(f"  ⚠️  No previous snapshot found — first run baseline mode")

    # Load current state table as baseline
    print("📊 Loading state table baseline...")
    state_table = load_state_table()
    print(f"  Loaded {len(state_table.get('states', {}))} states")

    # ─── STEP 2: LegiScan ────────────────────────────────────────
    legiscan_hits = {}
    if not args.no_legiscan:
        legiscan_key = os.environ.get("LEGISCAN_API_KEY")
        if legiscan_key:
            print("\n🏛️  Running LegiScan API scan...")
            try:
                from legiscan_client import LegiScanClient
                client = LegiScanClient(legiscan_key)
                legiscan_hits = client.scan_all_states(verbose=args.verbose)
                print(f"  LegiScan: {client.call_count} API calls used")
            except Exception as e:
                print(f"  ⚠️  LegiScan error: {e}")
        else:
            print("\n⚠️  LEGISCAN_API_KEY not set — skipping LegiScan")
            print("   Get your free key at: https://legiscan.com/legiscan")
            print("   Then: export LEGISCAN_API_KEY=your_key_here")
    else:
        print("\n⏭️  LegiScan skipped (--no-legiscan flag)")

    # ─── STEP 3: Web Scraping ────────────────────────────────────
    print("\n🌐 Scraping regulatory web sources...")
    try:
        web_signals = scrape_all_sources(verbose=args.verbose)
        print(f"  Web scrape: signals in {len(web_signals)} states")
    except Exception as e:
        print(f"  ⚠️  Web scrape error: {e}")
        web_signals = {}

    print("\n🏢 Checking state RE commission sites...")
    try:
        commission_content = scrape_state_commissions(verbose=args.verbose)
        print(f"  Commissions: content found in {len(commission_content)} states")
    except Exception as e:
        print(f"  ⚠️  Commission scrape error: {e}")
        commission_content = {}

    # ─── STEP 4: Brave Search ────────────────────────────────────
    print("\n📰 Running Brave Search news scan...")
    try:
        news_results = run_news_scan(verbose=args.verbose)
        general_snippets = extract_relevant_snippets(news_results.get("general", []))
    except Exception as e:
        print(f"  ⚠️  Brave Search error: {e}")
        news_results = {}
        general_snippets = []

    # ─── STEP 5: Reddit ──────────────────────────────────────────
    reddit_hits = []
    if not args.no_reddit:
        print("\n💬 Scanning Reddit...")
        try:
            reddit_hits = run_reddit_scan(verbose=args.verbose)
        except Exception as e:
            print(f"  ⚠️  Reddit scan error: {e}")
    else:
        print("\n⏭️  Reddit skipped (--no-reddit flag)")

    # ─── STEP 6: Build current snapshot ──────────────────────────
    print("\n🔨 Building current snapshot...")
    run_date = now.strftime("%Y-%m-%d")
    curr_snapshot = build_snapshot_from_signals(
        state_table, legiscan_hits, web_signals, reddit_hits, news_results, run_date
    )
    print(f"  Snapshot built: {len(curr_snapshot['states'])} states")

    # ─── STEP 7: Diff ────────────────────────────────────────────
    print("\n🔍 Running diff engine...")
    changes = diff_states(prev_snapshot, curr_snapshot)
    print(f"  Changes detected: {changes['summary']['total_changes']}")
    if changes["zone_changes"]:
        print(f"  ⚠️  Zone changes: {[z['state'] for z in changes['zone_changes']]}")

    # ─── STEP 8: Generate report ──────────────────────────────────
    print("\n📝 Generating report...")
    report = generate_report(
        changes, curr_snapshot, prev_month_label, curr_month_label,
        news_snippets=general_snippets[:10],
        reddit_hits=reddit_hits[:10],
    )
    report_path = save_report_locally(report, year, month)
    print(f"  Saved: {report_path}")

    # ─── STEP 9: Save snapshot & update state table ───────────────
    print("\n💾 Saving snapshot and updating state table...")
    snap_path = save_snapshot(curr_snapshot, year, month)
    print(f"  Snapshot: {snap_path}")
    save_state_table(curr_snapshot)
    print(f"  State table updated")

    # ─── STEP 10: Deliver ────────────────────────────────────────
    if not args.dry_run:
        print("\n📤 Delivering report...")
        
        # Notion
        title = f"Wholesaling Regulatory Report — {curr_month_label}"
        push_to_notion(report, title)

        # Drive
        push_to_drive(report_path)

        # Telegram
        tg_message = send_telegram_summary(changes, curr_month_label)
        if tg_message:
            # Write message to a temp file for the cron job to pick up
            tg_path = os.path.join(WORKSPACE, "data", "pending-telegram.txt")
            with open(tg_path, "w") as f:
                f.write(tg_message)
            print(f"  📱 Telegram summary queued: {tg_path}")
    else:
        print("\n⏭️  Delivery skipped (--dry-run)")
        print(f"\nReport preview (first 500 chars):\n")
        print(report[:500])
        print("...")

    print(f"\n{'='*60}")
    print(f"✅ SCAN COMPLETE — {curr_month_label}")
    print(f"   Changes: {changes['summary']['total_changes']}")
    print(f"   Red zone: {changes['summary']['red_count']} states")
    print(f"   Yellow zone: {changes['summary']['yellow_count']} states")
    print(f"   Green zone: {changes['summary']['green_count']} states")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
