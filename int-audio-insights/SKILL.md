---
name: audio-insights
description: "Analyze spoken content from recordings with Whisper and produce targeted outputs for three core use cases: (1) sales call transcription + analysis, (2) voice note transcription, and (3) YouTube transcript-to-chapters. Use when users ask to transcribe audio/video, extract objections or action items from calls, convert voice notes to clean text, or generate timestamped YouTube chapter markers and summaries."
---

# Audio Insights

## Overview
Use this skill to turn audio/video into useful deliverables, not just transcripts. It provides a guided workflow for sales calls, voice notes, and YouTube chapter generation.

## Core Use Cases

1. **Sales Call Analysis + Transcription**
2. **Voice Note Transcription**
3. **YouTube Transcript + Chapter Builder**

## Workflow

1. Run setup verification (first run or environment issues)
2. Gather input files and intended use case
3. Prepare media (extract audio if needed)
4. Transcribe with Whisper
5. Produce use-case-specific outputs
6. Save outputs in a clean, predictable structure

## 1) Setup Verification
When user just installed this skill, guide setup immediately.

- Run `scripts/verify_whisper_env.sh`
- If any check fails, use `references/setup-commands.md`
- Re-run verification after fixes

Requirements:
- Python 3.9+
- ffmpeg
- openai-whisper CLI

## 2) Gather Inputs
Collect:
- Input file(s) path
- Use case (`sales-call`, `voice-note`, `youtube-chapters`)
- Language (default `en`)
- Preferred model (`small`, `medium`, `large`)

Default output root:
- `<input_dir>/audio-insights/<basename>/`

## 3) Prepare Media
- If file is video, extract audio with ffmpeg
- Keep source untouched
- Put derived files in output folder

## 4) Transcribe with Whisper
Default command:

```bash
whisper "<input-file>" \
  --model medium \
  --language en \
  --task transcribe \
  --output_format all \
  --output_dir "<output-dir>"
```

Return produced files and exact output path.

## 5) Use-Case Outputs

### A) Sales Call Analysis + Transcription
Produce:
- Full transcript
- Top objections with timestamps
- Buying signals with timestamps
- Competitor mentions
- Risks/blockers
- Next steps with owners
- CRM-ready summary (concise)

Use `references/analysis-templates.md` sales template.

### B) Voice Note Transcription
Produce:
- Clean transcript (remove filler words only when user requests cleanup)
- Key points summary
- Action items checklist
- Optional reformats:
  - email draft
  - meeting note
  - to-do list

### C) YouTube Transcript + Chapter Builder
Produce:
- Full transcript
- Timestamped chapter list suitable for YouTube description
- Short video summary
- Key moments/highlights list

Chapter rules:
- Start first chapter at `00:00`
- Keep chapter titles short and descriptive
- Prefer 6–15 chapters depending on video length
- Format examples:
  - `00:00 Intro`
  - `02:34 Problem Breakdown`
  - `07:10 Demo`

## 6) Output Files
Save in output folder:

- `transcript.txt`
- `transcript.srt`
- `transcript.vtt`
- `transcript.json`
- `insights.md` (sales or voice-note summary)
- `youtube-chapters.txt` (for youtube use case)
- `action-items.md`

## Resources

### scripts/
- `verify_whisper_env.sh` — checks local setup and prints install hints.

### references/
- `setup-commands.md` — install commands by OS.
- `analysis-templates.md` — templates for sales calls, voice notes, and YouTube chapters.
