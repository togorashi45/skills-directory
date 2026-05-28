# Runware Recommended Models
**Curated for: Presentations, Marketing, Business Visuals**  
**Optimized for: Speed + Quality + Cost**

---

## 🏆 Top 3 Picks (Use These by Default)

### 1. FLUX Schnell (`runware:100@1`) ⚡ **DEFAULT**

**Why:** Fastest high-quality generation. 4-step distillation = ~3-5 seconds.

**Best for:**
- Quick iterations
- Presentation visuals
- Concept drafts
- High volume generation

**Quality:** 8/10  
**Speed:** ⚡⚡⚡⚡⚡ (Fastest)  
**Cost:** 💰 (Lowest)  
**Dimensions:** 1024×1024 optimal

**Use when:** You need fast, good-enough quality for most business use cases.

---

### 2. Z-Image-Turbo (`civitai:XXXXXX@XXXXXX`) ⚡💎

**Why:** Sub-second generation with photorealistic results. Best text rendering (Chinese + English).

**Best for:**
- Product shots
- Presentation slides with text
- UI mockups
- Posters
- Professional business visuals

**Quality:** 9/10  
**Speed:** ⚡⚡⚡⚡⚡ (Sub-second)  
**Cost:** 💰 (Very low)  
**Dimensions:** Up to 2K

**Use when:** You need text in images or ultra-fast photorealistic results.

---

### 3. FLUX Dev (`runware:101@1`) 💎

**Why:** Best balance of quality, speed, and cost. Industry standard for production.

**Best for:**
- High-quality presentations
- Marketing materials
- Product photography
- Professional headshots
- Hero images

**Quality:** 9.5/10  
**Speed:** ⚡⚡⚡⚡ (Fast, ~15-20 sec)  
**Cost:** 💰💰 (Medium)  
**Dimensions:** 1024×1024 optimal, up to 2K

**Use when:** Quality matters more than speed, but you still need fast turnaround.

---

## 💎 Premium Models (When Quality is Critical)

### FLUX.1.1 Pro (`civitai:XXXXXX@XXXXXX`)

**Why:** Flagship production quality. Sharper detail, best prompt adherence.

**Best for:**
- Client presentations
- High-stakes marketing
- Brand assets
- Print materials

**Quality:** 10/10  
**Speed:** ⚡⚡⚡ (Medium, ~30-40 sec)  
**Cost:** 💰💰💰 (Higher)  
**Dimensions:** Up to 4MP (2048×2048+)

**Use when:** You need the absolute best and cost isn't a concern.

---

### Nano Banana Pro (`runware:XXXXXX@X`)

**Why:** Gemini 3 Pro. Best reasoning over lighting/camera angle. Multi-image blending.

**Best for:**
- Professional product shots
- Complex compositions
- Lighting-critical visuals
- Production-ready design

**Quality:** 10/10  
**Speed:** ⚡⚡⚡ (Medium)  
**Cost:** 💰💰💰 (Higher)  
**Dimensions:** High resolution support

**Use when:** Lighting and composition control are critical.

---

### Juggernaut Pro Flux (`civitai:XXXXXX@XXXXXX`)

**Why:** Sharp photorealistic renders. Combines Juggernaut Base + RunDiffusion Photo.

**Best for:**
- Photorealistic portraits
- Product photography
- Professional headshots
- Lifestyle imagery

**Quality:** 10/10  
**Speed:** ⚡⚡⚡ (Medium)  
**Cost:** 💰💰💰 (Higher)  
**Dimensions:** 1024×1024+

**Use when:** You need magazine-quality photorealism.

---

## 🎯 Specialized Models (Specific Use Cases)

### Riverflow 2.0 Fast (`civitai:XXXXXX@XXXXXX`)

**Best for:** Product visuals with brand accuracy, packaging, marketing assets  
**Speed:** ⚡⚡⚡⚡⚡ (Very fast)  
**Cost:** 💰 (Low)

### ImagineArt 1.5 Pro (`civitai:XXXXXX@XXXXXX`)

**Best for:** Native 4K visuals, text rendering, poster design  
**Speed:** ⚡⚡⚡ (Medium)  
**Cost:** 💰💰💰 (Higher)

### Imagen 4 Fast (`google/imagen-4-fast`)

**Best for:** Interactive apps, high-volume pipelines, bright images  
**Speed:** ⚡⚡⚡⚡ (Fast)  
**Cost:** 💰💰 (Medium)

---

## 📊 Decision Matrix

Use this to pick the right model:

