# Have a Voice Conversation With Your AI Agent

## Overview

This skill walks you through setting up voice conversations with your OpenClaw agent — from scratch, no experience needed. By the end, you'll be able to **speak out loud to your agent and hear it talk back**, just like a phone call.

There are two parts to this:
1. **Text-to-Speech (TTS)** — makes your agent reply with audio (its voice)
2. **Talk Mode** — lets you speak to your agent with your microphone and have a live back-and-forth conversation

You can set up just TTS (agent talks, you type), or go all the way to Talk Mode (you both talk).

## When to Use

Use this skill when a user wants to:
- Have a spoken conversation with their AI agent
- Make their agent reply with voice audio
- Set up Talk Mode for hands-free, back-and-forth voice chat
- Set up speech for the first time
- Switch to a different voice
- Fix voice not working

---

# Part 1: Make Your Agent Talk (Text-to-Speech)

This part gives your agent a voice. After this, when you send a message, the agent replies with audio.

---

## Step 1: Pick Your Voice Service

**Ask the user:** "How would you like to get your agent talking? Pick one:"

| Option | What it means | Cost |
|--------|--------------|------|
| **"Just make it work"** | Uses Edge TTS — a free voice service from Microsoft. No account or key needed. Good quality neural voices. | Free |
| **"I want premium voices (OpenAI)"** | Uses OpenAI's text-to-speech. Requires an OpenAI account and API key. Great quality with several personality options. | ~$0.015 per 1,000 characters |
| **"I want the best voices (ElevenLabs)"** | Uses ElevenLabs for ultra-realistic, highly customizable voices. Requires an ElevenLabs account and API key. | Varies by plan (free tier available) |

> **Recommendation for beginners:** Start with **"Just make it work"** (Edge TTS). It sounds great, costs nothing, and you can upgrade later.

> **Planning to use Talk Mode (Part 2)?** Talk Mode requires ElevenLabs. If you want the full voice conversation experience, pick ElevenLabs now and you'll be ready for both parts.

---

## Step 2: Set It Up

Follow the path that matches what the user picked.

---

### Path A: "Just make it work" (Edge TTS)

No accounts, no keys, no cost.

**Ask the user:** "Want me to set this up for you, or would you rather do it yourself?"

**"Let OpenClaw do it for me"**

Add this to the user's `openclaw.json` config file for them:

```json
{
  "messages": {
    "tts": {
      "auto": "always",
      "provider": "edge",
      "edge": {
        "enabled": true,
        "voice": "en-US-MichelleNeural",
        "lang": "en-US"
      }
    }
  }
}
```

Done. The agent will now reply with voice audio on every message.

**"I'll do it myself"**

Tell the user:

1. Open your `openclaw.json` file (usually at `~/.openclaw/openclaw.json`)
2. Find or create the `messages` section
3. Paste this inside it:
```json
"tts": {
  "auto": "always",
  "provider": "edge",
  "edge": {
    "enabled": true,
    "voice": "en-US-MichelleNeural",
    "lang": "en-US"
  }
}
```
4. Save the file

---

### Path B: Premium Voices (OpenAI)

**Ask the user:** "Do you already have an OpenAI API key?"

- **"Yes"** — move on
- **"No"** — walk them through it:
  1. Go to https://platform.openai.com/api-keys
  2. Sign in or create an account
  3. Click "Create new secret key"
  4. Copy the key (it starts with `sk-`)

**Ask the user:** "Want me to set this up for you, or would you rather do it yourself?"

**"Let OpenClaw do it for me"**

1. Ask for their API key
2. Set the environment variable for them:
```bash
export OPENAI_API_KEY="sk-paste-their-key-here"
```
3. Add this to their `openclaw.json`:
```json
{
  "messages": {
    "tts": {
      "auto": "always",
      "provider": "openai",
      "openai": {
        "model": "gpt-4o-mini-tts",
        "voice": "alloy"
      }
    }
  }
}
```

**"I'll do it myself"**

Tell the user:

1. Open your terminal and run this (replace with your real key):
```bash
export OPENAI_API_KEY="sk-your-key-here"
```
2. Open `openclaw.json`
3. Add this to the `messages` section:
```json
"tts": {
  "auto": "always",
  "provider": "openai",
  "openai": {
    "model": "gpt-4o-mini-tts",
    "voice": "alloy"
  }
}
```
4. Save the file

---

