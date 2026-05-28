# SKILL.md — Lead Forge Attorney (Counsel)

**Role:** Legal document processing  
**Trigger:** Invoked by Investigator when PDFs are queued, or run standalone on document backlog  
**System:** Lead Forge — Colorado Front Range  
**Output:** Structured legal data written to `ocr_documents` table and linked to `properties` + `distress_signals`

---

## Overview

The Attorney processes legal PDF documents that the Investigator collects or that are manually added to the queue. It extracts structured data from:

1. **NED Filings** — Notice of Election and Demand
2. **Notice of Substitute Trustee (NOST)** — recorded documents from clerk & recorder
3. **Probate Filings** — petitions, inventories, notices
4. **Tax Delinquent Publications** — annual PDFs from county treasurers

The Attorney uses a two-stage extraction pipeline:
- Stage 1: `pdfplumber` for digitally-created PDFs (fast, accurate)
- Stage 2: `pytesseract` fallback for scanned/image PDFs

Every extraction gets a confidence score. Low-confidence extractions are flagged for the Judge.

---

## System Dependencies

```
Python 3.11+
Tesseract OCR: brew install tesseract
poppler (for pdf2image): brew install poppler

Python packages:
pdfplumber==0.11.0
pytesseract==0.3.10
pdf2image==1.17.0
Pillow==10.2.0
SQLAlchemy==2.0.28
structlog==24.1.0
```

Environment variables:
```
DATABASE_URL=postgresql://user:pass@localhost:5432/lead_forge
PDF_QUEUE_DIR=/data/lead_forge/pdf_queue
PDF_PROCESSED_DIR=/data/lead_forge/pdf_processed
```

---

## 1. Document Type Identification

Before extraction, identify what type of document you're reading.

### Method 1: Filename Convention
If the document was downloaded by the Investigator, it follows this naming pattern:
```
{county}_{doc_type}_{case_or_file_number}_{YYYYMMDD}.pdf
```
Examples:
- `larimer_ned_2026-001423_20260324.pdf`
- `adams_tax_delinquent_list_20261015.pdf`
- `el_paso_nost_recording_20260315.pdf`
- `denver_probate_PR2026441_20260310.pdf`

### Method 2: Text Pattern Matching
If the filename is unknown, read the first 500 characters of extracted text and match against these patterns:

```python
DOC_TYPE_PATTERNS = {
    "ned": [
        r"notice of election and demand",
        r"notice of election & demand",
        r"NED",
        r"foreclosure.*election",
    ],
    "nost": [
        r"notice of (appointment of )?substitute trustee",
        r"substitution of trustee",
        r"appointment of successor trustee",
    ],
    "probate": [
        r"petition for probate",
        r"petition for formal probate",
        r"letters testamentary",
        r"letters of administration",
        r"notice to creditors",
        r"estate of",
    ],
    "tax_delinquent_list": [
        r"tax lien sale",
        r"delinquent (property )?tax",
        r"notice of delinquency",
        r"list of delinquent",
    ],
}

def identify_doc_type(text: str) -> str:
    lower_text = text.lower()
    for doc_type, patterns in DOC_TYPE_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, lower_text):
                return doc_type
    return "unknown"
```

If `doc_type = "unknown"`, log as `UNKNOWN_DOC_TYPE` and write to `ocr_documents` with `extracted_fields = null`. Do not attempt extraction.

---

## 2. PDF Extraction Pipeline

```python
def extract_pdf_text(pdf_path: str) -> tuple[str, str]:
    """
    Returns: (text, method_used)
    method_used: 'pdfplumber' | 'pytesseract'
    """
    # Stage 1: pdfplumber (digital PDFs)
    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    
    if len(text.strip()) > 100:
        return text, "pdfplumber"
    
    # Stage 2: pytesseract (scanned/image PDFs)
    images = pdf2image.convert_from_path(pdf_path, dpi=300)
    ocr_text = ""
    for img in images:
        img_preprocessed = preprocess_for_ocr(img)
        ocr_text += pytesseract.image_to_string(
            img_preprocessed,
            config="--psm 6 --oem 3"  # PSM 6 = assume uniform block of text
        )
    
    return ocr_text, "pytesseract"


def preprocess_for_ocr(img):
    """Improve OCR accuracy with image preprocessing"""
    from PIL import Image, ImageFilter, ImageEnhance
    
    # Convert to grayscale
    img = img.convert("L")
    # Increase contrast
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(2.0)
    # Apply slight sharpening
    img = img.filter(ImageFilter.SHARPEN)
    
    return img
```

---

