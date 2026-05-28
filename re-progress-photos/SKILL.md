---
name: progress-photo-tracker
description: Track rehab progress with timestamped photos organized by room and task. Use when managing a property renovation and need to document work-in-progress, compare before/after, or share updates with contractors and investors.
---

# Progress Photo Tracker — Skill #60

Track rehab progress with timestamped photos organized by room and task. Keeps contractors accountable, documents quality, and creates a record for investors and lenders.

## What This Skill Does

- Organizes photos by property, room, and task stage (Before / During / After)
- Creates timestamped entries for each photo submission
- Generates progress update summaries for investors or JV partners
- Tracks which rooms/tasks still need documentation
- Supports photo links (Google Drive, Dropbox) or direct uploads

---

## Setup

**Required info to start:**
- Property address
- Rehab phase (Demo / Rough-In / Drywall / Finish / Final)
- List of rooms being rehabbed (e.g., Kitchen, Master Bath, Living Room, Bedrooms, Basement)
- Photo storage location (Google Drive folder link, Dropbox, etc.)

---

## Usage

### Log a Photo Entry

Tell Marcus:
> "Log a progress photo for 123 Main St — Kitchen, During, demo complete, photo: [link]"

Marcus will record:
- Property
- Room
- Stage (Before / During / After)
- Date/time (auto-stamped)
- Photo link or description
- Notes

### Get a Progress Report

> "Give me a progress summary for 123 Main St"

Output includes:
- Rooms completed (all 3 stages documented)
- Rooms in progress (partial documentation)
- Rooms not started (no photos yet)
- Estimated completion % by photo coverage

### Before/After Comparison

> "Show me before and after for the Kitchen at 123 Main St"

Pulls Before and After entries side-by-side for review.

---

## Photo Organization Schema

```
Property: 123 Main St, Lubbock TX
  └── Kitchen
      ├── Before: [link] — 2025-03-01 | Demo needed, old tile, broken cabinets
      ├── During: [link] — 2025-03-15 | Demo complete, new framing in
      └── After:  [link] — 2025-04-01 | Full renovation complete
  └── Master Bath
      ├── Before: [link] — 2025-03-01 | Original fixtures, mold issue
      └── During: [link] — 2025-03-20 | Plumbing rough-in done
          ⚠️ After: MISSING
```

---

## Investor Update Generator

When a property hits 50% or 100% documentation:

> "Generate an investor update for 123 Main St"

Produces a short narrative:
- What's been completed
- What's in progress
- Current photo count
- Link to photo folder

---

## Storage Options

| Option | How to Use |
|--------|-----------|
| Google Drive | Share folder link; Marcus logs file names + links |
| Dropbox | Share folder link; same approach |
| Direct text | Describe the photo; Marcus logs description |
| Notion | Marcus can create a Notion page with embedded links |

---

## Tracking Sheet Format

Marcus maintains a running log per property:

| Date | Property | Room | Stage | Photo Link | Notes |
|------|----------|------|-------|-----------|-------|
| 2025-03-01 | 123 Main | Kitchen | Before | drive.google.com/... | Demo needed |
| 2025-03-15 | 123 Main | Kitchen | During | drive.google.com/... | Framing in |

---

## Tips

- **Shoot before demo starts** — Before photos are the most often forgotten and most important
- **Document problems immediately** — Hidden damage, mold, structural issues need timestamped evidence
- **One folder per property** — Makes sharing with lenders and buyers easy
- **Label files clearly** — `123-main-kitchen-before.jpg` beats `IMG_4823.jpg`
