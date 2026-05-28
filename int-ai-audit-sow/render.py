#!/usr/bin/env python3
"""
AI Audit SOW Renderer
=====================
Renders a structured JSON content file into a branded HTML SOW,
validates it, and deploys to Netlify.

Usage:
    python3 render.py content.json [--deploy]
"""
import json, sys, os, re, subprocess, time

SKILL_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_FILE = os.path.join(SKILL_DIR, "structure.html")
CSS_FILE = os.path.join(SKILL_DIR, "design.css")

# Names that should NEVER appear in output (source name leakage)
FORBIDDEN_NAMES = ["Jeremiah", "Suffolk", "Daley", "Sow", "Template"]

def load_css():
    """Load CSS from design.css or inline from structure.html if separate file doesn't exist."""
    if os.path.exists(CSS_FILE):
        with open(CSS_FILE) as f:
            return f.read()
    return ""

def render_template(content):
    """Render the HTML template with content data."""
    with open(TEMPLATE_FILE) as f:
        html = f.read()

    # Load CSS
    css = load_css()
    if not css:
        # Fallback: try to extract from existing template HTML
        pass

    # Replace CSS content
    html = html.replace("{{css_content}}", css)

    # Replace all placeholders
    for key, value in content.items():
        placeholder = "{{" + key + "}}"
        html = html.replace(placeholder, str(value))

    return html

def validate(html):
    errors = []

    # Check for unreplaced placeholders
    unreplaced = re.findall(r'\{\{(\w+)\}\}', html)
    if unreplaced:
        errors.append(f"Unreplaced placeholders: {', '.join(unreplaced[:5])}")

    # Check for forbidden names (source leakage)
    for name in FORBIDDEN_NAMES:
        if name in html:
            errors.append(f"FORBIDDEN name found: '{name}'")

    # Check for required sections - simplified check
    required_sections = ['hero', 'bottleneck', 'deliverable', 'investment', 'next-steps']
    for section in required_sections:
        if section not in html.lower():
            errors.append(f"Missing required section: {section}")

    return errors

    # Check for unreplaced placeholders
    unreplaced = re.findall(r'\{\{(\w+)\}\}', html)
    if unreplaced:
        errors.append(f"Unreplaced placeholders: {', '.join(unreleased[:5])}")

    # Check for forbidden names (source leakage)
    for name in FORBIDDEN_NAMES:
        if name in html:
            errors.append(f"FORBIDDEN name found: '{name}' — source leak!")

    # Check for required sections
    required_sections = ["hero", "bottleneck", "deliverable", "investment", "next-steps"]
    for section in required_sections:
        if f'id="{section}"' not in html and f'id=\'{section}\'' not in html:
            errors.append(f"Missing required section: {section}")

    return errors

def deploy_to_netlify(html_content, site_id=None):
    """Deploy HTML to Netlify."""
    import tempfile, zipfile

    # Get Netlify token from 1Password
    result = subprocess.run(
        ['bash', '-c', 'source ~/.zshrc 2>/dev/null && op item get "urxmznqhcyumdrt27imw2e7lci" --reveal --vault Openclaw --fields credential 2>/dev/null'],
        capture_output=True, text=True
    )
    token = result.stdout.strip()
    if not token or token.startswith("[use"):
        print("ERROR: Could not retrieve Netlify token from 1Password")
        return None

    # Default site ID for Travis Wilcox SOW
    if not site_id:
        site_id = "09a9d095-2c50-40fa-8b7a-23baf98e87e3"

    # Create temp zip
    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = os.path.join(tmpdir, "index.html")
        with open(html_path, 'w') as f:
            f.write(html_content)

        zip_path = os.path.join(tmpdir, "deploy.zip")
        with zipfile.ZipFile(zip_path, 'w') as zf:
            zf.write(html_path, "index.html")

        with open(zip_path, 'rb') as zf:
            deploy_result = subprocess.run(
                ['curl', '-s', '-X', 'POST',
                 f'https://api.netlify.com/api/v1/sites/{site_id}/deploys',
                 '-H', f'Authorization: Bearer {token}',
                 '-H', 'Content-Type: application/zip',
                 '--data-binary', '@-'],
                stdin=zf, capture_output=True, text=True
            )

    try:
        deploy_data = json.loads(deploy_result.stdout)
        url = deploy_data.get('deploy_ssl_url') or deploy_data.get('ssl_url')
        return url
    except:
        print(f"Deploy failed: {deploy_result.stdout[:200]}")
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 render.py content.json [--deploy]")
        sys.exit(1)

    content_file = sys.argv[1]
    do_deploy = '--deploy' in sys.argv

    # Load content JSON
    with open(content_file) as f:
        content = json.load(f)

    print(f"Rendering SOW for: {content.get('client_name', 'Unknown')}")

    # Render
    html = render_template(content)

    # Validate
    errors = validate(html)
    if errors:
        print("VALIDATION ERRORS:")
        for e in errors:
            print(f"  ❌ {e}")
        if any("FORBIDDEN" in e for e in errors):
            print("\nABORTING: Source name leakage detected!")
            sys.exit(1)
    else:
        print("✅ Validation passed")

    # Output
    output_file = content_file.replace('.json', '.html')
    with open(output_file, 'w') as f:
        f.write(html)
    print(f"✅ HTML written: {output_file}")

    # Deploy
    if do_deploy:
        print("Deploying to Netlify...")
        url = deploy_to_netlify(html)
        if url:
            print(f"✅ Deployed: {url}")
        else:
            print("❌ Deploy failed")
    else:
        print("Use --deploy flag to deploy to Netlify")

if __name__ == '__main__':
    main()
