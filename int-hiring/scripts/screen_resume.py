#!/usr/bin/env python3
"""
Screen resume against role criteria and calculate score.
"""

import sys
import json
import re
from pathlib import Path

def load_criteria(criteria_file):
    """Load role criteria from JSON file."""
    try:
        with open(criteria_file, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"ERROR loading criteria: {e}", file=sys.stderr)
        return None

def normalize_text(text):
    """Normalize text for matching (lowercase, remove extra spaces)."""
    return re.sub(r'\s+', ' ', text.lower())

def check_keyword(text, keyword, aliases):
    """
    Check if keyword or any alias appears in text.
    Returns match count.
    """
    normalized = normalize_text(text)
    
    # Check main keyword
    count = normalized.count(keyword.lower())
    
    # Check aliases
    for alias in aliases:
        count += normalized.count(alias.lower())
    
    return min(count, 3)  # Cap at 3 mentions to avoid keyword stuffing bonus

def screen_resume(resume_text, criteria):
    """
    Screen resume against criteria and calculate score.
    
    Returns:
        dict with score, status, matches, and details
    """
    score = 0
    matches = {
        'required': [],
        'preferred': [],
        'nice_to_have': []
    }
    
    # Score required skills
    for skill in criteria.get('required', []):
        keyword = skill['keyword']
        weight = skill['weight']
        aliases = skill.get('aliases', [])
        
        match_count = check_keyword(resume_text, keyword, aliases)
        if match_count > 0:
            skill_score = weight * min(match_count, 1)  # Binary for required
            score += skill_score
            matches['required'].append({
                'keyword': keyword,
                'found': True,
                'score': skill_score
            })
        else:
            matches['required'].append({
                'keyword': keyword,
                'found': False,
                'score': 0
            })
    
    # Score preferred skills
    for skill in criteria.get('preferred', []):
        keyword = skill['keyword']
        weight = skill['weight']
        aliases = skill.get('aliases', [])
        
        match_count = check_keyword(resume_text, keyword, aliases)
        if match_count > 0:
            skill_score = weight
            score += skill_score
            matches['preferred'].append({
                'keyword': keyword,
                'found': True,
                'mentions': match_count,
                'score': skill_score
            })
    
    # Score nice-to-have skills
    for skill in criteria.get('nice_to_have', []):
        keyword = skill['keyword']
        weight = skill['weight']
        aliases = skill.get('aliases', [])
        
        match_count = check_keyword(resume_text, keyword, aliases)
        if match_count > 0:
            skill_score = weight
            score += skill_score
            matches['nice_to_have'].append({
                'keyword': keyword,
                'found': True,
                'mentions': match_count,
                'score': skill_score
            })
    
    # Determine status based on thresholds
    thresholds = criteria.get('thresholds', {
        'auto_yes': 25,
        'review': 15,
        'auto_no': 0
    })
    
    if score >= thresholds['auto_yes']:
        status = 'auto_yes'
    elif score >= thresholds['review']:
        status = 'review'
    else:
        status = 'auto_no'
    
    return {
        'score': score,
        'status': status,
        'role': criteria.get('role', 'Unknown'),
        'matches': matches,
        'thresholds': thresholds,
        'summary': generate_summary(matches, score, status)
    }

def generate_summary(matches, score, status):
    """Generate human-readable summary of screening."""
    required_found = [m for m in matches['required'] if m['found']]
    required_missing = [m for m in matches['required'] if not m['found']]
    preferred_found = [m['keyword'] for m in matches.get('preferred', [])]
    nice_found = [m['keyword'] for m in matches.get('nice_to_have', [])]
    
    summary = []
    summary.append(f"Score: {score} ({status.upper()})")
    summary.append(f"Required: {len(required_found)}/{len(matches['required'])} found")
    
    if required_missing:
        summary.append(f"Missing: {', '.join([m['keyword'] for m in required_missing])}")
    
    if preferred_found:
        summary.append(f"Preferred: {', '.join(preferred_found)}")
    
    if nice_found:
        summary.append(f"Nice-to-have: {', '.join(nice_found)}")
    
    return " | ".join(summary)

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Screen resume against role criteria')
    parser.add_argument('--resume', required=True, help='Path to resume file or - for stdin')
    parser.add_argument('--criteria', required=True, help='Path to criteria JSON file')
    parser.add_argument('--json', action='store_true', help='Output JSON instead of human-readable')
    
    args = parser.parse_args()
    
    # Load criteria
    criteria = load_criteria(args.criteria)
    if not criteria:
        sys.exit(1)
    
    # Load resume text
    if args.resume == '-':
        resume_text = sys.stdin.read()
    else:
        # Try to extract from file
        sys.path.insert(0, str(Path(__file__).parent))
        from extract_resume import extract_resume_text
        resume_text = extract_resume_text(args.resume)
        if not resume_text:
            sys.exit(1)
    
    # Screen resume
    result = screen_resume(resume_text, criteria)
    
    # Output
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"\n{'='*60}")
        print(f"RESUME SCREENING RESULT")
        print(f"{'='*60}")
        print(f"Role: {result['role']}")
        print(f"Score: {result['score']}")
        print(f"Status: {result['status'].upper()}")
        print(f"\n{result['summary']}")
        print(f"\n{'='*60}")
        print(f"DETAILS")
        print(f"{'='*60}")
        
        print("\nRequired Skills:")
        for match in result['matches']['required']:
            status = "✓" if match['found'] else "✗"
            print(f"  {status} {match['keyword']} ({match['score']} pts)")
        
        if result['matches'].get('preferred'):
            print("\nPreferred Skills:")
            for match in result['matches']['preferred']:
                print(f"  ✓ {match['keyword']} ({match['score']} pts, {match['mentions']} mentions)")
        
        if result['matches'].get('nice_to_have'):
            print("\nNice-to-Have Skills:")
            for match in result['matches']['nice_to_have']:
                print(f"  ✓ {match['keyword']} ({match['score']} pts, {match['mentions']} mentions)")
        
        print(f"\nThresholds: Auto-Yes={result['thresholds']['auto_yes']}, " +
              f"Review={result['thresholds']['review']}, Auto-No={result['thresholds']['auto_no']}")
        print()