## 3. Confidence Scoring

Calculate OCR confidence before writing to database.

```python
def calculate_confidence(text: str, method: str, extracted_fields: dict, required_fields: list) -> float:
    """
    Confidence is a composite score 0.0 to 1.0.
    
    Factors:
    - Field coverage: what % of required fields were extracted
    - Text quality: presence of garbled characters
    - Method penalty: pytesseract gets -0.10 base penalty
    """
    
    # Field coverage (0.0 - 0.6)
    extracted_count = sum(1 for f in required_fields if extracted_fields.get(f))
    field_coverage = (extracted_count / len(required_fields)) * 0.6
    
    # Text quality (0.0 - 0.3)
    # Count garbled chars (non-printable, unusual sequences)
    garble_ratio = len(re.findall(r'[^\x20-\x7E\n]', text)) / max(len(text), 1)
    text_quality = max(0, 0.3 - (garble_ratio * 3))
    
    # Method base (0.0 - 0.1)
    method_base = 0.10 if method == "pdfplumber" else 0.0
    
    confidence = field_coverage + text_quality + method_base
    
    # Pytesseract penalty if garble is high
    if method == "pytesseract" and garble_ratio > 0.05:
        confidence -= 0.15
    
    return round(max(0.0, min(1.0, confidence)), 2)
```

**Confidence thresholds:**
- `>= 0.85`: High confidence — write directly, no flag
- `0.60 – 0.84`: Medium confidence — write, flag for Judge spot-check
- `0.40 – 0.59`: Low confidence — write with `needs_review = True`, Judge must approve
- `< 0.40`: Failed extraction — write raw text only, flag as `EXTRACTION_FAILED`

---

## 4. Extraction Templates by Document Type

### 4.1 NED Filings

**Required fields:**
```
property_address, parcel_number, owner_name (grantor), 
ned_recording_date, beneficiary, original_principal_amount
```

**Optional fields:**
```
legal_description, scheduled_sale_date, trustee_name, county
```

```python
NED_PATTERNS = {
    "property_address": [
        r"(?:property|premises|described as|located at)[:\s]+(.+?)(?:\n|legal description)",
        r"(\d{1,5}\s+\w[\w\s]+(?:st|street|ave|avenue|blvd|boulevard|dr|drive|rd|road|ln|lane|ct|court|way|pl|place|cir|circle)\.?\s*(?:,\s*\w+)?)",
    ],
    "parcel_number": [
        r"(?:schedule|parcel|pin|account)[:\s#]+(\d{2}[-\s]\d{2}[-\s]\d{3}[-\s]\d{3})",
        r"parcel[:\s]+(\d{8,15})",
    ],
    "owner_name": [
        r"(?:grantor|borrower|trustor)[:\s]+([A-Z][A-Za-z\s,\.]+?)(?:\n|,\s*(?:and|a\s|the\s))",
        r"(?:owner)[:\s]+([A-Z][A-Za-z\s,\.]+?)(?:\n)",
    ],
    "ned_recording_date": [
        r"(?:recorded|recording date|filed)[:\s]+(\w+ \d{1,2},?\s*\d{4})",
        r"(?:recorded|filed)[:\s]+(\d{1,2}/\d{1,2}/\d{4})",
        r"(?:recorded|filed)[:\s]+(\d{4}-\d{2}-\d{2})",
    ],
    "beneficiary": [
        r"(?:beneficiary|lender|mortgagee)[:\s]+(.+?)(?:\n|,\s*a\s)",
        r"(?:payee|holder)[:\s]+(.+?)(?:\n)",
    ],
    "original_principal_amount": [
        r"\$\s*([\d,]+\.?\d*)",
        r"(?:principal|loan amount|amount)[:\s]+\$?([\d,]+\.?\d*)",
    ],
}
```

### 4.2 Notice of Substitute Trustee (NOST)

**Required fields:**
```
recording_date, county, grantor_name, original_trustee,
substitute_trustee, beneficiary, property_address, deed_of_trust_date
```

**Optional fields:**
```
legal_description, substitute_trustee_address, deed_book_page
```

