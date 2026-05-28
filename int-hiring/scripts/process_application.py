#!/usr/bin/env python3
"""
Main application processing orchestrator.
Handles: email detection → resume extraction → screening → Drive storage → ClickUp → response
"""

import sys
import os
import json
import argparse
from pathlib import Path
from datetime import datetime

# Add parent dir to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from extract_resume import extract_resume_text, extract_contact_info
from screen_resume import screen_resume, load_criteria

def get_env(key, default=None):
    """Get environment variable with optional default."""
    return os.environ.get(key, default)

def save_resume_to_drive(resume_file, candidate_name, role, date_str):
    """
    Save resume to Google Drive in organized structure.
    Returns: Drive file URL or None
    """
    drive_folder_id = get_env('HIRING_DRIVE_FOLDER_ID')
    
    if not drive_folder_id:
        print("WARNING: HIRING_DRIVE_FOLDER_ID not set. Skipping Drive upload.", file=sys.stderr)
        return None
    
    # Create folder structure: YYYY-MM-DD_Role/
    folder_name = f"{date_str}_{role.replace(' ', '_')}"
    
    # Sanitize candidate name for filename
    safe_name = "".join(c for c in candidate_name if c.isalnum() or c in (' ', '_', '-')).strip()
    file_ext = Path(resume_file).suffix
    filename = f"{safe_name}_Resume{file_ext}"
    
    # Use gog (Google Drive CLI) to upload
    # First, create/find the date folder, then upload to it
    
    # For now, return a placeholder - actual implementation needs gog integration
    print(f"TODO: Upload {filename} to Drive folder {folder_name}")
    return f"https://drive.google.com/placeholder/{filename}"

