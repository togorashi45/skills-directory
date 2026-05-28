# Hiring Skill - Usage Examples

Real-world usage scenarios for the hiring automation system.

## Scenario 1: Processing Single Application

**Situation:** You receive an application email with resume attached.

```bash
# Save attachment as resume.pdf, then:
cd /root/.openclaw/workspace

python3 skills/hiring/scripts/process_application.py \
  --resume ~/Downloads/resume.pdf \
  --role backend_dev

# Output shows:
# - Score: 42 (AUTO_YES)
# - ClickUp task created
# - Email preview for candidate
```

**Next steps:**
- Review ClickUp task
- If auto-send disabled, copy email and send via Gmail
- Schedule interview when candidate responds

---

## Scenario 2: Quick Resume Screening (No Actions)

**Situation:** You want to quickly screen a resume without creating tasks or sending emails.

```bash
python3 skills/hiring/scripts/screen_resume.py \
  --resume resume.pdf \
  --criteria skills/hiring/criteria/backend_dev.json

# Output:
# Score: 35 (AUTO_YES)
# Required: 3/3 found
# Preferred: Python, Node.js, CSU
# ...
```

**Use case:** Quick decision on whether to proceed with full processing.

---

## Scenario 3: Batch Processing Multiple Applications

**Situation:** You have 10 applications to process after posting the job.

```bash
# Process all PDFs in a folder
for resume in ~/Downloads/applications/*.pdf; do
    echo "Processing: $resume"
    python3 skills/hiring/scripts/process_application.py \
      --resume "$resume" \
      --role backend_dev
    echo "---"
done

# Review all ClickUp tasks created
# Review all email previews
# Send emails in batch or enable auto-send
```

---

## Scenario 4: Testing Criteria Changes

**Situation:** You want to test new screening thresholds before deploying.

```bash
# Edit criteria file
nano skills/hiring/criteria/backend_dev.json

# Change thresholds to:
# "auto_yes": 30 (from 28)
# "review": 20 (from 18)

# Re-screen test resume
python3 skills/hiring/scripts/screen_resume.py \
  --resume skills/hiring/test_sample_resume.txt \
  --criteria skills/hiring/criteria/backend_dev.json

# Review new score/status
# Adjust as needed
```

---

## Scenario 5: Creating Criteria for New Role (Frontend Developer)

**Situation:** You're hiring a frontend developer next month.

```bash
# Copy template
cp skills/hiring/criteria/template.json \
   skills/hiring/criteria/frontend_dev.json

# Edit criteria
nano skills/hiring/criteria/frontend_dev.json
```

**Example criteria:**
```json
{
  "role": "Frontend Developer",
  "required": [
    {"keyword": "React", "weight": 10, "aliases": ["ReactJS", "React.js"]},
    {"keyword": "JavaScript", "weight": 10, "aliases": ["JS", "ES6", "TypeScript"]},
    {"keyword": "frontend", "weight": 8, "aliases": ["front-end", "UI development"]}
  ],
  "preferred": [
    {"keyword": "TypeScript", "weight": 5, "aliases": ["TS"]},
    {"keyword": "Next.js", "weight": 4, "aliases": ["NextJS"]},
    {"keyword": "CSS", "weight": 3, "aliases": ["SCSS", "Tailwind", "styled-components"]}
  ],
  "nice_to_have": [
    {"keyword": "design", "weight": 2, "aliases": ["Figma", "UI/UX"]},
    {"keyword": "testing", "weight": 2, "aliases": ["Jest", "Cypress", "unit tests"]}
  ],
  "thresholds": {
    "auto_yes": 28,
    "review": 18,
    "auto_no": 10
  }
}
```

**Test it:**
```bash
python3 skills/hiring/scripts/process_application.py \
  --resume resume.pdf \
  --role frontend_dev
```

---

## Scenario 6: Agent-Driven Workflow (Automated)

**Situation:** Marcus monitors email and processes applications automatically.

**In agent session (you):**

