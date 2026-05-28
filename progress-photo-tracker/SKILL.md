# Progress Photo Tracker

Track rehab progress with timestamped photos organized by room/task. Visual documentation system for construction progress, contractor accountability, and final walkthrough verification.

## When to Use

- Document daily/weekly rehab progress
- Create visual records for investor updates
- Verify contractor work completion
- Support draw request documentation
- Final walkthrough and punch list verification
- Insurance claim documentation

## Inputs

| Input | Type | Required | Description |
|-------|------|----------|-------------|
| property_address | string | Yes | Property address for organization |
| project_id | string | Yes | Unique project identifier |
| room_area | string | Yes | Room or area name (e.g., "Kitchen", "Master Bath") |
| task_category | string | Yes | Type of work (e.g., "Demo", "Electrical", "Paint") |
| photo_files | array | Yes | Image file paths or URLs |
| notes | string | No | Additional context or observations |
| contractor_name | string | No | Who performed the work |
| completion_percentage | number | No | Estimated % complete for this area |

## Outputs

- Organized photo library by property/room/task
- Timeline view of progress
- Comparison before/after galleries
- Exportable reports for lenders/investors

## Workflow

### 1. Photo Capture

```
Instructions for taking progress photos:
1. Take wide shots showing entire room/area
2. Capture detail shots of specific work completed
3. Include a photo of the date/property identifier
4. Photograph any issues or concerns discovered
5. Use consistent angles for before/after comparison
```

### 2. Photo Organization

```
Directory structure:
/progress-photos/
  └── {property_address}_{project_id}/
      ├── 01-demo/
      │   ├── 2026-04-08_kitchen_before.jpg
      │   ├── 2026-04-08_kitchen_during.jpg
      │   └── metadata.json
      ├── 02-framing/
      ├── 03-electrical/
      ├── 04-plumbing/
      ├── 05-drywall/
      ├── 06-flooring/
      ├── 07-paint/
      ├── 08-fixtures/
      └── 09-final/
```

### 3. Metadata Tracking

```json
{
  "property": "123 Main St, Austin, TX 78701",
  "project_id": "PROJ-2026-0042",
  "photos": [
    {
      "filename": "2026-04-08_kitchen_demo_001.jpg",
      "date_captured": "2026-04-08",
      "room_area": "Kitchen",
      "task_category": "Demo",
      "contractor": "ABC Demo LLC",
      "notes": "Cabinets removed, appliances disconnected",
      "completion_percentage": 75,
      "tags": ["demo", "kitchen", "day-1"]
    }
  ]
}
```

### 4. Progress Report Generation

```
Progress Report: 123 Main St
Project ID: PROJ-2026-0042
Report Date: 2026-04-08

DEMO PHASE (100% Complete)
- Kitchen: 100% (see photos 04-08 through 04-09)
- Master Bath: 100%
- Living Room: 100%
- Bedrooms 1-3: 100%

Photos by Date:
- 2026-04-08: 24 photos (demo start)
- 2026-04-09: 18 photos (demo complete)

Issues Identified:
- None

Next Phase: Framing (scheduled 04-10)
```

## Prompts

### Log Progress Photos

```
I need to log progress photos for my rehab project.

Property: {property_address}
Project ID: {project_id}
Date: {date}

Photos to log:
{photo_list}

For each photo, extract:
1. Room/area shown
2. Type of work visible
3. Approximate completion percentage
4. Any issues or concerns

Organize these into the progress tracking system and generate a summary report.
```

### Generate Progress Report

```
Generate a progress report for project {project_id} covering {date_range}.

Include:
1. Overall project completion percentage
2. Completion by room/area
3. Completion by task category
4. Photo count and timeline
5. Issues flagged
6. Comparison to projected timeline
7. Recommended next actions
```

### Compare Before/After

```
Create a before/after comparison for {room_area} at {property_address}.

Show:
1. Earliest photo of this area
2. Most recent photo of same area
3. Side-by-side comparison if angles match
4. List of all work completed between photos
5. Visual progress indicators
```

## Tools Integration

### Google Drive Upload
```bash
# Upload photos to organized folder
gog drive upload "progress-photos/{project_id}/{category}/" \
  --parent {drive_folder_id} \
  --convert
```

### GHL Integration
```
When project photos are logged, update the GHL opportunity:
- Add note with photo summary
- Update custom field "Photo Count"
- Move to appropriate pipeline stage if milestone reached
```

## Example Usage

**Scenario**: Weekly investor update for a flip project

```
Marcus, generate the weekly progress report for 123 Main St (PROJ-2026-0042).

The report should include:
- All photos from this week (April 1-7)
- Completion status by room
- Any issues flagged in photos
- Before/after for rooms with significant progress
- Photo gallery link for investor review
```

**Output**:
- Formatted progress report
- Curated photo gallery
- Timeline comparison
- Recommended next actions

## Best Practices

1. **Consistent naming**: Use `YYYY-MM-DD_room_task_sequence.jpg` format
2. **Daily uploads**: Log photos same day they're taken
3. **Wide + detail**: Always capture room context AND specific work
4. **Flag issues immediately**: Photo documentation of problems
5. **Backup everything**: Cloud sync all photos automatically
6. **Include people**: Photos with contractors present for accountability

## Related Skills

- rehab-timeline-optimizer: For scheduling work sequences
- contractor-scorecard: For tracking contractor performance
- quality-inspection-checklist: For final walkthrough verification
