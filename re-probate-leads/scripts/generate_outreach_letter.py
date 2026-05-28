#!/usr/bin/env python3
"""
generate_outreach_letter.py — Generate compassionate probate outreach letters.
Usage: python3 generate_outreach_letter.py scored_leads.csv [output_dir]
       python3 generate_outreach_letter.py --single "John Smith" "Mary Smith" "123 Oak St, Denver, CO"

Outputs individual .txt letter files for each lead, ready to print or mail merge.
"""

import csv
import os
import sys
from datetime import date


LETTER_TEMPLATE = """{today}

{pr_name}
{pr_city_state}

Re: Property at {property_address}

Dear {pr_first_name},

I understand you're handling the estate of {decedent_name}, and I wanted to reach out at what I'm sure is a demanding time.

I'm a local real estate investor who specializes in purchasing homes quickly and in as-is condition — which is often helpful for families navigating probate. There's no need to clean out, repair, or list the property with an agent.

If selling {property_address} is something the estate may need to do, I'd be glad to make a straightforward, no-obligation cash offer within 24 hours of speaking with you.

Benefits I can offer the estate:
• Close in as-is condition — no repairs needed
• Flexible closing timeline that works for probate court
• No commissions, no fees, no surprises
• Cash offer within 24 hours

My contact information:
[YOUR NAME]
[YOUR PHONE]
[YOUR EMAIL]

I respect that timing is sensitive. There's absolutely no pressure — I just wanted you to know this option exists when the time is right.

Respectfully,

[YOUR NAME]
[YOUR COMPANY]
"""


def generate_letter(pr_name: str, decedent_name: str, property_address: str,
                    pr_city_state: str = "") -> str:
    pr_first_name = pr_name.split()[0] if pr_name else "Estate Representative"
    today = date.today().strftime("%B %d, %Y")

    return LETTER_TEMPLATE.format(
        today=today,
        pr_name=pr_name or "Personal Representative",
        pr_city_state=pr_city_state,
        pr_first_name=pr_first_name,
        decedent_name=decedent_name or "the Decedent",
        property_address=property_address,
    )


def generate_from_csv(input_file: str, output_dir: str = "letters"):
    os.makedirs(output_dir, exist_ok=True)

    with open(input_file, newline="") as f:
        leads = list(csv.DictReader(f))

    # Only generate for HIGH and MEDIUM tier
    actionable = [l for l in leads if l.get("tier") in ("HIGH", "MEDIUM")]
    print(f"Generating letters for {len(actionable)} actionable leads (HIGH/MEDIUM tier)...")

    for i, lead in enumerate(actionable):
        pr_name = lead.get("personal_representative", lead.get("pr_name", "Personal Representative"))
        decedent = lead.get("decedent_name", "the Decedent")
        address = lead.get("address", "")
        city = lead.get("city", "")
        state = lead.get("state", "")
        pr_city_state = f"{city}, {state}" if city else ""
        prop_address = f"{address}, {city}, {state}".strip(", ")

        letter = generate_letter(pr_name, decedent, prop_address, pr_city_state)

        filename = f"{output_dir}/letter_{i+1:03d}_{address[:30].replace(' ', '_')}.txt"
        with open(filename, "w") as f:
            f.write(letter)

    print(f"Letters saved to: {output_dir}/")
    return output_dir


def main():
    if "--single" in sys.argv:
        idx = sys.argv.index("--single")
        pr_name = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else "Personal Representative"
        decedent = sys.argv[idx + 2] if idx + 2 < len(sys.argv) else "the Decedent"
        address = sys.argv[idx + 3] if idx + 3 < len(sys.argv) else "[Property Address]"
        print(generate_letter(pr_name, decedent, address))
    elif len(sys.argv) >= 2:
        output_dir = sys.argv[2] if len(sys.argv) > 2 else "letters"
        generate_from_csv(sys.argv[1], output_dir)
    else:
        print("Usage:")
        print("  python3 generate_outreach_letter.py scored_leads.csv [output_dir]")
        print("  python3 generate_outreach_letter.py --single 'PR Name' 'Decedent Name' 'Property Address'")


if __name__ == "__main__":
    main()