```python
# Check for hiring emails every heartbeat (6h)
# When application detected:

result = exec("""
cd /root/.openclaw/workspace && \
python3 skills/hiring/scripts/process_application.py \
  --resume /tmp/candidate_resume.pdf \
  --role backend_dev \
  --name "Alex Johnson"
""")

# Parse output
# Report to Jake via Slack
message.send(
    action="send",
    target="jake",
    message=f"New application processed: Alex Johnson\nScore: 45 (AUTO_YES)\nReview in ClickUp: [link]"
)
```

---

## Scenario 7: Manual Override (Edge Case)

**Situation:** Candidate scored 17 (REVIEW status) but you know they're excellent from referral.

**Solution 1: Manually update ClickUp status**
- Go to ClickUp task
- Change status to "Interview"
- Add note: "Referred by [person], proceeding to interview"

**Solution 2: Lower threshold temporarily**
```bash
# Edit criteria to lower threshold
nano skills/hiring/criteria/backend_dev.json

# Change: "auto_yes": 15
# Re-run screening
python3 skills/hiring/scripts/screen_resume.py --resume resume.pdf --criteria ...

# Send auto_yes email manually
```

---

## Scenario 8: Debugging Low Score

**Situation:** Strong candidate scored only 12 (AUTO_NO) - seems wrong.

```bash
# Run screening with detailed output
python3 skills/hiring/scripts/screen_resume.py \
  --resume resume.pdf \
  --criteria skills/hiring/criteria/backend_dev.json

# Review matches:
# Required Skills:
#   ✓ backend (10 pts)
#   ✗ full-stack (0 pts)  ← Missing!
#   ✗ programming (0 pts) ← Missing!
```

**Diagnosis:** Resume doesn't use keywords "full-stack" or "programming". Candidate may describe themselves differently ("software engineer", "web developer").

**Fix:** Add aliases to criteria:
```json
{
  "keyword": "programming",
  "weight": 8,
  "aliases": ["developer", "software engineer", "coding", "web development"]
}
```

Re-screen and score should improve.

---

## Scenario 9: Email Template Customization

**Situation:** You want to add a personal touch to auto-yes emails for CSU students.

```bash
# Create role-specific template
cp skills/hiring/templates/auto_yes.txt \
   skills/hiring/templates/auto_yes_csu.txt

# Edit template
nano skills/hiring/templates/auto_yes_csu.txt
```

**Add CSU-specific content:**
```
Subject: Next Steps - Backend Developer (CSU Student!) at RE Reset

Hi {name},

Fellow Viking! 🎓 Thank you for applying...

We're excited to see CSU students interested in real estate tech...
```

**Update processing script to detect CSU and use custom template** (manual code edit or conditional logic).

---

## Scenario 10: Monthly Hiring Report

**Situation:** You want to analyze hiring funnel performance.

```bash
# Export ClickUp tasks from "Hiring Funnel"
curl -X GET 'https://api.clickup.com/api/v2/list/<list_id>/task' \
  -H 'Authorization: [YOUR_CLICKUP_API_TOKEN]' \
  > hiring_tasks.json

# Analyze with Python or jq
cat hiring_tasks.json | jq '.tasks[] | {name: .name, status: .status.status, created: .date_created}'

# Metrics:
# - Total applications: X
# - Auto-Yes: Y%
# - Review: Z%
# - Auto-No: W%
# - Interview rate: M%
# - Hire rate: N%
```

---

## Common Commands Quick Reference

```bash
# Screen only
python3 skills/hiring/scripts/screen_resume.py --resume FILE --criteria CRITERIA

# Process application
python3 skills/hiring/scripts/process_application.py --resume FILE --role ROLE [--name NAME]

# Extract text only
python3 skills/hiring/scripts/extract_resume.py FILE [--contact]

# Test with sample
python3 skills/hiring/scripts/process_application.py \
  --resume skills/hiring/test_sample_resume.txt \
  --role backend_dev
```

---

**Pro Tips:**

1. **Always test with sample resume first** before processing real candidates
2. **Review first 3-5 applications manually** to validate scoring accuracy
3. **Adjust thresholds based on applicant quality**, not just quantity
4. **Add aliases liberally** - candidates use different terminology
5. **Keep templates warm and personal** - automation shouldn't feel robotic
6. **Monitor ClickUp regularly** - don't let qualified candidates wait too long
7. **Archive old applications** - keep Drive folder organized by date
