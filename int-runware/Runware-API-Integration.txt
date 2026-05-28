---
name: runware
description: "Generate images using Runware API with access to thousands of models from CivitAI. Supports text-to-image, image-to-image, inpainting, ControlNet, LoRA, and advanced features."
---

# Runware Image Generation

Direct integration with Runware API for high-quality, fast image generation.

**API Key:** Set in environment as `RUNWARE_API_KEY` (already configured)

---

## Why Runware?

- **Access to ANY model from CivitAI** via AIR (Artificial Intelligence Resource) system
- Fast generation (~20 seconds for high quality)
- Advanced features: ControlNet, LoRA, IP-Adapters, Embeddings, Refiners
- Text-to-image, image-to-image, inpainting, outpainting
- Multiple output formats (URL, base64, dataURI)

---

## Quick Start Examples

### Basic Text-to-Image

```bash
curl -X POST https://api.runware.ai/v1 \
  -H "Authorization: Bearer $RUNWARE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '[{
    "taskType": "imageInference",
    "taskUUID": "'$(uuidgen)'",
    "outputType": "URL",
    "outputFormat": "PNG",
    "positivePrompt": "professional product photography of wireless headphones, studio lighting, dark background, ultra detailed",
    "height": 1024,
    "width": 1024,
    "model": "runware:101@1",
    "numberResults": 1
  }]'
```

### Using CivitAI Models

Find any model on CivitAI, copy its AIR identifier (e.g., `civitai:139562@297320`), use it as the model parameter.

**Model Explorer:** https://runware.ai/models

---

## Core Parameters

### Required

| Parameter | Type | Description |
|-----------|------|-------------|
| `taskType` | string | Always "imageInference" |
| `taskUUID` | string | Unique UUID v4 for this request |
| `positivePrompt` | string | What you want to generate |
| `model` | string | AIR identifier (e.g., `runware:101@1` or `civitai:139562@297320`) |
| `height` | number | Image height in pixels |
| `width` | number | Image width in pixels |

### Optional (Common)

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `outputType` | string | "URL" | "URL", "base64Data", or "dataURI" |
| `outputFormat` | string | "PNG" | "PNG", "JPG", or "WEBP" |
| `outputQuality` | number | 95 | 1-100, compression quality |
| `numberResults` | number | 1 | How many images to generate |
| `negativePrompt` | string | "" | What to avoid in the image |
| `steps` | number | 30 | Inference steps (more = better quality, slower) |
| `CFGScale` | number | 7.5 | Prompt adherence (1-20, higher = stricter) |
| `seed` | number | random | For reproducible results |

---

## Recommended Models

### Fast & High Quality (Runware Native)

| Model ID | Best For | Speed |
|----------|----------|-------|
| `runware:100@1` | General purpose, photorealistic | ⚡ Fastest |
| `runware:101@1` | SD 1.5 base, versatile | ⚡ Fast |
| `runware:102@1` | SDXL base, high quality | 🔥 Medium |

### CivitAI Popular Models

Browse at: https://runware.ai/models or https://civitai.com

Copy the AIR identifier from the model page.

---

## Advanced Features

### ControlNet (Structure Control)

```json
{
  "controlNet": [{
    "model": "runware:25@1",
    "guideImage": "uuid-of-uploaded-image",
    "weight": 0.8,
    "startStep": 0,
    "endStep": 10,
    "controlMode": "balanced"
  }]
}
```

**Common ControlNet Models:**
- `runware:25@1` - Canny (edge detection)
- `runware:26@1` - Tile (upscaling)
- `runware:27@1` - Depth
- `runware:28@1` - Blur
- `runware:29@1` - Pose
- `runware:30@1` - Gray to color
- `runware:31@1` - Low quality to high quality

### LoRA (Style Control)

```json
{
  "lora": [{
    "model": "civitai:652699@993999",
    "weight": 0.95
  }]
}
```

Find LoRA models on CivitAI, copy AIR identifier.

### Image-to-Image

```json
{
  "seedImage": "uuid-of-uploaded-image",
  "strength": 0.7
}
```

`strength` = how much to change (0.0 = no change, 1.0 = total change)

### Inpainting (Edit Parts of Image)

```json
{
  "seedImage": "uuid-of-base-image",
  "maskImage": "uuid-of-mask-image",
  "strength": 0.8
}
```

### Refiners (Two-Pass Generation)

```json
{
  "refiner": {
    "model": "civitai:101055@128080",
    "startStep": 30
  }
}
```

---

## Workflow Integration

### From `ai-image-generation` Skill

When generating images, use Runware by default:

```javascript
const response = await fetch('https://api.runware.ai/v1', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${process.env.RUNWARE_API_KEY}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify([{
    taskType: "imageInference",
    taskUUID: crypto.randomUUID(),
    outputType: "URL",
    outputFormat: "PNG",
    positivePrompt: constructedPrompt,
    height: aspectRatioHeight,
    width: aspectRatioWidth,
    model: "runware:100@1",  // Fast high-quality default
    numberResults: 1
  }])
});

const data = await response.json();
const imageUrl = data[0]?.imageURL;
```