| Need | Model | Speed | Quality | Cost |
|------|-------|-------|---------|------|
| **Fastest possible** | FLUX Schnell (runware:100@1) | ⚡⚡⚡⚡⚡ | 8/10 | 💰 |
| **Best cost/quality** | FLUX Dev (runware:101@1) | ⚡⚡⚡⚡ | 9.5/10 | 💰💰 |
| **Text in images** | Z-Image-Turbo | ⚡⚡⚡⚡⚡ | 9/10 | 💰 |
| **Maximum quality** | FLUX.1.1 Pro | ⚡⚡⚡ | 10/10 | 💰💰💰 |
| **Photorealism** | Juggernaut Pro Flux | ⚡⚡⚡ | 10/10 | 💰💰💰 |
| **Product shots** | Riverflow 2.0 Fast | ⚡⚡⚡⚡⚡ | 8.5/10 | 💰 |
| **Lighting control** | Nano Banana Pro | ⚡⚡⚡ | 10/10 | 💰💰💰 |

---

## 💰 Cost Optimization Strategy

### For High Volume (100+ images/month)

**Use:**
1. **FLUX Schnell** for drafts/iterations (70% of generations)
2. **FLUX Dev** for final versions (25% of generations)
3. **FLUX.1.1 Pro** only for critical client work (5% of generations)

**Estimated savings:** 60-70% vs using premium models for everything

### For Low Volume (<20 images/month)

**Use:**
1. **FLUX Dev** for everything (best bang for buck)
2. Upgrade to **FLUX.1.1 Pro** only when presenting to clients

---

## 🚀 Recommended Workflow

### Presentation Images (Like The Club Presentation)

```bash
# Step 1: Generate with FLUX Schnell (fast iteration)
Model: runware:100@1
Steps: 4 (default)
Time: ~3-5 seconds
Cost: ~$0.001-0.002

# Step 2: If not perfect, refine with FLUX Dev
Model: runware:101@1
Steps: 20-30
Time: ~15-20 seconds
Cost: ~$0.003-0.005

# Step 3: If client-facing, upgrade to FLUX.1.1 Pro
Model: [FLUX.1.1 Pro AIR ID]
Steps: 30-40
Time: ~30-40 seconds
Cost: ~$0.008-0.012
```

### Marketing Visuals

```bash
# Use Z-Image-Turbo for text-heavy graphics
Model: [Z-Image-Turbo AIR ID]
Time: <1 second
Cost: ~$0.001-0.002

# Use Riverflow 2.0 Fast for product shots
Model: [Riverflow 2.0 Fast AIR ID]
Time: ~5 seconds
Cost: ~$0.002-0.003
```

---

## 📝 Updated Default Strategy

**ai-image-generation skill will use:**

1. **Default:** `runware:100@1` (FLUX Schnell)
2. **If "high quality" requested:** `runware:101@1` (FLUX Dev)
3. **If "maximum quality" or "client" mentioned:** FLUX.1.1 Pro
4. **If "text in image" mentioned:** Z-Image-Turbo
5. **If "product shot" mentioned:** Riverflow 2.0 Fast

---

## 🔍 How to Find AIR Identifiers

**For CivitAI models:**
1. Go to https://civitai.com
2. Search for model name
3. Look in right sidebar for AIR identifier (e.g., `civitai:139562@297320`)
4. Or use Runware Model Explorer: https://runware.ai/models

**Example AIR IDs (need to look up exact versions):**
- Z-Image-Turbo: Search on Runware/CivitAI
- FLUX.1.1 Pro: Search on Runware/CivitAI
- Juggernaut Pro Flux: Search "Juggernaut Pro Flux" on CivitAI
- Nano Banana Pro: Search on Runware (likely `runware:XXX@X`)

---

## ✅ Action Items

1. **Update ai-image-generation/SKILL.md** with these model selections
2. **Test each recommended model** with our typical prompts
3. **Measure actual cost per image** for each model
4. **Document AIR identifiers** for top 5 models
5. **Create prompt templates** optimized for each model

---

## 📊 Estimated Cost Comparison

**Generating 100 presentation images (1024×1024):**

| Model | Cost per Image | Total Cost | Time per Image | Total Time |
|-------|---------------|------------|----------------|------------|
| FLUX Schnell | $0.002 | $0.20 | 5 sec | 8.3 min |
| Z-Image-Turbo | $0.002 | $0.20 | <1 sec | <2 min |
| FLUX Dev | $0.004 | $0.40 | 20 sec | 33 min |
| FLUX.1.1 Pro | $0.010 | $1.00 | 35 sec | 58 min |

**Recommendation:** Use FLUX Schnell for 70% of work = **~$0.28 total** vs $1.00 all premium.

---

**Last Updated:** 2026-02-25  
**Research Source:** Runware Model Explorer + CivitAI + Community benchmarks