### Path C: Best Voices (ElevenLabs)

**Ask the user:** "Do you already have an ElevenLabs API key?"

- **"Yes"** — move on
- **"No"** — walk them through it:
  1. Go to https://elevenlabs.io
  2. Sign up for a free or paid account
  3. Click on your profile icon (bottom-left) → "Profile + API key"
  4. Copy your API key

**Ask the user:** "Want me to set this up for you, or would you rather do it yourself?"

**"Let OpenClaw do it for me"**

1. Ask for their API key
2. Set the environment variable for them:
```bash
export ELEVENLABS_API_KEY="their-key-here"
```
3. Add this to their `openclaw.json`:
```json
{
  "messages": {
    "tts": {
      "auto": "always",
      "provider": "elevenlabs",
      "elevenlabs": {
        "modelId": "eleven_multilingual_v2",
        "languageCode": "en",
        "voiceSettings": {
          "stability": 0.5,
          "similarityBoost": 0.75,
          "speed": 1.0
        }
      }
    }
  }
}
```
4. If the user has a specific voice ID from ElevenLabs, add `"voiceId": "their_voice_id"` inside the `elevenlabs` block. If not, ElevenLabs will use its default voice.

**"I'll do it myself"**

Tell the user:

1. Open your terminal and run this (replace with your real key):
```bash
export ELEVENLABS_API_KEY="your-key-here"
```
2. Open `openclaw.json`
3. Add this to the `messages` section:
```json
"tts": {
  "auto": "always",
  "provider": "elevenlabs",
  "elevenlabs": {
    "modelId": "eleven_multilingual_v2",
    "languageCode": "en",
    "voiceSettings": {
      "stability": 0.5,
      "similarityBoost": 0.75,
      "speed": 1.0
    }
  }
}
```
4. Save the file

---

## Step 3: Pick When Your Agent Should Talk

**Ask the user:** "When should your agent reply with voice?"

| Option | What happens | Best for |
|--------|-------------|----------|
| **"Always"** | Every reply comes back as audio | Full voice conversations |
| **"Only when I send a voice note first"** | Agent only talks back when you talk first | Mixed text + voice chats |
| **"I'll decide each time"** | You tag specific messages to get audio | Maximum control |

**"Let OpenClaw do it for me"** — set the matching value in their config:

- "Always" → `"auto": "always"`
- "Only when I send voice" → `"auto": "inbound"`
- "I'll decide" → `"auto": "tagged"`

This goes in the `messages.tts` section of `openclaw.json` (already set to `"always"` in the configs above — just change it if they pick something different).

They can also switch anytime in chat:
- `/tts always` — voice on for everything
- `/tts inbound` — voice only after voice notes
- `/tts off` — turn voice off
- `/tts on` — turn voice back on

> **Discord users:** Type `/voice` instead of `/tts` (Discord has its own built-in `/tts` command).

---

## Step 4: Test Your Agent's Voice

**Ask the user:** "Want me to test it, or do you want to try yourself?"

**"Let OpenClaw do it for me"**

Run this for them:
```
/tts audio Hello! Your agent can now speak.
```
If audio comes back, it's working.

**"I'll do it myself"**

Tell the user:

1. Type this in your chat:
```
/tts status
```
This shows whether voice is on and which service is being used.

2. Try a test:
```
/tts audio Hello! Testing my voice setup.
```
If you hear audio, you're good.

3. Send a normal message. If you set it to "always," the reply should come back with audio.

---

## Step 5 (Optional): Pick a Different Voice

Only if the user wants to change how their agent sounds.

**Ask:** "Happy with the default voice, or want to pick a different one?"

### OpenAI voices:

| Voice | Sounds like |
|-------|------------|
| `alloy` | Neutral, balanced (default) |
| `echo` | Male, warm |
| `fable` | British, expressive |
| `onyx` | Deep, authoritative |
| `nova` | Female, friendly |
| `shimmer` | Female, soft |

**"Let OpenClaw do it for me"** — ask which they like, update `"voice"` in config.

**"I'll do it myself"** — change `"voice": "alloy"` to their pick in `openclaw.json`.

### Edge TTS voices:

| Voice | Sounds like |
|-------|------------|
| `en-US-MichelleNeural` | Female, friendly (default) |
| `en-US-GuyNeural` | Male, casual |
| `en-US-JennyNeural` | Female, professional |
| `en-US-AriaNeural` | Female, warm |
| `en-GB-SoniaNeural` | Female, British |
| `en-AU-NatashaNeural` | Female, Australian |

