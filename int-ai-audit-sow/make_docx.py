#!/usr/bin/env python3
"""Generate scope-of-work-generator-skill.docx with RE Reset branding."""

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# Brand colors
TERRACOTTA = RGBColor(0xC6, 0x5E, 0x2C)
DARK_GREEN = RGBColor(0x36, 0x54, 0x4F)
GOLD = RGBColor(0xEB, 0xA9, 0x37)
BEIGE = RGBColor(0xD6, 0xC6, 0xB9)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1.2)
    section.right_margin = Inches(1.2)

def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def add_heading(doc, text, level=1, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.bold = True
    if level == 1:
        run.font.size = Pt(22)
        run.font.color.rgb = TERRACOTTA if color is None else color
    elif level == 2:
        run.font.size = Pt(16)
        run.font.color.rgb = DARK_GREEN if color is None else color
    elif level == 3:
        run.font.size = Pt(13)
        run.font.color.rgb = GOLD if color is None else color
    return p

def add_body(doc, text, bold=False, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.bold = bold
    if color:
        run.font.color.rgb = color
    return p

def add_bullet(doc, text, color=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    run.font.size = Pt(11)
    if color:
        run.font.color.rgb = color

def add_table(doc, headers, rows, header_bg='C65E2C'):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    # Header row
    hdr = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        set_cell_bg(cell, header_bg)
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.color.rgb = WHITE
        run.font.size = Pt(10)
    # Data rows
    for ri, row in enumerate(rows):
        tr = table.rows[ri + 1]
        if ri % 2 == 1:
            bg = 'F5EDE5'
        else:
            bg = 'FFFFFF'
        for ci, cell_text in enumerate(row):
            cell = tr.cells[ci]
            set_cell_bg(cell, bg)
            p = cell.paragraphs[0]
            run = p.add_run(str(cell_text))
            run.font.size = Pt(10)
    doc.add_paragraph()
    return table

def add_divider(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run('─' * 80)
    run.font.color.rgb = BEIGE
    run.font.size = Pt(8)

# ─── TITLE PAGE ───────────────────────────────────────────────────────────────
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('RE RESET')
run.bold = True
run.font.size = Pt(28)
run.font.color.rgb = TERRACOTTA

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = p2.add_run('Scope of Work Generator')
run2.bold = True
run2.font.size = Pt(20)
run2.font.color.rgb = DARK_GREEN

p3 = doc.add_paragraph()
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
run3 = p3.add_run('AI Audit → Branded Proposal Skill')
run3.font.size = Pt(13)
run3.font.color.rgb = GOLD

doc.add_paragraph()
p4 = doc.add_paragraph()
p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
run4 = p4.add_run('Version 1.0  |  RE Reset AI Operations')
run4.font.size = Pt(10)
run4.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

doc.add_page_break()

# ─── SECTION 1: OVERVIEW ──────────────────────────────────────────────────────
add_heading(doc, '1. What This Skill Does')
add_body(doc, 'After Jake completes an AI Audit call with a prospect (via Zoom), this skill turns the call transcript into a professional, branded Scope of Work — ready for review and delivery within minutes.')
doc.add_paragraph()
add_heading(doc, 'The Five Steps', level=2)
steps = [
    '1.  Receive Transcript — via Zoom webhook or manual paste',
    '2.  Analyze — extract business profile, tech stack, bottlenecks, goals',
    '3.  Scope — map bottlenecks to solutions, calculate build hours, select core deliverables',
    '4.  Generate — produce a single-page, branded HTML Scope of Work',
    '5.  Deliver — save to Google Drive, log in Notion, send Jake a Telegram summary',
]
for s in steps:
    add_bullet(doc, s)

add_divider(doc)

# ─── SECTION 2: COMMANDS ──────────────────────────────────────────────────────
add_heading(doc, '2. Commands')
add_table(doc,
    ['Command', 'Description'],
    [
        ['Generate SOW from this transcript: [paste]', 'Primary trigger — paste full Zoom transcript'],
        ['Generate SOW for [Company Name]', 'Use if transcript already saved in system'],
        ['Update SOW for [Company Name] — change [X]', 'Edit existing SOW and re-save'],
        ['Show me the SOW for [Company Name]', 'Retrieve and display existing SOW link'],
    ]
)

add_divider(doc)

# ─── SECTION 3: CRITICAL BUSINESS RULES ──────────────────────────────────────
add_heading(doc, '3. Critical Business Rules')

add_heading(doc, 'Scoping Math', level=2)
add_table(doc,
    ['Item', 'Estimated Build Time'],
    [
        ['OpenClaw deployment + customization', '4–8 hours'],
        ['Server (VPS) setup + framework', '4–6 hours'],
        ['Average skill / automation (per skill)', '2–4 hours'],
        ['Server module (scraper, bot, dashboard)', '3–6 hours'],
        ['Custom web app or portal', '8–20 hours'],
        ['Training session', '2–4 hours'],
        ['Buffer — ALWAYS reserve', '4–8 hours'],
    ]
)

add_heading(doc, 'Underpromise / Overdeliver Rules', level=2)
rules = [
    'Only commit to 60% of total estimated capacity. If 40 hours could hold 10 items, scope 6. Deliver 10.',
    'Present "Core Deliverables" (promised) and "Stretch Goals" (bonus if time allows).',
    'NEVER guarantee specific ROI numbers.',
    'Use language like "designed to", "built to support", "enables" — not "will increase revenue by X%".',
    'Always include the disclaimer: "Scope may be adjusted based on technical feasibility discovered during implementation."',
]
for r in rules:
    add_bullet(doc, r)

add_heading(doc, 'Pricing (Fixed)', level=2)
add_table(doc,
    ['Line Item', 'Amount', 'Timing'],
    [
        ['Total Engagement', '$10,000', 'Full engagement'],
        ['Deposit', '$4,997', 'Due before work begins'],
        ['Month 2 Balance', '$5,003', 'Due at start of Month 2'],
        ['Payment method', 'Stripe', '{{STRIPE_LINK}} placeholder'],
        ['Contract', 'DocuSign', '{{DOCUSIGN_LINK}} placeholder'],
    ]
)

add_divider(doc)

# ─── SECTION 4: FOUR PILLARS ──────────────────────────────────────────────────
add_heading(doc, '4. The Four Pillars')

pillars = [
    ('Pillar 1 — AI Executive Assistant (OpenClaw)', [
        'OpenClaw deployment on client device or VPS',
        'Custom skills configured for their business',
        'Multi-channel setup: WhatsApp, Telegram, Slack, SMS',
        'Training: 2–4 hours on how to use it',
    ]),
    ('Pillar 2 — Custom Server & Modules', [
        'VPS deployment with RE Reset framework',
        'Modules from 30+ PRDs: bots, scrapers, dashboards, trackers',
        'Custom dashboards for their specific market and needs',
    ]),
    ('Pillar 3 — Custom Skills & Automations', [
        'Selected from 215+ skill menu based on audit findings',
        'Workflow automations connecting existing tools',
        'CRM integrations (GHL, Podio, REI BlackBook, etc.)',
    ]),
    ('Pillar 4 — Custom Solutions', [
        'Custom web apps, portals, or tools',
        'Data pipeline integrations',
        'Multi-agent workflows',
        'Anything that links different parts of their business',
    ]),
]
for title, items in pillars:
    add_heading(doc, title, level=2)
    for item in items:
        add_bullet(doc, item)

add_divider(doc)

# ─── SECTION 5: TRANSCRIPT ANALYSIS FRAMEWORK ────────────────────────────────
add_heading(doc, '5. Transcript Analysis Framework')

add_heading(doc, 'What to Extract', level=2)

sections_extract = [
    ('Business Profile', [
        'Business type (wholesale, flip, buy-hold, PM, creative finance, land, notes, etc.)',
        'Estimated revenue range',
        'Team size and key roles',
        'Markets / geographic focus',
        'Years in business',
    ]),
    ('Current Tech Stack', [
        'CRM (GHL, Podio, REI BlackBook, Salesforce, etc.)',
        'Communication tools (email, SMS, Slack, etc.)',
        'Data sources (PropStream, BatchLeads, MLS, etc.)',
        'Existing automations',
        'Pain points with current tools',
    ]),
    ('Top Bottlenecks (rank by impact)', [
        'Lead generation volume / quality',
        'Speed to lead / follow-up consistency',
        'Deal analysis / underwriting speed',
        'Market research / comp pulls',
        'Team communication and coordination',
        'Data management / deduplication',
        'Marketing and content output',
        'Repetitive operational tasks',
        'Reporting / visibility into KPIs',
    ]),
]
for title, items in sections_extract:
    add_heading(doc, title, level=3)
    for item in items:
        add_bullet(doc, item)

add_heading(doc, 'Recommended Build Order', level=2)
build_order = [
    ('Week 1 — Foundation', 'OpenClaw deployment (4–8h) + VPS setup + framework (4–6h)'),
    ('Week 2 — High-Impact Quick Wins', '2–3 items delivering immediate, visible value'),
    ('Week 3 — Core Deliverables', 'Main promised items from the SOW'),
    ('Week 4 — Polish + Stretch Goals', 'Refinement, testing, bonus items if time allows'),
    ('Month 2 — Train & Support', 'Training sessions, refinements, fixes, AI tuning'),
]
add_table(doc, ['Phase', 'Focus'], build_order, header_bg='36544F')

add_divider(doc)

# ─── SECTION 6: SOLUTIONS MENU ────────────────────────────────────────────────
add_heading(doc, '6. Solutions Menu (Abbreviated)')
add_body(doc, 'Reference for mapping bottlenecks to deliverables. Full catalog: 215+ skills, 30+ server modules.')
doc.add_paragraph()

menu = [
    ('Pillar 1 — AI Executive Assistant (OpenClaw)', 'C65E2C', [
        ('Full OpenClaw deployment + customization', '4–8h'),
        ('Custom skill (per skill)', '1–2h'),
        ('Multi-channel setup (WhatsApp/Telegram/Slack/SMS)', '2–4h'),
        ('Voice assistant configuration', '2–3h'),
        ('CRM-connected assistant', '3–5h'),
        ('Deal Q&A bot (trained on their market)', '2–4h'),
    ]),
    ('Pillar 2 — Server & Modules', '36544F', [
        ('VPS setup + RE Reset framework deployment', '4–6h'),
        ('Lead scraper (per source)', '2–4h'),
        ('Market data dashboard', '4–8h'),
        ('Deal analyzer / underwriter module', '3–5h'),
        ('Comp pull bot', '2–3h'),
        ('Skip trace integration', '2–3h'),
        ('Driving for dollars logger', '2–3h'),
        ('Disposition pipeline tracker', '3–5h'),
        ('KPI reporting dashboard', '4–6h'),
        ('Buyer/seller database module', '3–5h'),
    ]),
    ('Pillar 3 — Skills & Automations', 'EBA937', [
        ('CRM integration (GHL/Podio)', '3–5h'),
        ('Email automation workflows', '2–4h'),
        ('Lead scoring system', '2–3h'),
        ('Content generation pipeline', '3–5h'),
        ('Social media posting automation', '2–4h'),
        ('Follow-up sequence builder', '2–3h'),
        ('Call summary + CRM log automation', '2–3h'),
        ('Offer generator (based on comps + criteria)', '3–5h'),
        ('Appointment booking assistant', '2–3h'),
        ('Internal team digest / daily briefing', '1–2h'),
    ]),
    ('Pillar 4 — Custom Solutions', '8B4513', [
        ('Custom web portal / client dashboard', '8–20h'),
        ('Data pipeline (multi-source aggregation)', '4–8h'),
        ('Multi-agent workflow', '4–8h'),
        ('Custom API integration', '3–6h'),
        ('Investor-facing deal presentation tool', '6–12h'),
        ('Seller lead intake + routing system', '4–8h'),
        ('Property research aggregator', '4–8h'),
    ]),
]

for pillar_name, color_hex, items in menu:
    add_heading(doc, pillar_name, level=2)
    add_table(doc, ['Solution', 'Build Time'], items, header_bg=color_hex)

add_divider(doc)

# ─── SECTION 7: WORKFLOW ──────────────────────────────────────────────────────
add_heading(doc, '7. Workflow (Step by Step)')
workflow = [
    ('1', 'Receive Transcript', 'Via Zoom webhook (recording.completed) OR manual paste in chat'),
    ('2', 'Validate', 'Check length (>5 min), identify bottlenecks, confirm RE investor ICP'),
    ('3', 'Analyze', 'Run Transcript Analysis Framework — extract all data points'),
    ('4', 'Scope Check', 'Verify total hours ≤ 24h committed (60% of 40h budget)'),
    ('5', 'Generate HTML SOW', 'Build single-page branded HTML file with all extracted data'),
    ('6', 'Save to Google Drive', 'Upload to Rspur Team → Clawd Output folder'),
    ('7', 'Create Notion Record', 'Log deal in "Proposals" database with all metadata'),
    ('8', 'Notify Jake (Telegram)', 'Send summary with bottlenecks, deliverables, Drive link, and reminder to update Stripe/DocuSign links'),
]
add_table(doc, ['Step', 'Action', 'Detail'], workflow, header_bg='36544F')

add_divider(doc)

# ─── SECTION 8: ERROR HANDLING ────────────────────────────────────────────────
add_heading(doc, '8. Error Handling')
errors = [
    ('Transcript < 5 minutes', 'Pause + flag to Jake: "Transcript too short to generate reliable SOW."'),
    ('No clear bottlenecks', 'Flag for manual review: "Could not identify clear bottlenecks. Please annotate and retry."'),
    ('Scoped hours > 40h', 'Restructure as Phase 1 + Phase 2. Present both options to Jake.'),
    ('Prospect not in RE ICP', 'Flag: "Prospect not in target ICP. Suggest forwarding to alternate offer."'),
    ('Missing company name', 'Use "Your Company" as placeholder, flag in Telegram message'),
    ('Google Drive upload fails', 'Save locally to workspace/content/, notify Jake with file path'),
]
add_table(doc, ['Situation', 'Action'], errors, header_bg='C65E2C')

add_divider(doc)

# ─── SECTION 9: HTML SOW TEMPLATE SPEC ───────────────────────────────────────
add_heading(doc, '9. HTML SOW Template Spec')

add_heading(doc, 'Technical Requirements', level=2)
tech_reqs = [
    'Pure HTML/CSS/JS — no frameworks, single standalone file',
    'Fully responsive (mobile + desktop)',
    'Print-friendly CSS: nav hidden, CTA buttons become plain text links',
    'Fade-in animations using IntersectionObserver',
    'File size under 100KB',
    'Inter font from Google Fonts',
    'Include window.print() "Download as PDF" button',
]
for req in tech_reqs:
    add_bullet(doc, req)

add_heading(doc, 'Brand Colors', level=2)
add_table(doc, ['Color', 'Hex', 'Usage'], [
    ['Terracotta', '#C65E2C', 'Primary headings, CTA buttons, accents'],
    ['Dark Green', '#36544F', 'Section backgrounds, secondary headings'],
    ['Gold', '#EBA937', 'Highlights, dividers, icons'],
    ['Beige', '#D6C6B9', 'Card backgrounds, section fills'],
    ['White', '#FFFFFF', 'Body backgrounds'],
    ['Dark', '#1A1A1A', 'Body text'],
])

add_heading(doc, 'HTML Sections (in order)', level=2)
html_sections = [
    ('1. Hero / Header', 'RE Reset logo, prospect company name, "Your Custom AI Implementation Plan", date generated, sticky nav'),
    ('2. Executive Summary', '3–4 sentences: what we heard, what we\'re building, why it matters — prospect-specific'),
    ('3. Business at a Glance', 'Clean card grid: Business Type, Market, Team Size, Years in Business, CRM, Primary Channel'),
    ('4. What We Heard', 'Top 3–5 bottlenecks as cards: icon + title + 1–2 sentence description, ordered by impact'),
    ('5. Custom Build Plan', 'Core Deliverables (promised): Pillar badge, name, description, impact phrase, build time. Total scoped hours shown.'),
    ('6. Stretch Goals', '2–4 bonus items: "If time allows" — same card format, lighter styling'),
    ('7. The Engagement', 'Two-column: Month 1 (Build) + Month 2 (Train & Support) with weekly breakdown'),
    ('8. Investment', '$10,000 total, $4,997 deposit, $5,003 balance. Prominent CTA: "Secure Your Spot — Pay Deposit →"'),
    ('9. Next Steps', 'Numbered: 1) Review SOW  2) Sign agreement (DocuSign)  3) Pay deposit (Stripe)  4) Build starts in 48h'),
    ('10. FAQ', '5 common questions answered (see SKILL.md for full Q&A list)'),
    ('11. Footer', 'RE Reset name, Jake\'s Calendly, email, legal disclaimer'),
]
add_table(doc, ['Section', 'Content'], html_sections, header_bg='36544F')

add_divider(doc)

# ─── SECTION 10: OUTPUT ARTIFACTS ────────────────────────────────────────────
add_heading(doc, '10. Output Artifacts')
add_table(doc, ['Artifact', 'Format', 'Destination'], [
    ['Scope of Work', '.html file', 'Google Drive → Rspur Team → Clawd Output'],
    ['Proposal record', 'Notion page', '"Proposals" database'],
    ['Jake notification', 'Telegram message', 'Direct to Jake (includes Drive link + reminders)'],
])

add_heading(doc, 'Telegram Notification Format', level=2)
p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.3)
run = p.add_run(
    "📋 SOW Generated: [Company Name]\n\n"
    "🏢 Business: [type] | [market] | [team size]\n\n"
    "🔥 Top Bottlenecks:\n"
    "1. [Bottleneck 1]\n"
    "2. [Bottleneck 2]\n"
    "3. [Bottleneck 3]\n\n"
    "✅ Core Deliverables ([X]h committed):\n"
    "• [Item 1] ([Xh]) — Pillar [N]\n"
    "• [Item 2] ([Xh]) — Pillar [N]\n\n"
    "🎯 Stretch Goals: [count] additional items scoped\n\n"
    "📁 SOW: [Google Drive link]\n\n"
    "⚠️ Before sending: Update {{STRIPE_LINK}} and {{DOCUSIGN_LINK}} in the HTML file."
)
run.font.size = Pt(10)
run.font.name = 'Courier New'
run.font.color.rgb = DARK_GREEN

add_divider(doc)

# ─── FOOTER NOTE ─────────────────────────────────────────────────────────────
doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('This skill turns every audit call into a professional, branded proposal that closes deals.')
run.bold = True
run.font.size = Pt(12)
run.font.color.rgb = TERRACOTTA

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = p2.add_run('RE Reset  |  jake@rspur.com  |  AI Implementation for Real Estate Investors')
run2.font.size = Pt(9)
run2.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

# Save
out_path = '/Users/marcusaureliusmolt/.openclaw/workspace/content/scope-of-work-generator-skill.docx'
doc.save(out_path)
print(f'Saved: {out_path}')
