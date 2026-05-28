# Hiring Skill Deployment Checklist

Complete deployment guide for the hiring automation system.

## Pre-Deployment Setup

### 1. Install Python Dependencies

```bash
pip3 install pdfplumber python-docx
```

**Why:** Resume extraction from PDF/DOCX files

### 2. Create Google Drive Folder Structure

```bash
# Set up gog credentials (already configured for jake@rspur.com)
export GOG_KEYRING_PASSWORD=openclaw
export GOG_ACCOUNT=jake@rspur.com

# Find Rspur Team shared drive ID
gog drive list --shared-drives --no-input

# Create Hiring folder
gog drive mkdir "Hiring" --parent <Rspur_Team_Drive_ID> --no-input

# Create Applicants subfolder
gog drive mkdir "Applicants" --parent <Hiring_folder_ID> --no-input

# Note the Applicants folder ID
```

Add to environment (`.bashrc` or `.env`):
```bash
export HIRING_DRIVE_FOLDER_ID="<Applicants_folder_ID>"
```

### 3. Create ClickUp Hiring Funnel

**Option A: Via Web UI**
1. Go to https://app.clickup.com/
2. Navigate to RSPUR workspace (team_id: 8461113)
3. Create new List: "Hiring Funnel"
4. Add custom statuses:
   - Applied (gray)
   - Screening (blue)
   - Interview (yellow)
   - Offer (orange)
   - Hired (green)
   - Rejected (red)
5. Copy List ID from URL: `https://app.clickup.com/.../<list_id>/...`

**Option B: Via API**
```bash
curl -X POST 'https://api.clickup.com/api/v2/space/<space_id>/list' \
  -H 'Authorization: [YOUR_CLICKUP_API_TOKEN]' \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "Hiring Funnel",
    "content": "Automated hiring workflow",
    "status": "active"
  }'
```

Add to environment:
```bash
export CLICKUP_HIRING_LIST_ID="<list_id>"
```

### 4. Set Calendar Link

```bash
export CALENDAR_LINK="https://calendly.com/jake-rspur/interview"
```

### 5. Configure Auto-Send (Optional)

**Test mode (default):** Shows email preview, doesn't send
```bash
# No env var needed - default behavior
```

**Production mode:** Automatically sends emails
```bash
export HIRING_AUTO_SEND_EMAIL="true"
```

⚠️ **Recommendation:** Start with test mode, manually review first 3-5 applications, then enable auto-send.

## Testing with Sample Resume

```bash
cd /root/.openclaw/workspace

# Test screening only
python3 skills/hiring/scripts/screen_resume.py \
  --resume skills/hiring/test_sample_resume.txt \
  --criteria skills/hiring/criteria/backend_dev.json

# Expected: Score 53, AUTO_YES status

# Test full processing (without sending)
python3 skills/hiring/scripts/process_application.py \
  --resume skills/hiring/test_sample_resume.txt \
  --role backend_dev

# Review output - should show:
# ✓ Resume extracted
# ✓ Contact info found
# ✓ Screening complete (AUTO_YES)
# ✓ Email preview shown
```

## Email Integration Setup (TODO - Future)

To auto-detect applications from `jake@rspur.com`:

### Option 1: Gmail API (Recommended)
- Enable Gmail API in Google Cloud Console
- Download credentials JSON
- Implement email scanning in `process_application.py --auto-scan`

### Option 2: Email Forwarding Rule
- Set up Gmail filter: "subject:(application OR applying) has:attachment"
- Forward to dedicated address that triggers processing
- Implement IMAP/webhook listener

**For now:** Manual processing - when you receive an application email, download resume and run:
```bash
python3 skills/hiring/scripts/process_application.py --resume resume.pdf --role backend_dev
```

## Automation Options

### Option A: Heartbeat (Recommended for Start)

Add to `/root/.openclaw/workspace/HEARTBEAT.md`:

```markdown
## Job Application Monitoring
Check for hiring applications every 6 hours:
- Check jake@rspur.com inbox for job applications
- Look for: subject contains "application" OR attachments with "resume"/"CV"
- When found, download resume and run:
  `python3 skills/hiring/scripts/process_application.py --resume <file> --role backend_dev`
```

### Option B: Cron (Fully Automated)

```bash
# Add to crontab
crontab -e

# Check every 4 hours
0 */4 * * * cd /root/.openclaw/workspace && python3 skills/hiring/scripts/process_application.py --auto-scan >> /tmp/hiring_scan.log 2>&1
```

