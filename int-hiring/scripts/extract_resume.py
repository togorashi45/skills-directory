#!/usr/bin/env python3
"""
Extract text from resume files (PDF, DOCX, TXT).
"""

import sys
import os
import re
from pathlib import Path

def extract_from_pdf(file_path):
    """Extract text from PDF using pdfplumber."""
    try:
        import pdfplumber
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    except ImportError:
        print("ERROR: pdfplumber not installed. Run: pip3 install pdfplumber", file=sys.stderr)
        return None
    except Exception as e:
        print(f"ERROR extracting PDF: {e}", file=sys.stderr)
        return None

def extract_from_docx(file_path):
    """Extract text from DOCX using python-docx."""
    try:
        from docx import Document
        doc = Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except ImportError:
        print("ERROR: python-docx not installed. Run: pip3 install python-docx", file=sys.stderr)
        return None
    except Exception as e:
        print(f"ERROR extracting DOCX: {e}", file=sys.stderr)
        return None

def extract_from_txt(file_path):
    """Extract text from plain text file."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception as e:
        print(f"ERROR reading TXT: {e}", file=sys.stderr)
        return None

def extract_resume_text(file_path):
    """
    Extract text from resume file based on extension.
    
    Args:
        file_path: Path to resume file
        
    Returns:
        Extracted text or None if failed
    """
    path = Path(file_path)
    
    if not path.exists():
        print(f"ERROR: File not found: {file_path}", file=sys.stderr)
        return None
    
    ext = path.suffix.lower()
    
    if ext == '.pdf':
        return extract_from_pdf(file_path)
    elif ext in ['.docx', '.doc']:
        return extract_from_docx(file_path)
    elif ext == '.txt':
        return extract_from_txt(file_path)
    else:
        print(f"ERROR: Unsupported file type: {ext}", file=sys.stderr)
        return None

def extract_contact_info(text):
    """
    Extract contact information from resume text.
    
    Returns:
        dict with email, phone, name (best effort)
    """
    info = {
        'email': None,
        'phone': None,
        'name': None
    }
    
    # Extract email
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = re.findall(email_pattern, text)
    if emails:
        info['email'] = emails[0]  # First email found
    
    # Extract phone
    phone_pattern = r'(\+\d{1,2}\s?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}'
    phones = re.findall(phone_pattern, text)
    if phones:
        info['phone'] = ''.join(phones[0]) if isinstance(phones[0], tuple) else phones[0]
    
    # Extract name (first line that looks like a name - heuristic)
    lines = text.split('\n')
    for line in lines[:10]:  # Check first 10 lines
        line = line.strip()
        if len(line) > 3 and len(line) < 50 and not '@' in line and not any(char.isdigit() for char in line):
            # Likely a name if short, no email, no numbers
            info['name'] = line
            break
    
    return info

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Extract text from resume files')
    parser.add_argument('file', help='Path to resume file')
    parser.add_argument('--contact', action='store_true', help='Also extract contact info')
    
    args = parser.parse_args()
    
    text = extract_resume_text(args.file)
    
    if text:
        if args.contact:
            contact = extract_contact_info(text)
            print(f"Name: {contact['name']}")
            print(f"Email: {contact['email']}")
            print(f"Phone: {contact['phone']}")
            print("\n--- Resume Text ---\n")
        print(text)
    else:
        sys.exit(1)