**"Let OpenClaw do it for me"** — ask which they like, update `"voice"` in the `edge` section.

**"I'll do it myself"** — change `"voice": "en-US-MichelleNeural"` to their pick.

### ElevenLabs voices:

ElevenLabs has a huge voice library. Browse at https://elevenlabs.io/voice-library and copy the voice ID.

**"Let OpenClaw do it for me"** — ask for voice ID, add `"voiceId"` in the `elevenlabs` section.

**"I'll do it myself"** — add `"voiceId": "your-voice-id"` inside the `elevenlabs` block.

---

## Step 6 (Optional): Add a Backup Voice

If using OpenAI or ElevenLabs, recommend adding Edge TTS as a free backup.

**Ask:** "Want a free backup voice in case your main one has trouble?"

**"Let OpenClaw do it for me"** — add this alongside their existing provider config inside `messages.tts`:

```json
"edge": {
  "enabled": true,
  "voice": "en-US-MichelleNeural",
  "lang": "en-US"
}
```

OpenClaw automatically falls back if the primary provider fails.

**"No thanks"** — skip. Can always add later.

---

# Part 2: Talk to Your Agent With Your Voice (Talk Mode)

This is the full experience — you speak out loud, your agent listens, thinks, and speaks back. Like a phone call with your AI.

**Important:** Talk Mode requires **ElevenLabs** and is currently available on **macOS**. It uses your microphone and speakers for a continuous voice loop.

---

## Step 7: Check Requirements

Before starting, confirm the user has:

1. **macOS** (Talk Mode runs as a macOS overlay)
2. **An ElevenLabs API key** (Talk Mode uses ElevenLabs for streaming voice)
3. **Microphone and speaker access** on their Mac

**If they already set up ElevenLabs in Part 1** — great, they're almost done.

**If they chose Edge TTS or OpenAI in Part 1** — they'll need an ElevenLabs key for Talk Mode. Walk them through getting one:
  1. Go to https://elevenlabs.io
  2. Sign up (free tier works)
  3. Click profile icon (bottom-left) → "Profile + API key"
  4. Copy the API key

---

## Step 8: Set Up Talk Mode

**Ask the user:** "Want me to set up Talk Mode for you, or would you rather do it yourself?"

**"Let OpenClaw do it for me"**

1. If they don't have `ELEVENLABS_API_KEY` set yet:
```bash
export ELEVENLABS_API_KEY="their-key-here"
```

2. Add the `talk` section to their `openclaw.json`:
```json
{
  "talk": {
    "voiceId": "elevenlabs_voice_id",
    "modelId": "eleven_v3",
    "interruptOnSpeech": true
  }
}
```

3. If the user doesn't have a specific voice ID, leave out `"voiceId"` — OpenClaw will use the first available voice on their ElevenLabs account:
```json
{
  "talk": {
    "modelId": "eleven_v3",
    "interruptOnSpeech": true
  }
}
```

**"I'll do it myself"**

Tell the user:

1. Make sure your ElevenLabs API key is set. Open terminal and run:
```bash
export ELEVENLABS_API_KEY="your-key-here"
```
2. Open `openclaw.json`
3. Add this section (at the top level, not inside `messages`):
```json
"talk": {
  "modelId": "eleven_v3",
  "interruptOnSpeech": true
}
```
4. Save the file
5. If you have a specific ElevenLabs voice ID you like, add `"voiceId": "your-voice-id"` inside the `talk` block

---

## Step 9: Grant Permissions

Talk Mode needs two permissions on your Mac. The first time you use it, macOS will ask for them.

**Ask the user:** "Want me to walk you through the permissions, or are you comfortable clicking Allow when the popups appear?"

**"Walk me through it"**

Tell the user:

1. When you turn on Talk Mode, macOS will pop up asking for **Microphone** access — click **Allow**
2. It may also ask for **Speech Recognition** — click **Allow**
3. If you accidentally clicked "Don't Allow," you can fix it:
   - Open **System Settings** → **Privacy & Security** → **Microphone**
   - Find OpenClaw in the list and turn it on
   - Do the same for **Speech Recognition** if needed

**"I'll handle it"** — just let them know the popups will appear and to click Allow.

---

## Step 10: Start Talking