**Note:** Requires email integration (--auto-scan) to be implemented first.

## Production Workflow

### Manual Processing (Current)

1. **Receive application email** at jake@rspur.com
2. **Download resume** attachment
3. **Run processing:**
   ```bash
   python3 skills/hiring/scripts/process_application.py \
     --resume path/to/resume.pdf \
     --role backend_dev
   ```
4. **Review output:**
   - Score and status
   - ClickUp task created (if env var set)
   - Email preview
5. **Send email** (if not auto-send):
   - Copy email body from preview
   - Send via Gmail or run:
     ```bash
     python3 send_email.py \
       --to candidate@email.com \
       --subject "Next Steps - Backend Developer at RE Reset" \
       --body "$(cat email_body.txt)"
     ```

### Semi-Automated (After Testing)

1. Enable auto-send: `export HIRING_AUTO_SEND_EMAIL="true"`
2. Run processing command
3. System automatically:
   - Screens resume
   - Saves to Drive
   - Creates ClickUp task
   - Sends appropriate email
4. Review ClickUp task and Drive folder

### Fully Automated (Future)

1. Implement `--auto-scan` email integration
2. Set up cron job every 4-6 hours
3. System runs end-to-end without intervention
4. Monitor ClickUp for new candidates

## Monitoring & Maintenance

### Daily Checks (First Week)
- Review ClickUp "Hiring Funnel" for new applicants
- Verify Drive folder organization
- Check email delivery (spam folder, bounces)
- Validate scoring accuracy

### Weekly Review
- Review Auto-Yes candidates - any false positives?
- Review Auto-No candidates - any missed opportunities?
- Adjust thresholds if needed in `criteria/backend_dev.json`
- Update email templates based on candidate feedback

### Threshold Tuning

If you're getting too many Auto-Yes:
```json
"thresholds": {
  "auto_yes": 35,  // Raise from 28
  "review": 20,
  "auto_no": 12
}
```

If you're missing good candidates:
```json
"thresholds": {
  "auto_yes": 25,  // Lower from 28
  "review": 15,
  "auto_no": 8
}
```

## Extending to New Roles

When hiring for a different position:

1. **Create criteria file:**
   ```bash
   cp skills/hiring/criteria/template.json skills/hiring/criteria/frontend_dev.json
   ```

2. **Edit criteria:**
   - Define required skills (8-10 points each)
   - Define preferred skills (3-5 points each)
   - Define nice-to-have (1-2 points each)
   - Set thresholds based on role competitiveness

3. **Optionally customize templates:**
   - Copy `templates/auto_yes.txt` to `templates/auto_yes_frontend.txt`
   - Modify to reference frontend role specifics
   - Update script to use role-specific templates

4. **Process applications:**
   ```bash
   python3 skills/hiring/scripts/process_application.py \
     --resume resume.pdf \
     --role frontend_dev
   ```

## Troubleshooting

### Resume extraction fails
- **PDF issue:** `pip3 install --upgrade pdfplumber`
- **DOCX issue:** `pip3 install --upgrade python-docx`
- **Corrupted file:** Try converting to TXT first

### Low scores for qualified candidates
- Check `--criteria` file keyword aliases
- Add industry-specific synonyms
- Lower thresholds temporarily

### ClickUp task creation fails
- Verify `CLICKUP_HIRING_LIST_ID` is set
- Test API token: `curl -H "Authorization: $CLICKUP_API_TOKEN" https://api.clickup.com/api/v2/team`
- Check list exists and is accessible

### Drive upload fails
- Verify `HIRING_DRIVE_FOLDER_ID` is set
- Check gog credentials: `gog whoami`
- Test upload manually: `gog drive upload test.txt --parent $HIRING_DRIVE_FOLDER_ID`

## Security Notes

- **Email auto-send:** Start disabled, enable after validation
- **Resume privacy:** Drive folder should be restricted access
- **ClickUp visibility:** Ensure hiring list is private/team-only
- **Candidate data:** Review data retention policy (delete after X months)

## Success Metrics

After 2 weeks, evaluate:
- **Processing time:** Manual processing should take <5 min per application
- **Accuracy:** Auto-Yes candidates should have 90%+ interview rate
- **False negatives:** Review candidates should include qualified candidates (not all auto-no)
- **Email delivery:** 100% delivery rate, no spam folder issues

---

**Ready for production!** Start with manual processing, iterate to full automation.
