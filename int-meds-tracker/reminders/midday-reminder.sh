#!/bin/bash
# Midday Meds Reminder — runs at 12:00 PM daily

MSG="☀️ *Midday Meds!*

With lunch:
• Metformin 500mg
• Omega-3 (if not taken at breakfast)

Midday stack:
💊 *MetaShred* — 1 cap
💊 *NAC* — 600mg (second dose)

Don't forget daily: Tadalafil 5mg + Creatine 5g (if not done) ✅"

openclaw message send --channel telegram --target 7410871077 --model claude-haiku-4-5 "$MSG"