**Ask the user:** "Ready to try it? Want me to walk you through your first conversation?"

**"Let OpenClaw do it for me"**

1. Open Talk Mode from the **menu bar** — look for the **Talk** toggle
2. The user will see a small overlay on their screen with a cloud icon
3. Explain what the overlay means:
   - **Cloud pulsing** = Listening (agent is waiting for you to speak)
   - **Sinking animation** = Thinking (agent is processing what you said)
   - **Radiating rings** = Speaking (agent is talking back to you)
4. Tell them to just start talking. After a short pause, the agent will process what they said and respond out loud.

**"I'll figure it out"**

Tell the user:

1. Click the **Talk** toggle in your menu bar
2. A small overlay will appear on screen
3. Just start talking — the agent is listening
4. When you pause, it sends what you said, thinks about it, and speaks the response
5. To stop the agent mid-sentence, just start talking — it will stop and listen to you instead
6. Click the **cloud** icon to stop the agent from speaking
7. Click the **X** to exit Talk Mode

---

## Step 11: Adjust the Experience (Optional)

Once Talk Mode is working, the user might want to tweak it.

### Interrupt behavior

By default, if you start talking while the agent is speaking, it stops and listens to you. Some people prefer to let the agent finish.

**Ask:** "Do you want the agent to stop talking when you start speaking, or should it finish its thought first?"

- **"Stop when I talk"** (default) → `"interruptOnSpeech": true`
- **"Let it finish"** → `"interruptOnSpeech": false`

**"Let OpenClaw do it for me"** — update the value in their `talk` config.

### Pick a voice for Talk Mode

Talk Mode can use a different voice than TTS replies.

**Ask:** "Want to use the same voice for Talk Mode, or pick a different one?"

If different, browse https://elevenlabs.io/voice-library and set the `voiceId` in the `talk` section.

### Speed and style (optional, advanced)

If the user wants finer control, these can be set in the `talk` config or via voice directives:

| Setting | What it does | Range |
|---------|-------------|-------|
| `speed` | How fast the agent talks | 0.5 (slow) to 2.0 (fast) |
| `stability` | Higher = consistent tone, lower = more expressive | 0.0, 0.5, or 1.0 for eleven_v3 |

---

# You're Done

At this point, the user has a fully working voice conversation with their AI agent:

- **Part 1 only:** The agent talks back with audio when you send text messages
- **Part 1 + Part 2:** You speak, the agent listens, thinks, and speaks back — hands-free

---

## Quick Commands Cheat Sheet

Give this to the user when done:

| Type this | What it does |
|-----------|-------------|
| `/tts on` | Turn on voice replies |
| `/tts off` | Turn off voice replies |
| `/tts status` | Check voice settings |
| `/tts audio Say anything` | One-off voice reply |
| `/tts provider openai` | Switch to OpenAI voice |
| `/tts provider elevenlabs` | Switch to ElevenLabs voice |
| `/tts provider edge` | Switch to free Edge voice |
| **Talk** (menu bar) | Start/stop live voice conversation |

---

## Troubleshooting

| What's wrong | What to try |
|-------------|-------------|
| Agent replies with text but no audio | Type `/tts status` — make sure it's set to `always`, not `off` |
| "API key" error | Check your key is set. In terminal: `echo $OPENAI_API_KEY` or `echo $ELEVENLABS_API_KEY` |
| Edge TTS not responding | It's free but not guaranteed. Wait a moment or switch to OpenAI/ElevenLabs |
| Voice sounds wrong | Check which voice is set in config. See Step 5 to change it |
| Audio works in test but not normal replies | Make sure `"auto"` is `"always"` in config |
| Long replies get skipped | Agent skips audio on very long messages. Add `"maxTextLength": 4000` in the `tts` config |
| Talk Mode: no overlay appearing | Check that Talk is toggled on in the menu bar |
| Talk Mode: agent can't hear me | Grant Microphone permission: System Settings → Privacy & Security → Microphone |
| Talk Mode: agent not responding | Check your ElevenLabs API key is set (`echo $ELEVENLABS_API_KEY` in terminal) |
| Talk Mode: agent won't stop talking | Click the cloud icon on the overlay, or just start speaking (if interrupt is on) |
| Telegram not showing voice bubble | OpenAI/ElevenLabs auto-send the right format. Edge TTS may need an Opus format |

---

**Category**: Voice & Audio
