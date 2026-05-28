#!/bin/bash
# Test Cyp Injection Reminder — runs Mon/Wed/Fri

DAY=$(date +%A)
MSG="💉 *Test Cyp Injection Day — ${DAY}!*

Testosterone Cypionate: 50mg IM

Reminder: Rotate injection sites
• Alternate: L glute → R glute → L quad → R quad
• Log the site used for tracking

Reply 'Log Test Cyp done' when complete ✅"

openclaw message send --channel telegram --target 7410871077 --model claude-haiku-4-5 "$MSG"
