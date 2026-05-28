---
name: twitter
description: Scrape and research Twitter/X profiles, tweets, and hashtags using the Scrape Creators API. Use when Jake wants to research a person, pull recent tweets from an account, search hashtags, or analyze what competitors are posting. No Twitter API key needed.
---

# Twitter/X Research Skill

## Auth
- API Key: `m2mY6o4cLgWM3lryNm9KXlQt8SD2`
- Base URL: `https://api.scrapecreators.com`
- Header: `x-api-key: m2mY6o4cLgWM3lryNm9KXlQt8SD2`

## Key Endpoints

### Get profile info
```
GET /v1/twitter/profile?handle=elonmusk
```

### Get recent tweets from a user
```
GET /v1/twitter/user/tweets?handle=elonmusk&limit=20
```

### Search tweets by keyword/hashtag
```
GET /v1/twitter/search?query=real+estate+AI&limit=20
```

### Get a single tweet
```
GET /v1/twitter/tweet?url=https://twitter.com/user/status/123456
```

## How to use

Always use `exec` with curl. Example:

```bash
curl -s "https://api.scrapecreators.com/v1/twitter/user/tweets?handle=TARGET_HANDLE&limit=20" \
  -H "x-api-key: m2mY6o4cLgWM3lryNm9KXlQt8SD2" | python3 -m json.tool
```

## Use cases
- Research a prospect before an AI audit call → pull their recent tweets for context
- Track what RE influencers are posting
- Search hashtags like #realestateinvesting for content ideas
- Pull competitor tweets to understand their positioning

## Limits
- Keep requests small (limit=20-50) to stay within free tier
- Don't loop/batch — one request at a time for research
