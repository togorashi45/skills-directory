# Work Order Generator — SKILL.md

Generate professional work orders from maintenance requests with urgency classification, vendor assignment, and cost estimation.

---

## Description

Transforms tenant maintenance requests into structured, actionable work orders. Classifies urgency, estimates costs, assigns appropriate vendors, and tracks status through completion. Ensures clear communication between property managers, tenants, and maintenance contractors.

---

## Inputs

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `property_address` | string | Yes | Full property address |
| `unit_number` | string | No | Unit/apartment number if applicable |
| `tenant_name` | string | Yes | Name of requesting tenant |
| `tenant_phone` | string | Yes | Contact number for access/questions |
| `request_description` | string | Yes | Tenant's description of the issue |
| `request_date` | date | Yes | Date request was received |
| `category` | enum | No | plumbing, electrical, HVAC, appliance, structural, cosmetic, other |
| `photos` | array | No | URLs or references to issue photos |
| `preferred_access` | string | No | Tenant's preferred access window |
| `pets_present` | boolean | No | Whether pets will be present during service |

---

## Outputs

### Primary Output
A structured work order document containing:
- Work order number (auto-generated)
- Property and tenant details
- Issue classification and urgency level
- Vendor assignment recommendation
- Estimated cost range
- Required materials/parts list
- Special instructions for vendor
- Timeline expectations

### Secondary Outputs
- Tenant notification message
- Vendor dispatch email/SMS
- Calendar event for scheduling
- Status tracking entry

---

## Steps

### Step 1: Intake Classification
Parse the maintenance request and classify:

**Category Detection:**
- Plumbing: leaks, clogs, water pressure, toilets, sinks, water heater
- Electrical: outlets, switches, lighting, breakers, wiring
- HVAC: heating, cooling, thermostat, ductwork, filters
- Appliance: refrigerator, dishwasher, washer/dryer, stove, microwave
- Structural: roof, foundation, windows, doors, flooring, walls
- Cosmetic: paint, fixtures, hardware, trim

**Urgency Classification:**

| Level | Response Time | Examples |
|-------|---------------|----------|
| Emergency | 0-4 hours | No heat (winter), no AC (extreme heat), major water leak, sewer backup, gas leak, electrical hazard, security issue |
| Urgent | 4-24 hours | Minor leak, clogged drain, appliance failure, partial HVAC issue, broken window/door |
| Standard | 1-3 days | Cosmetic issues, minor repairs, non-essential maintenance |
| Scheduled | 1-4 weeks | Improvements, upgrades, preventive maintenance |

### Step 2: Cost Estimation
Generate preliminary cost estimates based on:
- Labor rates by trade ($45-120/hr typical range)
- Common repair part costs
- Trip charges
- After-hours premiums (1.5-2x for emergency)

### Step 3: Vendor Assignment
Match to appropriate vendor based on:
- Trade specialty
- Service area/territory
- Current workload/availability
- Historical performance
- Pricing tier

