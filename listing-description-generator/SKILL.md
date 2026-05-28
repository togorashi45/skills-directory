# Skill: Listing Description Generator

## Description
Generate MLS-ready listing descriptions from property details. Creates compelling, compliant property descriptions that highlight key features while following MLS character limits and fair housing guidelines.

## Inputs
- Property address
- Property type (SFR, condo, townhouse, multi-family, etc.)
- Bed/bath count
- Square footage
- Lot size
- Year built
- Key features (pool, garage, updated kitchen, hardwood floors, etc.)
- Location highlights (school district, proximity to amenities)
- Listing price
- Photos (optional - for context)
- MLS character limit (default: 1500 characters)

## Outputs
- MLS-ready listing description (plain text)
- Short version (500 chars) for limited fields
- Social media version with hashtags
- Feature bullet list for supplemental fields
- SEO meta description (160 chars)

## Steps

### 1. Gather Property Information
- Collect all relevant property details from provided inputs
- Identify 3-5 standout features to emphasize
- Note location advantages and neighborhood highlights

### 2. Draft Opening Hook
- Lead with the property's most compelling attribute
- Use active, engaging language
- Avoid generic phrases like "nice home" or "must see"

### 3. Build Body Content
- Describe key interior features (kitchen, master suite, living spaces)
- Include outdoor/lot features
- Mention recent updates or renovations with dates
- Reference location benefits without steering

### 4. Add Call-to-Action
- Close with urgency language (schedule your showing today)
- Include showing instructions if applicable

### 5. Optimize and Format
- Check character count against MLS limit
- Remove redundant words
- Ensure fair housing compliance (no discriminatory language)
- Convert to proper case and punctuation

## Example Prompt

```
Generate an MLS-ready listing description for:

Property: 1234 Oak Street, Dallas, TX 75201
Type: Single Family
Bed/Bath: 4 bed, 2.5 bath
Sq Ft: 2,450
Lot: 0.25 acres
Year Built: 2005
Price: $485,000

Key Features:
- Completely renovated kitchen (2024)
- Quartz countertops, stainless appliances
- Open concept living/dining
- Primary suite with walk-in closet
- Covered patio with outdoor fireplace
- 2-car garage
- Richardson ISD
- 5 minutes to White Rock Lake

Tone: Professional but warm, emphasizing the move-in ready condition and family-friendly layout.
```

## Example Output

```
Welcome home to this stunning 4-bedroom, 2.5-bathroom residence in the heart of Richardson ISD. Recently updated with a gorgeous chef's kitchen featuring quartz countertops, custom cabinetry, and stainless steel appliances (2024). The open-concept living area flows seamlessly to the dining space, perfect for entertaining. Relax in the spacious primary suite with a generous walk-in closet. Step outside to your private backyard oasis with a covered patio and outdoor fireplace. Two-car garage and quarter-acre lot provide plenty of space. Located just minutes from White Rock Lake and top-rated schools. Move-in ready and waiting for you. Schedule your showing today!

Character count: 687
```

## Compliance Guidelines

### DO Include:
- Factual property features
- Measurable amenities (sq ft, lot size, bed/bath count)
- Recent updates with years
- School district names (factual)
- Proximity to landmarks
- Property condition details

### DO NOT Include:
- Demographic references
- Religious institutions (unless describing the property itself)
- "Family home" or "perfect for children"
- "Quiet neighborhood" (can imply discrimination)
- "Walking distance" (use "near" or "close to" instead)
- "Safe area" or "low crime"

## Character Count Guidelines
- Full MLS description: ~1000-1500 characters
- Short form (some MLS fields): ~500 characters
- Social media teaser: ~280 characters
- Meta description: ~160 characters

## Tools Integration
- Google Docs for template storage
- Grammarly for grammar checking
- Hemingway Editor for readability
- MLS system for final formatting

## Error Handling
- If character limit exceeded: Identify redundant phrases, remove adjectives, shorten sentences
- If insufficient property details: Request missing information before generating
- If description seems generic: Ask for 2-3 unique features to emphasize

## Related Skills
- [Social Media Content Generator](social-media-content-generator/SKILL.md)
- [Video Script Generator](video-script-generator/SKILL.md)
- [SEO Blog Writer](seo-blog-writer/SKILL.md)
