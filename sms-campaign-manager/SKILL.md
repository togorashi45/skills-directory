---
name: sms-campaign-manager
description: |
  Bulk SMS campaigns with TCPA compliance, opt-out handling, and automated drip sequences for real estate investors.
  Use when: launching SMS outreach to leads, setting up drip sequences, managing opt-outs, or bulk messaging campaigns.
  Triggers on: "SMS campaign", "text blast", "SMS drip", "text message sequence", "bulk SMS", "launch SMS campaign", "set up text drip"
metadata:
  openclaw:
    emoji: "📱"
    requires:
      env: ["TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN"]
---

# SMS Campaign Manager

Bulk SMS campaigns for real estate investors with full TCPA compliance, opt-out management, and automated drip sequences. This skill helps you launch compliant text message campaigns to motivated sellers, cash buyers, or any lead list.

## When to Use

- Launching SMS outreach to new lead lists
- Setting up automated drip sequences for follow-up
- Managing opt-outs and compliance
- Bulk messaging campaigns (deal blasts, webinars, events)
- Re-engaging cold leads with strategic sequences

## Trigger Phrases

- "Launch SMS campaign"
- "Set up text blast"
- "Create SMS drip sequence"
- "Bulk SMS to my list"
- "Text message campaign"
- "SMS follow-up sequence"
- "Send mass text to leads"

## Inputs

| Input | Description | Required |
|-------|-------------|----------|
| Target audience | Lead list segment (motivated sellers, cash buyers, etc.) | Yes |
| Campaign type | One-time blast or drip sequence | Yes |
| Message content | Base message or template | Yes |
| Timing | Schedule or drip intervals | No (defaults to immediate) |
| Compliance check | Verify TCPA consent status | Yes |

## Outputs

- SMS campaign configuration
- Message templates (TCPA-compliant)
- Opt-out handling workflow
- Delivery tracking setup
- Compliance audit log

## Step-by-Step Usage

### Step 1: Define Campaign Parameters

Identify:
- Target audience segment (who you're texting)
- Campaign goal (appointment setting, deal announcement, re-engagement)
- Single blast vs. multi-touch drip sequence
- Compliance status of your list

### Step 2: Prepare TCPA-Compliant Messages

Key compliance requirements:
- Include your business name in first message
- Provide clear opt-out instructions ("Reply STOP to opt out")
- Only text between 8 AM - 9 PM local time
- Honor opt-outs within 24 hours
- Maintain consent records

### Step 3: Set Up Using Twilio

```bash
# Required environment variables
export TWILIO_ACCOUNT_SID="ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
export TWILIO_AUTH_TOKEN="your_auth_token"
export TWILIO_PHONE_NUMBER="+15551234567"

# Install Twilio CLI (if not already installed)
brew install twilio

# Send single test message
twilio api:core:messages:create \
  --from "$TWILIO_PHONE_NUMBER" \
  --to "+15559876543" \
  --body "Hi [Name], this is [Company] following up on your property inquiry. Reply STOP to opt out."
```

### Step 4: Launch Campaign

For one-time blasts:
```bash
# Use a CSV with columns: phone, name, property_address
python sms_blast.py --input leads.csv --template templates/seller_followup.txt
```

For drip sequences:
```bash
python sms_drip.py --input leads.csv --sequence sequences/7_day_seller.txt
```

## Example Prompts

### Example 1: Single Blast Campaign

**User:** "Launch an SMS campaign to my motivated seller leads about the cash buyer webinar this Thursday."

**Skill Execution:**
1. Verify TCPA consent status
2. Create message template:
   ```
   Hi [Name], [Your Name] from [Company]. We're hosting a free webinar this Thursday at 7 PM showing how to sell your home for cash in 7 days. Interested? Reply YES for the link. Reply STOP to opt out.
   ```
3. Set up blast for 6 PM today (before 9 PM compliance window)
4. Configure opt-out handling
5. Provide delivery tracking dashboard

### Example 2: Drip Sequence

**User:** "Set up a 5-day SMS drip sequence for new cash buyer leads."

**Skill Execution:**
```
Day 1 (Immediate): Welcome + value proposition
"Hi [Name], welcome to [Company]'s VIP Cash Buyer list! You will get exclusive wholesale deals before they hit the market. Questions? Reply here. Reply STOP to opt out."

Day 2: Proof/social proof
"Hi [Name], last week our buyers closed on 3 properties at 75% of ARV. Want first dibs on this week's deals? Watch for our inventory drop tomorrow. Reply STOP to opt out."

Day 4: Deal announcement
"NEW DEAL: 3/2 in [Area] at $180K (ARV $280K). Photos and numbers: [link]. First come, first served. Interested? Reply YES. Reply STOP to opt out."

Day 7: Re-engagement
"Hi [Name], haven't heard from you. Are you still actively buying in [Market]? Reply YES to stay on the list or STOP to opt out."
```

### Example 3: Appointment Setting Campaign

**User:** "Create an SMS sequence to set appointments with probate leads."

**Skill Execution:**
```
Day 1: Soft introduction
"Hi [Name], this is [Your Name] with [Company]. I specialize in helping families navigate property decisions during transitions. No pressure, just here if you need guidance. Reply STOP to opt out."

Day 3: Value add
"Hi [Name], I put together a free guide: '5 Options for Selling an Inherited Property.' No strings attached. Want me to email it? Reply EMAIL. Reply STOP to opt out."

Day 7: Direct ask
"Hi [Name], I'd love to learn more about your property and see if I can help. Can we chat for 10 minutes this week? What day works best? Reply STOP to opt out."
```

## Message Templates

### Template: Seller Follow-Up
```
Hi [Name], [Your Name] with [Company] following up on your property at [Address]. I have a few quick questions about your timeline. Do you have 2 minutes? Reply STOP to opt out.
```

### Template: Deal Blast - Cash Buyers
```
🔥 NEW WHOLESALE DEAL: [Property Type] in [Area] - [Price] (ARV [ARV]). [Bedrooms]bd/[Bathrooms]ba, [SquareFeet]sqft. Photos: [Link]. Interested? Reply YES. Reply STOP to opt out.
```

### Template: Warm Lead Nurture
```
Hi [Name], just thinking about your property situation. No rush at all, but when you are ready to explore options, I'm here. - [Your Name], [Company]. Reply STOP to opt out.
```

## Helper Scripts

### sms_blast.py
```python
#!/usr/bin/env python3
"""
Bulk SMS sender with TCPA compliance checks
Usage: python sms_blast.py --input leads.csv --template message.txt
"""

import csv
import os
import sys
import argparse
from twilio.rest import Client
from datetime import datetime

def send_sms(to_number, message_body, from_number, client):
    """Send single SMS via Twilio"""
    try:
        message = client.messages.create(
            body=message_body,
            from_=from_number,
            to=to_number
        )
        return message.sid
    except Exception as e:
        print(f"Error sending to {to_number}: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description='Bulk SMS sender')
    parser.add_argument('--input', required=True, help='CSV file with phone numbers')
    parser.add_argument('--template', required=True, help='Message template file')
    parser.add_argument('--dry-run', action='store_true', help='Preview without sending')
    args = parser.parse_args()

    # Load Twilio credentials
    account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
    auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
    from_number = os.environ.get('TWILIO_PHONE_NUMBER')

    if not all([account_sid, auth_token, from_number]):
        print("Error: Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, and TWILIO_PHONE_NUMBER")
        sys.exit(1)

    client = Client(account_sid, auth_token)

    # Load message template
    with open(args.template, 'r') as f:
        template = f.read()

    # Load and send
    with open(args.input, 'r') as f:
        reader = csv.D