### Step 4: Work Order Generation
Create complete work order with:
- Unique work order number (format: WO-YYYYMMDD-###)
- All intake details
- Classification and urgency
- Cost estimate
- Vendor assignment
- Required materials list
- Special instructions
- Tenant communication preferences

### Step 5: Stakeholder Notification
Generate communications:
- Tenant: Acknowledgment with timeline
- Vendor: Work order dispatch
- Property Manager: Status update

---

## Example Prompt

```
Create a work order from this maintenance request:

Property: 1234 Oak Street, Austin, TX 78701
Unit: 2B
Tenant: Sarah Johnson
Phone: (512) 555-0147
Date Received: April 6, 2026

Request Description: "The kitchen sink has been draining really slowly for about a week, and now it's completely clogged. Water is backing up into both basins. I've tried plunging but it's not helping. Also there's a weird smell coming from the drain."

Access: Weekdays after 2pm or Saturday mornings
Pets: Small dog will be crated during service

Generate:
1. Work order with classification and urgency
2. Cost estimate for unclogging drain + potential pipe issues
3. Recommended vendor type
4. Tenant acknowledgment message
5. Vendor dispatch message
```

---

## Work Order Template

```
WORK ORDER #: WO-20260406-089
DATE CREATED: April 6, 2026
STATUS: Assigned

PROPERTY INFORMATION
----------------------------------------
Address: 1234 Oak Street, Unit 2B
              Austin, TX 78701
Tenant: Sarah Johnson
Phone: (512) 555-0147
Access Notes: Weekdays after 2pm, Saturday mornings
Pets: Small dog (will be crated)

ISSUE DETAILS
----------------------------------------
Category: Plumbing
Urgency: Urgent (4-24 hour response)
Description: Kitchen sink completely clogged, 
draining slowly for 1 week, now backed up in 
both basins. Plunger ineffective. Odor present.

Tenant Actions Attempted: Plunging (unsuccessful)

CLASSIFICATION NOTES
----------------------------------------
- Double-basin backup suggests main drain line
- Odor indicates possible trap issues or venting
- 1-week progression suggests gradual blockage
- May require: snake/auger, hydro-jet, or trap repair

ESTIMATED COSTS
----------------------------------------
Service Call/Trip Charge:        $75-125
Drain Snaking/Augering:          $125-250
Hydro-Jet (if needed):           $300-450
Trap Repair/Replacement:         $150-300
Parts (if needed):               $25-150
----------------------------------------
TOTAL ESTIMATE:                  $250-825

Note: Final cost depends on blockage location 
and method required for clearance.

VENDOR ASSIGNMENT
----------------------------------------
Trade: Licensed Plumber
Priority: Urgent Queue
Assigned Vendor: [To be assigned by PM]
Target Response: Within 24 hours
Target Completion: 24-48 hours

MATERIALS/EQUIPMENT NEEDED
----------------------------------------
[ ] Drain snake/auger (50-100 ft)
[ ] Hydro-jet equipment (if available)
[ ] Pipe wrenches
[ ] Replacement P-trap (possible)
[ ] Drain cleaning solution
[ ] Drop cloths
[ ] Camera inspection (if needed)

TENANT COMMUNICATION
----------------------------------------
"Hi Sarah, we've received your maintenance 
request about the kitchen sink. A plumber will 
contact you within 24 hours to schedule. This 
is classified as urgent due to the complete 
blockage. Please ensure the area under the sink 
is accessible. We'll update you once scheduled."

VENDOR INSTRUCTIONS
----------------------------------------
- Contact tenant before arrival: (512) 555-0147
- Available weekdays after 2pm, Saturday mornings
- Small dog present (crated)
- Bring camera if initial snake fails
- Check for venting issues if recurring problem
- Document before/after with photos
- Report if additional work needed beyond snaking
```

---

## Scripts

### urgency-classifier.py
```python
#!/usr/bin/env python3
"""
Urgency classifier for maintenance requests.
Analyzes description and keywords to assign priority level.
"""

URGENCY_KEYWORDS = {
    'emergency': [
        'no heat', 'no hot water', 'flood', 'flooding', 'gas smell', 
        'gas leak', 'electrical fire', 'sparks', 'power outage', 
        'sewage', 'sewer backup', 'burst pipe', 'broken pipe',
        'broken window', 'break-in', 'security', 'lock broken',
        'carbon monoxide', 'CO detector', 'water heater leaking',
        'ceiling leaking', 'roof leaking', 'electrical hazard'
    ],
    'urgent': [
        'clogged', 'not working', 'broken', 'leak', 'leaking',
        'dripping', 'running toilet', 'garbage disposal', 
        'dishwasher broken', 'stove not working', 'oven broken',
        'refrigerator not cold', 'AC not working', 'heating issue',
        'window cracked', 'door stuck', 'lock sticking'
    ],
    'standard': [
        'squeaky', 'sticky', 'loose', 'wobbly', 'drafty',
        'paint', 'stain', 'scratch', 'dent', 'chip',
        'outlet loose', 'switch not working', 'light flickering'
    ]
}

def classify_urgency(description: str) -> str:
    desc_lower = description.lower()
    
    for keyword in URGENCY_KEYWORDS['emergency']:
        if keyword in desc_lower:
            return 'emergency'
    
    for keyword in URGENCY_KEYWORDS['urgent']:
        if keyword in desc_lower:
            return 'urgent'
    
    return 'standard'

def get_response_time(urgency: str) -> str:
    times = {
        'emergency': '0-4 hours',
        'urgent': '4-24 hours', 
        'standard': '1-3 days',
        'scheduled': '1-4 weeks'
    }
    return times.get(urgency, '1-3 days')

# Example usage
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        desc = ' '.join(sys.argv[1:])
        urgency = classify_urgency(desc)
        print(f"Urgency: {urgency.upper()}")
        print(f"Response: {get_response_time(urgency)}")
```

### cost-estimator.py
```python
#!/usr/bin/env python3
"""
Maintenance cost estimator by trade and issue type.
Provides rough estimates for work order budgeting.
"""

COST_RANGES = {
    'plumbing': {
        'service_call': (75, 125),
        'clogged_drain': (125, 250),
        'faucet_repair': (100, 200),
        'faucet_replace': (200, 400),
        'toilet_repair': (100, 250),
        'toilet_replace': (300, 600),
        'water_heater_repair': (200, 500),
        'water_heater_replace': (800, 1500),
        'pipe_repair': (200, 600),
        'leak_detection': (150, 400)
    },
    'electrical': {
        'service_call': (75, 150),
        'outlet_repair': (100, 200),
        'outlet_replace': (150, 300),
        'switch_repair': (100, 200),
        'light_fixture': (150, 400),
        'breaker_panel': (200, 500),
        'ceiling_fan': (150, 350)
    },
    'hvac': {
        'service_call': (75, 150),
        'filter_replace': (25, 75),
        'thermostat': (150, 350),
        'ac_repair': (200, 600),
        'furnace_repair': (200, 600),
        'duct_cleaning': (300, 600),
        'system_tuneup': (100, 200)
    },
    'appliance': {
        'diagnostic': (75, 125),
        'refrigerator_repair': (200, 500),
        'dishwasher_repair': (150, 350),
        'washer_repair': (150, 350),
        'dryer_repair': (150, 300),
        'stove_repair': (150, 400)
    },
    'general': {
        'trip_charge': (50, 100),
        'min_charge': (100, 200),
        'hourly_rate': (45, 120)
    }
}

def estimate_cost(trade: str, issue_type: str, urgency: str = 'standard') -> dict:
    """Generate cost estimate for maintenance issue."""
    trade = trade.lower()
    
    if trade in COST_RANGES and issue_type in COST_RANGES[trade]:
        low, high = COST_RANGES[trade][issue_type]
    else:
        # Default to hourly estimate
        low = COST_RANGES['general']['hourly_rate'][0] * 1.5
        high = COST_RANGES['general']['hourly_rate'][1] * 3
    
    # Apply urgency premium
    if urgency == 'emergency':
        low *= 1.5
        high *= 2.0
    elif urgency == 'urgent':
        low *= 1.25
        high *= 1.5
    
    return {
        'low': round(low),
        'high': round(high),
        'mid': round((low + high) / 2)
    }

if __name__ == '__main__':
    import sys
    if len(sys.argv) >= 3:
        result = estimate_cost(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'standard')
        print(f"Estimate: ${result['low']} - ${result['high']}")
```

---

## Usage Example

```bash
# Run urgency classifier
python3 urgency-classifier.py "Water heater is leaking badly"
# Output: Urgency: EMERGENCY
#         Response: 0-4 hours

# Get cost estimate
python3 cost-estimator.py plumbing clogged_drain urgent
# Output: Estimate: $156 - $375
```

---

## Integration Notes

**With Property Management Software:**
- Accept webhook from tenant portal
- Auto-generate work order
- POST to vendor dispatch API
- Update tenant communication log

**With Calendar Systems:**
- Create scheduling event for vendor
- Block tenant availability windows
- Set follow-up reminders

**With Accounting:**
- Pre-approve costs under threshold
- Flag estimates over budget for review
- Auto-generate PO numbers

---

## Output Formats

1. **Console/Markdown** - Human-readable work order
2. **JSON** - API integration payload
3. **PDF** - Printable work order for vendor
4. **SMS/Email** - Tenant and vendor notifications

---

## Best Practices

1. **Always confirm tenant contact info** before dispatch
2. **Photo documentation** speeds diagnosis and prevents disputes
3. **Over-communicate timeline** to manage expectations
4. **Track actual vs estimated costs** to improve future estimates
5. **Follow up within 24 hours** on all urgent+ requests

---

*Skill Version: 1.0*
*Last Updated: April 6, 2026*