### Model Selection Logic

```
IF user requests specific style (photorealistic, anime, etc.):
    Search CivitAI or Runware Model Explorer
    Use AIR identifier

ELIF speed is critical (quick draft):
    Use runware:100@1

ELIF maximum quality needed:
    Use runware:102@1 (SDXL)

ELSE:
    Use runware:101@1 (balanced)
```

---

## Response Format

```json
[
  {
    "taskType": "imageInference",
    "taskUUID": "a770f077-f413-47de-9dac-be0b26a35da6",
    "imageURL": "https://im.runware.ai/image/uuid/file.png",
    "imageUUID": "c64351d5-4c59-42f7-95e1-eace013eddab",
    "cost": 0.003
  }
]
```

---

## Error Handling

Common errors:

| Error Code | Cause | Solution |
|------------|-------|----------|
| `invalidPayloadFormat` | Not sending array | Wrap request in `[]` |
| `invalidModel` | Model doesn't exist | Check AIR identifier |
| `invalidDimensions` | Height/width out of range | Use multiples of 64, max 2048 |
| `insufficientCredits` | Out of API credits | Check Runware dashboard |

---

## Tips & Best Practices

### Prompt Construction

Use the formulas from `ai-image-generation` skill:
```
[SUBJECT] + [SETTING] + [STYLE] + [LIGHTING] + [QUALITY BOOSTERS]
```

Example:
```
Professional product photography of wireless headphones on dark charcoal gradient, 
studio lighting, single dramatic spotlight from upper left, 
ultra-detailed, commercial quality, negative space on right
```

### Quality Boosters

Add these to prompts for better results:
- "ultra-detailed"
- "professional quality"
- "8k resolution"
- "sharp focus"
- "award-winning"
- "cinematic quality"

### Negative Prompts

Always include for photorealistic images:
```
"blurry, low quality, distorted, ugly, watermark, text, signature, artifacts"
```

### Aspect Ratios

Common sizes (all dimensions must be multiples of 64):

| Ratio | Dimensions | Use Case |
|-------|------------|----------|
| 1:1 | 1024×1024 | Square (Instagram, thumbnails) |
| 16:9 | 1280×720 | Landscape (presentations, YouTube) |
| 9:16 | 720×1280 | Portrait (Stories, TikTok) |
| 4:5 | 1024×1280 | Portrait tall (Instagram feed) |
| 21:9 | 2560×1080 | Ultra-wide (hero banners) |

---

## Cost Estimation

Runware charges per generation. Typical costs:
- Text-to-image (1024×1024): ~$0.002-0.005
- Image-to-image: ~$0.003-0.006
- Advanced features (ControlNet, LoRA): Add ~20-30%

Check your balance: https://runware.ai/dashboard

---

## API Reference

**Endpoint:** `https://api.runware.ai/v1`  
**Method:** POST  
**Auth:** Bearer token in `Authorization` header  
**Docs:** https://runware.ai/docs/image-inference/api-reference  
**Model Explorer:** https://runware.ai/models  
**CivitAI (models):** https://civitai.com

---

## Example: Full Workflow

```bash
#!/bin/bash
# Generate presentation slide image with Runware

PROMPT="Abstract visualization of AI agents collaborating, connected nodes with flowing data streams, futuristic tech aesthetic, glowing connections, deep blue gradient background, cinematic quality, ultra-detailed, 16:9 aspect ratio"

RESPONSE=$(curl -s -X POST https://api.runware.ai/v1 \
  -H "Authorization: Bearer $RUNWARE_API_KEY" \
  -H "Content-Type: application/json" \
  -d "[{
    \"taskType\": \"imageInference\",
    \"taskUUID\": \"$(uuidgen)\",
    \"outputType\": \"URL\",
    \"outputFormat\": \"PNG\",
    \"positivePrompt\": \"$PROMPT\",
    \"negativePrompt\": \"blurry, low quality, text, watermark\",
    \"height\": 720,
    \"width\": 1280,
    \"model\": \"runware:100@1\",
    \"steps\": 30,
    \"CFGScale\": 7.5,
    \"numberResults\": 1
  }]")

echo "$RESPONSE" | jq -r '.[0].imageURL'
```

---

## Integration with OpenClaw Skills

Update `ai-image-generation/SKILL.md` to reference this skill:

```markdown
## Model Selection (Updated to use Runware)

Use Runware API (see `runware` skill) as the primary image generation backend.

Default model: `runware:100@1` (fast, high quality)
For maximum quality: `runware:102@1` (SDXL)
For specific styles: Search CivitAI and use AIR identifier
```

---

**Notes:**
- API key already configured in environment
- All requests must be arrays (wrap in `[]`)
- Use UUID v4 for taskUUID
- Response includes cost and imageUUID for reference
- Store imageUUID if you need to use the image in later requests (e.g., for image-to-image, ControlNet)
