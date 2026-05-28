# Hiring Skill - Quick Start

Automated hiring workflow for OpenClaw.

## Setup (One-Time)

### 1. Install Python Dependencies

```bash
pip3 install pdfplumber python-docx
```

### 2. Create Google Drive Folder

```bash
# Using gog (already configured)
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog drive mkdir "Hiring" --parent <Rspur_Team_ID>
GOG_KEYRING_PASSWORD=openclaw GOG_ACCOUNT=jake@rspur.com gog drive mkdir "Applicants" --parent <Hiring_folder_ID>
```

Save the folder ID and add to environment:

```bash
export HIRING_DRIVE_FOLDER_ID="<folder_id>"
```

### 3. Create ClickUp List

Via ClickUp web UI or API:
- Go to RSPUR workspace
- Create list: "Hiring Funnel"
- Add statuses: Applied → Screening → Interview → Offer → Hired / Rejected
- Note the list ID (from URL or API)

```bash
export CLICKUP_HIRING_LIST_ID="<list_id>"
```

### 4. Set Calendar Link

```bash
export CALENDAR_LINK="https://calendly.com/jake-rspur/interview"
```

### 5. Optional: Enable Auto-Send

```bash
export HIRING_AUTO_SEND_EMAIL="true"  # Sends emails automatically
```

## Usage

### Process a Resume File

```bash
cd /root/.openclaw/workspace

# Process single resume
python3 skills/hiring/scripts/process_application.py \
  --resume path/to/resume.pdf \
  --role backend_dev \
  --name "John Doe"
```

This will:
1. Extract resume text
2. Extract contact info
3. Screen against criteria
4. Save to Google Drive
5. Create ClickUp task
6. Generate auto-response email (review before sending)

### Screen Resume Only (No Actions)

```bash
python3 skills/hiring/scripts/screen_resume.py \
  --resume path/to/resume.pdf \
  --criteria skills/hiring/criteria/backend_dev.json
```

### Extract Resume Text Only

```bash
python3 skills/hiring/scripts/extract_resume.py resume.pdf --contact
```

## Customizing for New Roles

1. Copy template:
   ```bash
   cp skills/hiring/criteria/template.json skills/hiring/criteria/my_role.json
   ```

2. Edit criteria (required/preferred/nice-to-have skills and thresholds)

3. Optionally customize email templates in `skills/hiring/templates/`

4. Process applications:
   ```bash
   python3 skills/hiring/scripts/process_application.py \
     --resume resume.pdf \
     --role my_role
   ```

## Email Integration (TODO)

To auto-detect applications from email:

```bash
# Scan inbox for applications
python3 skills/hiring/scripts/process_application.py --auto-scan

# Process specific email
python3 skills/hiring/scripts/process_application.py --email-id "abc123"
```

This requires email integration (Gmail API or IMAP) - to be implemented.

## Automation

Add to `HEARTBEAT.md`:

```markdown
## Check for Job Applications
Every 6 hours, check for hiring applications:
- Last check: [track in heartbeat-state.json]
- Run: cd /root/.openclaw/workspace && python3 skills/hiring/scripts/process_application.py --auto-scan
```

Or via cron:

```bash
0 */6 * * * cd /root/.openclaw/workspace && python3 skills/hiring/scripts/process_application.py --auto-scan
```

## Files Generated

- **Google Drive**: `Hiring/Applicants/YYYY-MM-DD_Role/Candidate_Resume.pdf`
- **ClickUp**: Task in "Hiring Funnel" list with candidate details
- **Email**: Auto-response based on screening status (review before sending)

## Current Roles

- **backend_dev** - Backend Developer (CSU student preferred)
  - Thresholds: Auto-Yes ≥28, Review ≥18, Auto-No <18
  - Required: backend, full-stack, programming
  - Preferred: Python, Node.js, API, CSU, database
  - Nice: AI/ML, cloud, Git, Docker

## Troubleshooting

**"pdfplumber not installed"**
```bash
pip3 install pdfplumber
```

**"python-docx not installed"**
```bash
pip3 install python-docx
```

**"HIRING_DRIVE_FOLDER_ID not set"**
- Create folder in Google Drive and export the ID

**"CLICKUP_HIRING_LIST_ID not set"**
- Create list in ClickUp and export the ID

## Testing

Test with a sample resume:

```bash
# Create test resume
echo "John Doe
Software Engineer
john@example.com
(555) 123-4567

I am a full-stack developer with 3 years of backend experience.
Proficient in Python, Node.js, and API development.
Currently studying Computer Science at Cleveland State University.
Interested in AI/ML and cloud technologies.
" > test_resume.txt

# Process it
python3 skills/hiring/scripts/process_application.py \
  --resume test_resume.txt \
  --role backend_dev \
  --name "John Doe"
```

Expected: Auto-Yes status (score ~32)

---

**Ready to deploy!** Start with manual processing, then enable automation.
