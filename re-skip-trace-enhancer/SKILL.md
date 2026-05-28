# Skill: Skip Trace Enhancer (#10)

## Description
Guides investors through skip tracing property owners to find accurate contact information (phone numbers, emails, mailing addresses). Covers both manual lookup methods and paid skip trace services, teaches confidence scoring to filter bad numbers, and provides cross-reference verification techniques to identify the most likely good contact before calling.

## Trigger Phrases
- "skip trace this owner"
- "find contact info for this property owner"
- "who owns this property"
- "skip trace"
- "verify this phone number"
- "find the owner of [address]"
- "bad numbers from my list"

## Inputs
- **Property address** — Address to look up owner
- **Owner name** — Known owner name to trace
- **CSV list** — Batch of addresses or owners to skip trace
- **Phone numbers to verify** — List of existing numbers to cross-check

## Outputs
1. **Owner Contact Package** — Name, verified phone(s), email, mailing address
2. **Confidence Score** — Reliability rating for each phone number (1–10)
3. **Bad Number Filter** — Identified disconnected/wrong numbers removed
4. **Skip Trace Source Comparison** — Best services for your budget
5. **Batch Processing Guide** — How to skip trace 100+ leads efficiently

---

## What is Skip Tracing?

Skip tracing is finding current contact information for a property owner using their name and/or property address as the starting point. In real estate investing, you use it to:
- Find phone numbers for cold calling motivated sellers
- Verify mailing addresses before sending direct mail
- Locate out-of-state or absentee owners
- Track down probate/estate contacts
- Verify who actually owns a distressed property

---

## Skip Trace Services (Ranked by Quality/Value)

### Tier 1: Bulk Batch Services (Best for Lists)
| Service | Cost | Notes |
|---------|------|-------|
| **BatchSkipTracing** | ~$0.18/record | Industry standard, 3 numbers + email |
| **Skip Genie** | ~$0.15/record | Good hit rate, integrates with many CRMs |
| **REISkip** | ~$0.12/record | Budget option, decent hit rate |
| **IDI (Data)** | Custom pricing | Institutional-grade, very accurate |

### Tier 2: Integrated Platforms
| Service | Cost | Notes |
|---------|------|-------|
| **PropStream** (built-in) | Included with subscription | Convenient, hits are moderate quality |
| **BatchLeads** | Bundled in subscription | Good for D4D lists |
| **DealMachine** | Bundled in subscription | Best for mobile D4D workflows |

### Tier 3: Manual Lookup (Free)
- **Whitepages.com** — Good for finding current addresses
- **TruthFinder / BeenVerified** — Consumer services, limited but useful
- **FastPeopleSearch / SpyFly** — Free aggregators, hit or miss
- **LinkedIn** — For business owners / commercial properties
- **Social media search** (Facebook, Instagram) — Often finds direct contact or family
- **Google** — "[Full Name] [City State]" often reveals obituaries, news, social profiles

---

## Step-by-Step: Manual Skip Trace Workflow

For individual high-priority properties:

### Step 1: Start with County Records
```
Source: County Assessor / Property Records
Find: Owner name + mailing address
URL: [County].gov → Property Search → [Address]
```

### Step 2: Search Name + Location
```
Google: "[Owner First Last]" "[City, State]"
Google: "[Owner First Last]" site:facebook.com
Google: "[Owner First Last]" "[Property Zip Code]"
```

### Step 3: Check Whitepages
```
whitepages.com → People Search → [Owner Name] → [State]
Look for: Current address match, phone numbers listed
```

### Step 4: Social Media Cross-Reference
```
Facebook Search: "[Owner Name]" + filter by city
LinkedIn: Search name, look for local connections
Instagram: Search by name (if unique enough)
```

### Step 5: Relative/Neighbor Contact
If owner can't be found directly:
```
Use: Neighbors list from county records (same street)
Or: Search for family members with same last name in same area
Note in CRM: "Via family contact" 
```

---

## Step-by-Step: Batch Skip Trace Workflow

For lists of 10–10,000+ records:

