#!/bin/bash
# Retatrutide Weekly Injection Reminder — runs Sundays

MSG="💉 *Weekly Retatrutide Injection!*

Retatrutide — check your current titration dose:
• Week 1: 1mg
• Week 2: 1.5mg
• Week 3: 2mg
• Week 4: 2.5mg
• Week 5: 3mg
• Week 6: 3.5mg
• Week 7: 4mg
• Week 8+: 4mg (maintenance)

SubQ injection. Rotate sites.
Reply 'Log Retatrutide done' when complete ✅"

openclaw message send --channel telegram --target 7410871077 --model claude-haiku-4-5 "$MSG"
