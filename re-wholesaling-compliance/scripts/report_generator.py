"""
Report Generator for Wholesaling Regulatory Monitor
Builds the monthly change report and delivers it to Notion, Drive, and Telegram.
"""

import os
import json
import subprocess
from datetime import datetime


NOTION_TOKEN = os.environ.get("NOTION_API_KEY", "[YOUR_NOTION_API_KEY]")
NOTION_SOPS_DB = os.environ.get("NOTION_SOPS_DB_ID", "")  # Set to SOPs database ID
DRIVE_FOLDER = "1EPakHgKl7eOlInEZN0kLeD2Y-WI5lQSb"
TELEGRAM_CHAT_ID = "7410871077"


ZONE_EMOJI = {
    "red": "🔴",
    "yellow": "🟡",
    "green": "🟢",
    "unknown": "⚪"
}


def generate_report(
    changes: dict,
    curr_snapshot: dict,
    prev_month_label: str,
    curr_month_label: str,
    news_snippets: list = None,
    reddit_hits: list = None,
) -> str:
    """Generate the full markdown report."""

    run_date = datetime.now().strftime("%B %d, %Y")
    total_changes = changes["summary"]["total_changes"]
    states_changed = len(changes["summary"]["states_with_changes"])

    # Executive summary
    zone_changes = changes.get("zone_changes", [])
    exec_lines = []
    if zone_changes:
        for z in zone_changes[:3]:
            exec_lines.append(
                f"{z['state']} moved from **{z['previous_zone'].upper()}** to **{z['new_zone'].upper()}**."
            )
    if not exec_lines:
        exec_lines = ["No zone changes detected this month. Regulatory landscape stable."]

    # Build report sections
    report = f"""# Regulatory Change Report — {curr_month_label}

**Generated:** {run_date}
**Compared to:** {prev_month_label}
**States Scanned:** 50
**Changes Detected:** {total_changes} ({states_changed} states affected)

---

## 1. Executive Summary

{chr(10).join(exec_lines)}

---

## 2. New Bills Introduced

"""
    new_bills = changes.get("new_bills", {})
    if new_bills:
        report += "| State | Bill(s) | Notes |\n|-------|---------|-------|\n"
        for state_code, info in new_bills.items():
            bills_str = ", ".join(info["bills"][:3])
            report += f"| {info['state']} | {bills_str} | Monitoring |\n"
    else:
        report += "_No new bills detected this month._\n"

    report += "\n---\n\n## 3. Bills That Advanced\n\n"
    report += "_See New Bills section. Advancement tracking requires LegiScan historical data._\n"

    report += "\n---\n\n## 4. Laws That Took Effect This Month\n\n"
    new_laws = changes.get("new_laws", {})
    if new_laws:
        for state_code, info in new_laws.items():
            for law in info["laws"]:
                report += f"- **{info['state']}:** {law}\n"
    else:
        report += "_No new laws took effect this month._\n"

    report += "\n---\n\n## 5. Enforcement Actions\n\n"
    new_enf = changes.get("new_enforcement", {})
    if new_enf:
        for state_code, info in new_enf.items():
            for action in info["actions"]:
                report += f"- **{info['state']}:** {action}\n"
    else:
        report += "_No new enforcement actions detected this month._\n"

    report += "\n---\n\n## 6. Zone Changes\n\n"
    if zone_changes:
        report += "| State | Previous Zone | New Zone | Reason | Effective Date |\n"
        report += "|-------|--------------|---------|--------|----------------|\n"
        for z in zone_changes:
            report += f"| {z['state']} | {z['previous_zone'].upper()} | {z['new_zone'].upper()} | {z['reason'][:60]} | {z['effective_date']} |\n"
    else:
        report += "_No zone changes this month._\n"

    report += "\n---\n\n## 7. States to Watch\n\n"
    states_watch = [
        s for s in changes["summary"]["states_with_changes"]
        if curr_snapshot["states"].get(s, {}).get("zone") in ["yellow", "red"]
    ]
    if states_watch:
        for s in states_watch[:5]:
            state_data = curr_snapshot["states"].get(s, {})
            report += f"- **{state_data.get('name', s)}** ({s}): {state_data.get('summary', '')}\n"
    else:
        report += "_No specific states flagged for elevated monitoring this month._\n"

    # News mentions
    if news_snippets:
        report += "\n---\n\n## News Intelligence\n\n"
        for snippet in news_snippets[:5]:
            report += f"- [{snippet.get('title', 'Article')}]({snippet.get('url', '')}) — {snippet.get('snippet', '')[:150]}\n"

    report += "\n---\n\n## 8. 50-State Status Table\n\n"
    report += "| State | Zone | Key Law/Status | Last Updated |\n"
    report += "|-------|------|---------------|---------------|\n"

    states = curr_snapshot.get("states", {})
    for code in sorted(states.keys()):
        s = states[code]
        zone = s.get("zone", "unknown")
        emoji = ZONE_EMOJI.get(zone, "⚪")
        name = s.get("name", code)
        summary = s.get("summary", "")[:60]
        last_updated = s.get("last_updated", "")
        report += f"| {name} ({code}) | {emoji} {zone.upper()} | {summary} | {last_updated} |\n"

    report += "\n---\n\n## 9. Recommendations\n\n"

    red_states = [s["name"] for s in states.values() if s.get("zone") == "red"]
    yellow_states = [s["name"] for s in states.values() if s.get("zone") == "yellow"]

    report += "**AVOID (Red Zone):** " + ", ".join(red_states) + "\n\n"
    report += "**PROCEED WITH CAUTION (Yellow Zone):** " + ", ".join(yellow_states) + "\n\n"
    report += "**All other states:** Green — standard wholesaling practices apply.\n\n"
    report += "Monitor Connecticut closely (registration requirement effective July 2026).\n"

    report += f"\n---\n\n*Report generated by Marcus (RE Reset AI Ops) | {run_date}*\n"
    report += "*Sources: LegiScan API, web scraping, Brave Search News, Reddit*\n"

    return report