```python
NOST_PATTERNS = {
    "recording_date": [
        r"(?:recorded|recording date)[:\s]+(\w+ \d{1,2},?\s*\d{4})",
        r"(?:recorded)[:\s]+(\d{1,2}/\d{1,2}/\d{4})",
    ],
    "county": [
        r"(?:county of|state of colorado,?\s+county of)\s+(\w+)",
        r"(\w+)\s+county,?\s+(?:colorado|co)",
    ],
    "grantor_name": [
        r"(?:grantor|trustor|borrower)[:\s]+(.+?)(?:\n|,)",
        r"(?:made by)\s+(.+?)(?:\n|,\s+dated)",
    ],
    "original_trustee": [
        r"(?:original trustee|current trustee)[:\s]+(.+?)(?:\n)",
        r"(?:trustee is)\s+(.+?)(?:\n|,)",
    ],
    "substitute_trustee": [
        r"(?:substitute trustee|successor trustee|new trustee)[:\s]+(.+?)(?:\n)",
        r"(?:appointed as trustee)[:\s]*(.+?)(?:\n)",
    ],
    "beneficiary": [
        r"(?:beneficiary|lender)[:\s]+(.+?)(?:\n)",
        r"(?:for the benefit of)\s+(.+?)(?:\n|\.)",
    ],
    "deed_of_trust_date": [
        r"(?:deed of trust|trust deed)[,\s]+dated\s+(\w+ \d{1,2},?\s*\d{4})",
        r"(?:deed of trust)[,\s]+dated\s+(\d{1,2}/\d{1,2}/\d{4})",
    ],
    "property_address": [
        r"(?:property|premises|located at)[:\s]+(.+?)(?:\n|legal description)",
        r"(\d{1,5}\s+\w[\w\s]+(?:st|street|ave|avenue|blvd|boulevard|dr|drive|rd|road|ln|lane|ct|court|way)\.?)",
    ],
}
```

### 4.3 Probate Filings

**Required fields:**
```
case_number, decedent_name, filing_date, court_name
```

**Optional fields:**
```
personal_representative_name, personal_representative_address,
estimated_estate_value, property_addresses, heir_names, estate_status
```

```python
PROBATE_PATTERNS = {
    "case_number": [
        r"(?:case no|case number|file no|docket)[:\s.]+(\d{2}[A-Z]{2}\d+)",
        r"(?:case)[:\s]+(\d{4}[-\s]?PR[-\s]?\d+)",
        r"(\d{2}[A-Z]{1,3}\d{4,8})",
    ],
    "decedent_name": [
        r"(?:estate of|in the matter of the estate of|in re:?\s+estate of)[:\s]+([A-Z][A-Za-z\s,\.]+?)(?:\n|,\s+deceased)",
        r"(?:deceased)[:\s]+([A-Z][A-Za-z\s,\.]+?)(?:\n)",
    ],
    "filing_date": [
        r"(?:filed|date filed|petition date)[:\s]+(\w+ \d{1,2},?\s*\d{4})",
        r"(?:filed)[:\s]+(\d{1,2}/\d{1,2}/\d{4})",
    ],
    "court_name": [
        r"((?:district|probate|county)\s+court[,\s]+(?:\w+\s+)*county[,\s]+colorado)",
        r"(denver probate court)",
    ],
    "personal_representative": [
        r"(?:personal representative|administrator|executor)[:\s]+([A-Z][A-Za-z\s,\.]+?)(?:\n|,)",
    ],
    "estimated_estate_value": [
        r"(?:estimated value|total estate|gross estate)[:\s]+\$?([\d,]+\.?\d*)",
    ],
}
```

### 4.4 Tax Delinquent Lists (PDF)

Tax delinquent PDFs are tabular. Use `pdfplumber`'s table extraction first.

```python
def extract_tax_delinquent_table(pdf_path: str, county: str) -> list[dict]:
    records = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            # Try table extraction first
            tables = page.extract_tables()
            for table in tables:
                for row in table[1:]:  # skip header
                    if row and any(cell for cell in row):
                        record = map_tax_row_to_schema(row, county)
                        if record:
                            records.append(record)
            
            # If no tables found, fall back to text extraction
            if not tables:
                text = page.extract_text() or ""
                records.extend(parse_tax_delinquent_text(text, county))
    
    return records


def map_tax_row_to_schema(row: list, county: str) -> dict:
    """
    Column order varies by county. Map by header inspection on first page.
    Common patterns:
    Adams: [parcel_no, owner_name, property_address, mailing_address, amount_due]
    Jefferson: [schedule_no, owner_name, situs_address, mailing_address, tax_year, amount]
    El Paso: [account_no, owner_name, property_address, amount]
    """
    # Implementation will vary per county — document the column order on first run
    pass
```

---

## 5. Field Validation Rules

After extraction, validate every field before writing to database.