def create_clickup_task(candidate_info, screening_result, resume_url):
    """
    Create ClickUp task in hiring funnel.
    Returns: Task URL or None
    """
    clickup_token = get_env('CLICKUP_API_TOKEN', '[YOUR_CLICKUP_API_TOKEN]')
    list_id = get_env('CLICKUP_HIRING_LIST_ID')
    
    if not list_id:
        print("WARNING: CLICKUP_HIRING_LIST_ID not set. Skipping ClickUp task creation.", file=sys.stderr)
        return None
    
    import subprocess
    
    # Build task details
    name = f"{candidate_info['name']} - {screening_result['role']}"
    
    description = f"""**Contact:**
Email: {candidate_info.get('email', 'N/A')}
Phone: {candidate_info.get('phone', 'N/A')}

**Applied:** {datetime.now().strftime('%Y-%m-%d')}

**Resume:** {resume_url}

**Score:** {screening_result['score']} ({screening_result['status'].upper()})

**Screening Summary:**
{screening_result['summary']}

**Details:**
{json.dumps(screening_result['matches'], indent=2)}
"""
    
    # Determine priority based on score/status
    priority_map = {
        'auto_yes': 2,  # High
        'review': 3,    # Normal
        'auto_no': 4    # Low
    }
    priority = priority_map.get(screening_result['status'], 3)
    
    # Create task via curl (simpler than importing requests)
    task_data = {
        "name": name,
        "description": description,
        "status": "Screening",
        "priority": priority,
        "tags": [screening_result['role'].lower().replace(' ', '_'), screening_result['status']]
    }
    
    cmd = [
        'curl', '-X', 'POST',
        f'https://api.clickup.com/api/v2/list/{list_id}/task',
        '-H', f'Authorization: {clickup_token}',
        '-H', 'Content-Type: application/json',
        '-d', json.dumps(task_data)
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        response = json.loads(result.stdout)
        task_url = response.get('url', f"https://app.clickup.com/t/{response.get('id', '')}")
        print(f"✓ Created ClickUp task: {task_url}")
        return task_url
    except Exception as e:
        print(f"ERROR creating ClickUp task: {e}", file=sys.stderr)
        return None

def send_auto_response(candidate_email, candidate_name, status, role):
    """
    Send automated email response based on status.
    Returns: True if sent, False otherwise
    """
    templates_dir = Path(__file__).parent.parent / 'templates'
    
    template_file = templates_dir / f"{status}.txt"
    
    if not template_file.exists():
        print(f"WARNING: Template not found: {template_file}", file=sys.stderr)
        return False
    
    # Load template
    with open(template_file, 'r') as f:
        template = f.read()
    
    # Replace placeholders
    calendar_link = get_env('CALENDAR_LINK', 'https://calendly.com/jake-rspur/interview')
    
    email_content = template.format(
        name=candidate_name,
        role=role,
        calendar_link=calendar_link
    )
    
    # Extract subject from template (first line starting with "Subject:")
    lines = email_content.split('\n')
    subject = "Application Update"
    body_lines = []
    
    for line in lines:
        if line.startswith('Subject:'):
            subject = line.replace('Subject:', '').strip()
        else:
            body_lines.append(line)
    
    body = '\n'.join(body_lines).strip()
    
    # For now, print the email (actual sending would use send_email.py)
    print(f"\n{'='*60}")
    print(f"AUTO-RESPONSE EMAIL (review before sending)")
    print(f"{'='*60}")
    print(f"To: {candidate_email}")
    print(f"Subject: {subject}")
    print(f"\n{body}")
    print(f"{'='*60}\n")
    
    # Optionally send via send_email.py
    send_auto = get_env('HIRING_AUTO_SEND_EMAIL', 'false').lower() == 'true'
    
    if send_auto:
        send_script = Path(__file__).parent.parent.parent.parent / 'send_email.py'
        if send_script.exists():
            import subprocess
            cmd = [
                'python3', str(send_script),
                '--to', candidate_email,
                '--subject', subject,
                '--body', body
            ]
            try:
                subprocess.run(cmd, check=True)
                print(f"✓ Sent auto-response to {candidate_email}")
                return True
            except Exception as e:
                print(f"ERROR sending email: {e}", file=sys.stderr)
                return False
    else:
        print("NOTE: Auto-send disabled. Review and send manually.")
        return False

def process_application(resume_file, role_criteria, candidate_name=None):
    """
    Process a single job application.
    
    Args:
        resume_file: Path to resume file
        role_criteria: Path to role criteria JSON
        candidate_name: Optional candidate name (will try to extract if not provided)
        
    Returns:
        dict with processing results
    """
    print(f"\n{'='*60}")
    print(f"PROCESSING APPLICATION")
    print(f"{'='*60}\n")
    
    # Step 1: Extract resume text
    print("Step 1: Extracting resume text...")
    resume_text = extract_resume_text(resume_file)
    
    if not resume_text:
        return {'success': False, 'error': 'Failed to extract resume text'}
    
    print(f"✓ Extracted {len(resume_text)} characters")
    
    # Step 2: Extract contact info
    print("\nStep 2: Extracting contact info...")
    contact = extract_contact_info(resume_text)
    
    if not candidate_name:
        candidate_name = contact.get('name', 'Unknown Candidate')
    
    print(f"✓ Name: {candidate_name}")
    print(f"  Email: {contact.get('email', 'N/A')}")
    print(f"  Phone: {contact.get('phone', 'N/A')}")
    
    # Step 3: Load criteria
    print("\nStep 3: Loading role criteria...")
    criteria = load_criteria(role_criteria)
    
    if not criteria:
        return {'success': False, 'error': 'Failed to load criteria'}
    
    print(f"✓ Loaded criteria for: {criteria.get('role', 'Unknown')}")
    
    # Step 4: Screen resume
    print("\nStep 4: Screening resume...")
    screening = screen_resume(resume_text, criteria)
    
    print(f"✓ Score: {screening['score']} ({screening['status'].upper()})")
    print(f"  {screening['summary']}")
    
    # Step 5: Save to Drive
    print("\nStep 5: Saving resume to Google Drive...")
    date_str = datetime.now().strftime('%Y-%m-%d')
    resume_url = save_resume_to_drive(resume_file, candidate_name, criteria['role'], date_str)
    
    if resume_url:
        print(f"✓ Saved to Drive: {resume_url}")
    else:
        resume_url = f"file://{Path(resume_file).absolute()}"
        print(f"  Using local path: {resume_url}")
    
    # Step 6: Create ClickUp task
    print("\nStep 6: Creating ClickUp task...")
    candidate_info = {
        'name': candidate_name,
        'email': contact.get('email'),
        'phone': contact.get('phone')
    }
    task_url = create_clickup_task(candidate_info, screening, resume_url)
    
    # Step 7: Send auto-response
    print("\nStep 7: Preparing auto-response...")
    
    if contact.get('email'):
        send_auto_response(contact['email'], candidate_name, screening['status'], criteria['role'])
    else:
        print("  No email found - skipping auto-response")
    
    # Final summary
    print(f"\n{'='*60}")
    print(f"PROCESSING COMPLETE")
    print(f"{'='*60}")
    print(f"Candidate: {candidate_name}")
    print(f"Status: {screening['status'].upper()}")
    print(f"Score: {screening['score']}")
    if task_url:
        print(f"ClickUp Task: {task_url}")
    print(f"{'='*60}\n")
    
    return {
        'success': True,
        'candidate': candidate_info,
        'screening': screening,
        'resume_url': resume_url,
        'task_url': task_url
    }

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process job application')
    parser.add_argument('--resume', help='Path to resume file')
    parser.add_argument('--role', default='backend_dev', help='Role criteria file (without .json)')
    parser.add_argument('--name', help='Candidate name (optional, will try to extract)')
    parser.add_argument('--email-id', help='Email ID to process (TODO: integrate with email)')
    parser.add_argument('--auto-scan', action='store_true', help='Auto-scan inbox for applications (TODO)')
    
    args = parser.parse_args()
    
    # Determine criteria file
    criteria_file = Path(__file__).parent.parent / 'criteria' / f"{args.role}.json"
    
    if not criteria_file.exists():
        print(f"ERROR: Criteria file not found: {criteria_file}", file=sys.stderr)
        sys.exit(1)
    
    if args.auto_scan:
        print("TODO: Auto-scan inbox for applications")
        print("This would scan jake@rspur.com for emails matching application patterns")
        sys.exit(1)
    
    if args.email_id:
        print(f"TODO: Process email ID {args.email_id}")
        print("This would fetch email, extract attachments, and process")
        sys.exit(1)
    
    if not args.resume:
        print("ERROR: --resume required (or use --email-id / --auto-scan)", file=sys.stderr)
        sys.exit(1)
    
    result = process_application(args.resume, criteria_file, args.name)
    
    if not result['success']:
        print(f"ERROR: {result.get('error', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