def save_report_locally(report: str, year: int, month: int) -> str:
    """Save report to local file. Returns file path."""
    reports_dir = os.path.join(os.path.dirname(__file__), "..", "data", "reports")
    os.makedirs(reports_dir, exist_ok=True)
    filename = f"Regulatory-Change-Report-{year:04d}-{month:02d}.md"
    path = os.path.join(reports_dir, filename)
    with open(path, "w") as f:
        f.write(report)
    return path


def push_to_notion(report: str, title: str) -> bool:
    """
    Push report as a new Notion page in the SOPs database.
    Returns True on success.
    """
    if not NOTION_SOPS_DB:
        print("  ⚠️  NOTION_SOPS_DB_ID not set — skipping Notion push")
        return False

    import requests
    headers = {
        "Authorization": f"Bearer {NOTION_TOKEN}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json",
    }

    # Split report into chunks (Notion has 2000 char limit per block)
    chunks = [report[i:i+1900] for i in range(0, len(report), 1900)]
    children = []
    for chunk in chunks[:100]:  # Max 100 blocks
        children.append({
            "object": "block",
            "type": "paragraph",
            "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": chunk}}]
            }
        })

    payload = {
        "parent": {"database_id": NOTION_SOPS_DB},
        "properties": {
            "title": {
                "title": [{"type": "text", "text": {"content": title}}]
            }
        },
        "children": children
    }

    try:
        response = requests.post(
            "https://api.notion.com/v1/pages",
            headers=headers,
            json=payload,
            timeout=30
        )
        if response.status_code == 200:
            page = response.json()
            print(f"  ✅ Notion: {page.get('url', 'created')}")
            return True
        else:
            print(f"  ⚠️  Notion error {response.status_code}: {response.text[:200]}")
    except Exception as e:
        print(f"  ⚠️  Notion exception: {e}")
    return False


def push_to_drive(file_path: str) -> bool:
    """Upload report to Google Drive Clawd Output folder."""
    try:
        result = subprocess.run(
            [
                "bash", "-c",
                f'GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com '
                f'gog drive upload "{file_path}" '
                f'--parent {DRIVE_FOLDER} --no-input'
            ],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode == 0:
            print(f"  ✅ Drive: uploaded {os.path.basename(file_path)}")
            return True
        else:
            print(f"  ⚠️  Drive error: {result.stderr[:200]}")
    except Exception as e:
        print(f"  ⚠️  Drive exception: {e}")
    return False


def send_telegram_summary(changes: dict, curr_month_label: str) -> bool:
    """Send 5-bullet Telegram summary to Jake."""
    total = changes["summary"]["total_changes"]
    zone_changes = changes.get("zone_changes", [])
    new_bills = changes.get("new_bills", {})
    new_laws = changes.get("new_laws", {})
    states_changed = changes["summary"]["states_with_changes"]

    lines = [f"📋 **Wholesaling Regulatory Report — {curr_month_label}**\n"]

    if total == 0:
        lines.append("✅ No changes detected. Regulatory landscape stable.")
    else:
        lines.append(f"⚠️ **{total} changes detected** across {len(states_changed)} states\n")

        if zone_changes:
            for z in zone_changes[:2]:
                prev = z['previous_zone'].upper()
                curr = z['new_zone'].upper()
                lines.append(f"🔄 {z['state']}: {prev} → {curr} ({z['reason'][:60]})")

        if new_bills:
            state_list = ", ".join(list(new_bills.keys())[:4])
            lines.append(f"📜 New bills in: {state_list}")

        if new_laws:
            state_list = ", ".join(list(new_laws.keys())[:4])
            lines.append(f"⚖️ New laws in effect: {state_list}")

    lines.append(f"\n🔴 Red (avoid): IL, KY, SC, OK, AZ, NY")
    lines.append(f"🟡 Yellow (caution): MD, OH, CT, ND, TN")
    lines.append(f"\n📁 Full report in Google Drive → Clawd Output")

    message = "\n".join(lines)

    # Use OpenClaw message tool (via subprocess calling the API)
    # This will be handled by the run_scan.py entrypoint using the message tool
    print(f"  📱 Telegram summary ready ({len(message)} chars)")
    return message  # Return message text for run_scan.py to send