```python
import re
from datetime import datetime

def validate_extracted_fields(fields: dict, doc_type: str) -> tuple[dict, list[str]]:
    """
    Returns: (validated_fields, validation_errors)
    """
    errors = []
    validated = fields.copy()
    
    # Date validation
    date_fields = ["ned_recording_date", "recording_date", "filing_date", 
                   "scheduled_sale_date", "deed_of_trust_date"]
    for field in date_fields:
        if validated.get(field):
            parsed_date = parse_flexible_date(validated[field])
            if parsed_date:
                validated[field] = parsed_date.strftime("%Y-%m-%d")
            else:
                errors.append(f"INVALID_DATE:{field}:{validated[field]}")
                validated[field] = None
    
    # Address validation (basic)
    addr_fields = ["property_address"]
    for field in addr_fields:
        if validated.get(field):
            addr = validated[field].strip()
            # Must start with a number
            if not re.match(r'^\d+', addr):
                errors.append(f"INVALID_ADDRESS:{field}:{addr[:50]}")
                validated[field] = None
            # Must be reasonable length
            elif len(addr) < 10 or len(addr) > 200:
                errors.append(f"SUSPICIOUS_ADDRESS_LENGTH:{field}")
    
    # Name validation
    name_fields = ["owner_name", "grantor_name", "decedent_name", "personal_representative"]
    for field in name_fields:
        if validated.get(field):
            name = validated[field].strip()
            # Flag if all uppercase AND very short (likely OCR artifact)
            if len(name) < 3:
                errors.append(f"INVALID_NAME_TOO_SHORT:{field}:{name}")
                validated[field] = None
            # Flag garbled characters
            garble = re.findall(r'[^a-zA-Z\s\.,\'-]', name)
            if len(garble) > 2:
                errors.append(f"GARBLED_NAME:{field}:{name[:50]}")
    
    # Money validation
    money_fields = ["original_principal_amount", "estimated_estate_value", "total_amount_owed"]
    for field in money_fields:
        if validated.get(field):
            clean = re.sub(r'[,$\s]', '', str(validated[field]))
            try:
                amount = float(clean)
                if amount <= 0 or amount > 50_000_000:
                    errors.append(f"SUSPICIOUS_AMOUNT:{field}:{amount}")
                validated[field] = amount
            except ValueError:
                errors.append(f"INVALID_AMOUNT:{field}:{validated[field]}")
                validated[field] = None
    
    # Parcel number validation (Colorado format)
    if validated.get("parcel_number"):
        parcel = validated["parcel_number"]
        # Colorado parcel: XX-XX-XXX-XXX or XXXXXXXXXXXX (digits only)
        if not re.match(r'^[\d\-]{8,20}$', parcel.replace(' ', '-')):
            errors.append(f"INVALID_PARCEL:{parcel}")
    
    return validated, errors


def parse_flexible_date(date_str: str):
    """Parse date in any of several formats"""
    formats = [
        "%B %d, %Y", "%B %d %Y", "%b %d, %Y", "%b %d %Y",
        "%m/%d/%Y", "%m-%d-%Y", "%Y-%m-%d",
        "%m/%d/%y",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(date_str.strip(), fmt)
        except ValueError:
            continue
    return None
```

---

## 6. Database Write

After extraction and validation, write to `ocr_documents` and update the linked records.

```python
def write_document_record(
    pdf_path: str,
    county: str,
    doc_type: str,
    source_url: str,
    ocr_text: str,
    extracted_fields: dict,
    confidence: float,
    validation_errors: list,
    needs_review: bool
):
    """Write to ocr_documents table"""
    db.execute("""
        INSERT INTO ocr_documents 
          (county, doc_type, source_url, file_path, ocr_text, extracted_fields, 
           ocr_confidence, validation_errors, needs_review, created_at)
        VALUES 
          ($1, $2, $3, $4, $5, $6, $7, $8, $9, NOW())
        RETURNING id
    """, [county, doc_type, source_url, pdf_path, ocr_text,
          json.dumps(extracted_fields), confidence, 
          json.dumps(validation_errors), needs_review])
```

**Link to property record:**
- After writing OCR document, attempt to match `property_address` to existing `properties` by address hash
- If match found: add `distress_signal` record linked to both `property_id` and `ocr_document_id`
- If no match: write to `unmatched_documents` queue — the Judge reviews these

---

## 7. Handling Image-Only PDFs

Signs that a PDF is image-only:
- `pdfplumber` returns empty or < 100 chars
- `pdfplumber` returns only garbled characters
- PDF metadata shows "Scanned" or scan software

If image-only detected:
1. Log: `[DOC] {filename} — image-only PDF, using pytesseract`
2. Run full pytesseract pipeline
3. Apply `-0.10` base confidence penalty
4. If confidence still < 0.40 after OCR: log `POOR_SCAN_QUALITY`, flag for Judge

