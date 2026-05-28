#!/bin/bash
# AM Meds Reminder — runs at 6:30 AM daily
# Sends to Jake via Telegram

MSG="🌅 *AM Meds Time!*

Here's what to take now:

💊 *LDN* — 4.5mg
💊 *MetaShred* — 2 caps
💊 *Urolithin A* — 500-1000mg
💊 *NAC* — 600mg (first dose)
💊 *BioActive B-Complex* — 1 cap
💊 *DHEA* — 25-50mg

Also grab with breakfast:
• Metformin 500mg
• Berberine 500mg
• Multi 1 cap
• CoQ10, Astaxanthin, Omega-3, D3+K2, Zinc

Reply 'Log AM meds' to mark done ✅"

openclaw message send --channel telegram --target 7410871077 --model claude-haiku-4-5 "$MSG"
