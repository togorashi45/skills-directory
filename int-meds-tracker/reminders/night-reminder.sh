#!/bin/bash
# Night Meds Reminder — runs at 9:00 PM daily

MSG="🌙 *Night Stack Time!*

Before bed:
💉 *HGH (Somatropin)* — 2 IU injection
💊 *Magnesium Glycinate* — 200-400mg
💊 *Magnesium L-Threonate* — 144-200mg
💊 *Apigenin* — 50mg
🧴 *GHK-Cu* — apply topically

Also with dinner (if not yet):
• Metformin 500mg
• Berberine 500mg
• Multi 1 cap
• D3+K2, CoQ10, Astaxanthin, Omega-3, Zinc

Sleep well 💤"

openclaw message send --channel telegram --target 7410871077 --model claude-haiku-4-5 "$MSG"