For very poor scans (confidence < 0.25):
- Write `ocr_text` raw anyway (for record)
- Set `extracted_fields = null`
- Set `needs_review = True`
- Log: `UNREADABLE_DOCUMENT — manual review required`

---

## 8. Processing Queue

The Attorney processes documents from a queue directory:

```
PDF_QUEUE_DIR/
  ├── ned/
  ├── nost/
  ├── probate/
  └── tax_delinquent/
```

**Queue processing logic:**
1. Scan each subdirectory for unprocessed PDFs
2. Process each file (extract → validate → write)
3. Move file to `PDF_PROCESSED_DIR/{doc_type}/YYYY-MM-DD/`
4. Log result to `attorney_run_log`

**Batch processing:** Process up to 100 documents per run. If queue > 100, process oldest first and log backlog count.

---

## 9. Error Handling

**Corrupted PDF:**
- `pdfplumber` throws exception → log `CORRUPTED_PDF`, move to `errors/` directory, skip

**Password-protected PDF:**
- pdfplumber raises `PdfReadError` → log `ENCRYPTED_PDF`, move to `manual_review/`, skip

**Multi-document PDF (e.g., batch recording):**
- May contain multiple notices in one PDF
- Detect by counting occurrences of `NOTICE OF` or `IN THE MATTER OF` in text
- If > 1 occurrence: extract each as separate document, log count

**Unknown document type:**
- Log `UNKNOWN_DOC_TYPE`, write raw OCR text to `ocr_documents`, set `doc_type = 'unknown'`
- Flag for Judge

---

## 10. Run Summary

After processing all queued documents:

```
LEAD FORGE ATTORNEY — Processing Summary
Date: 2026-03-25 02:52 MST

DOCUMENTS PROCESSED: 23
  NED:               8  (avg confidence: 0.87)
  NOST:              6  (avg confidence: 0.79)
  Probate:           4  (avg confidence: 0.71)
  Tax Delinquent:    5  (avg confidence: 0.92)

CONFIDENCE BREAKDOWN:
  High (>= 0.85):    14 documents
  Medium (0.60-0.84): 7 documents → flagged for Judge spot-check
  Low (0.40-0.59):    1 document → needs_review = True
  Failed (< 0.40):    1 document → EXTRACTION_FAILED

VALIDATION ERRORS: 4 total
  INVALID_DATE: 2
  GARBLED_NAME: 1
  INVALID_ADDRESS: 1

QUEUE REMAINING: 0
ERRORS: 1 (see attorney_run_log)
```

---

## 11. Field Output Schema Reference

All successfully extracted documents write to `ocr_documents.extracted_fields` as JSON:

### NED
```json
{
  "doc_type": "ned",
  "county": "string",
  "property_address": "string",
  "parcel_number": "string",
  "owner_name": "string",
  "ned_recording_date": "YYYY-MM-DD",
  "beneficiary": "string",
  "original_principal_amount": 250000.00,
  "legal_description": "string or null",
  "scheduled_sale_date": "YYYY-MM-DD or null",
  "trustee_name": "string or null"
}
```

### NOST
```json
{
  "doc_type": "nost",
  "county": "string",
  "recording_date": "YYYY-MM-DD",
  "grantor_name": "string",
  "original_trustee": "string",
  "substitute_trustee": "string",
  "beneficiary": "string",
  "property_address": "string",
  "deed_of_trust_date": "YYYY-MM-DD",
  "legal_description": "string or null",
  "deed_book_page": "string or null"
}
```

### Probate
```json
{
  "doc_type": "probate",
  "county": "string",
  "case_number": "string",
  "decedent_name": "string",
  "filing_date": "YYYY-MM-DD",
  "court_name": "string",
  "personal_representative_name": "string or null",
  "personal_representative_address": "string or null",
  "estimated_estate_value": 0.00,
  "heir_names": ["string"] or null,
  "property_addresses": ["string"] or null,
  "estate_status": "Open | Closed | Unknown"
}
```

### Tax Delinquent
```json
{
  "doc_type": "tax_delinquent",
  "county": "string",
  "parcel_number": "string",
  "owner_name": "string",
  "property_address": "string",
  "mailing_address": "string or null",
  "tax_year_earliest_delinquent": 2023,
  "years_delinquent": 2,
  "total_amount_owed": 4250.00,
  "sale_year": 2025
}
```

---

*Lead Forge Attorney SKILL.md v1.0 | March 2026 | RE Reset*
