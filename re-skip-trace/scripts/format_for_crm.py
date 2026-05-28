#!/usr/bin/env python3
"""
format_for_crm.py — Format skip trace results for CRM import (GHL / FollowUp Boss / Podio).
Usage: python3 format_for_crm.py leads_final.csv crm_import.csv [crm_type]

Supported CRM types: ghl, followupboss, podio, generic (default: generic)
"""

import csv
import sys

CRM_FIELD_MAPS = {
    "generic": {
        "owner_name": "owner_name",
        "address": "address",
        "city": "city",
        "state": "state",
        "zip": "zip",
        "phone_1": "best_phone",
        "email_1": "best_email",
        "confidence_score": "confidence_score",
    },
    "ghl": {
        "owner_name": "full_name",
        "address": "address1",
        "city": "city",
        "state": "state",
        "zip": "postal_code",
        "phone_1": "phone",
        "email_1": "email",
        "confidence_score": "custom_field_confidence",
    },
    "followupboss": {
        "owner_name": "name",
        "address": "street",
        "city": "city",
        "state": "state",
        "zip": "zip",
        "phone_1": "phones[0][value]",
        "email_1": "emails[0][value]",
        "confidence_score": "notes",
    },
}


def format_for_crm(input_file: str, output_file: str, crm_type: str = "generic"):
    field_map = CRM_FIELD_MAPS.get(crm_type, CRM_FIELD_MAPS["generic"])
    output_fields = list(field_map.values()) + ["source", "skip_trace_date"]

    with open(input_file, newline="") as f:
        rows = list(csv.DictReader(f))

    from datetime import date

    today = date.today().isoformat()

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=output_fields)
        writer.writeheader()
        for row in rows:
            out_row = {}
            for src_field, dst_field in field_map.items():
                out_row[dst_field] = row.get(src_field, "")
            out_row["source"] = "BatchSkipTracing"
            out_row["skip_trace_date"] = today
            writer.writerow(out_row)

    print(f"CRM-ready export ({crm_type}): {len(rows)} records → {output_file}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 format_for_crm.py <input.csv> <output.csv> [crm_type]")
        print("CRM types: generic, ghl, followupboss, podio")
        sys.exit(1)
    crm_type = sys.argv[3] if len(sys.argv) > 3 else "generic"
    format_for_crm(sys.argv[1], sys.argv[2], crm_type)
