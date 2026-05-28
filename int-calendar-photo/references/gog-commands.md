# gog Calendar Commands Reference

## Auth Prefix
All commands require:
```bash
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com
```

## List Calendars
```bash
gog calendar calendars --no-input
```

## Create Event (timed)
```bash
gog calendar create <calendarId> \
  --summary "Event Title" \
  --from "2026-01-05T17:00:00-07:00" \
  --to "2026-01-05T18:00:00-07:00" \
  --no-input --force
```

## Create Event (all-day)
```bash
gog calendar create <calendarId> \
  --summary "Trash Day" \
  --all-day \
  --from "2026-01-02" \
  --to "2026-01-02" \
  --no-input --force
```

## Create Event (multi-day)
```bash
gog calendar create <calendarId> \
  --summary "Steamboat Trip" \
  --all-day \
  --from "2026-01-24" \
  --to "2026-01-30" \
  --no-input --force
```

## Create Recurring Event
```bash
gog calendar create <calendarId> \
  --summary "Trash" \
  --all-day \
  --from "2026-01-02" \
  --to "2026-01-02" \
  --rrule "RRULE:FREQ=WEEKLY;BYDAY=FR" \
  --no-input --force
```

## List Events (for verification)
```bash
gog calendar events <calendarId> \
  --from "2026-01-01T00:00:00-07:00" \
  --to "2026-01-31T23:59:59-07:00" \
  --no-input
```

## Delete Event
```bash
gog calendar delete <calendarId> <eventId> --force --no-input
```

## Key Flags
- `--no-input` — never prompt
- `--force` — skip confirmations
- `--json` — output JSON (useful for capturing event IDs)
- `--all-day` — all-day event (use date-only format for --from/--to)
- `--description` — event description/notes
- `--location` — event location
- `--event-color` — color ID 1-11

## Timezone
Jake is MST (UTC-7). Use `-07:00` offset for all timed events.