### Step 1: Prepare Upload CSV
Required columns:
```
first_name | last_name | property_address | property_city | property_state | property_zip | mailing_address (if known)
```

### Step 2: Upload to Service
- BatchSkipTracing: batchskiptracing.com → Upload CSV → Match to columns → Process
- Results returned in 15 min – 2 hours depending on volume

### Step 3: Download Results and Score
Output will include:
- Phone 1, Phone 2, Phone 3 (with line type: mobile/landline/VOIP)
- Email addresses
- Relative contacts
- Current mailing address

---

## Confidence Scoring

Rate each phone number 1–10 before calling:

| Factor | Score Boost |
|--------|------------|
| Mobile line type | +3 |
| Matches owner current address | +2 |
| Multiple sources confirm same number | +3 |
| Recently active (within 90 days) | +2 |
| Landline | +1 |
| VOIP / Google Voice | 0 |
| Listed as disconnected by carrier | -5 |
| Multiple DNC complaints | -2 |
| No match to owner name | -3 |

**Calling Priority:**
- Score 7–10: Call first
- Score 4–6: Call second wave
- Score 1–3: Mail only, don't cold call

---

## Bad Number Filter

Before dialing your list, apply these filters:

### Automatic Discard
- Line status: Disconnected
- Type: Fax line
- Owner name mismatch > 50% (completely different name)
- VOIP with no email match

### DNC Compliance Check
Always run against:
- National Do Not Call Registry (donotcall.gov)
- State-specific DNC lists
- Your internal opt-out list

For batch: Use **DNC.com** or **BatchDialer** built-in DNC scrubbing.

---

## Cross-Reference Verification Workflow

When you have multiple phone numbers from a batch skip trace:

```
VERIFICATION SEQUENCE:
1. Run numbers through TrueCaller or Whitepages reverse lookup
2. Check if name matches owner name (within reason — maiden names, etc.)
3. Check if area code matches property state/region
4. If VOIP: search email in social media to verify identity
5. Score each number 1–10 using confidence matrix above
6. Sort columns: phone_1_score, phone_2_score, phone_3_score
7. Create calling list ordered by highest combined score
```

---

## Example Prompts

**Single property:**
> "Skip trace the owner of 1234 Oak Street, Lubbock TX 79401"

**Guidance on services:**
> "What's the best skip trace service for 500 records?"

**Cleaning a list:**
> "I have 200 numbers from BatchSkipTracing. Help me filter the bad ones."

**Verification check:**
> "How do I verify if a phone number is still good before calling?"

**Manual lookup help:**
> "Owner name is John Smith in Amarillo TX — walk me through finding his number"

---

## Outreach Sequence After Skip Tracing

Once you have a verified number:

**Day 1:** Cold call with Motivated Seller Script (Skill #39)
**Day 3:** SMS if no answer (Skill #42 — SMS Templates)
**Day 7:** Second call attempt + voicemail (Skill #43 — Voicemail Scripts)
**Day 14:** Direct mail (Skill #8 — Tax Delinquency outreach or custom)
**Day 30+:** Follow-up sequence (Skill #40 — Follow-Up Sequences)

---

## Integration Notes

### GHL CRM Update After Skip Trace
```
PATCH https://rest.gohighlevel.com/v1/contacts/[contactId]
Authorization: Bearer [GHL_API_KEY]
{
  "phone": "[best_phone]",
  "email": "[email_if_found]",
  "customField": {
    "skip_trace_date": "[date]",
    "phone_confidence": "[score]",
    "phone_2": "[second_phone]",
    "phone_source": "[service_used]"
  },
  "tags": ["skip-traced", "ready-to-call"]
}
```

### Combine with Other Skills
- **Investor Data Stack (#9)** — Stack your lists before skip tracing to prioritize who to trace first
- **Tax Delinquency Finder (#8)** — High-value targets to skip trace
- **Driving for Dollars (#7)** — Add D4D addresses, skip trace the hard-to-find owners
- **Motivated Seller Script (#39)** — Use after skip tracing to make the call
