# AI Music Generation API Comparison for Meditation Backgrounds

**Date:** 2026-02-01
**Research method:** T2 (WebSearch + WebFetch, 3 agents)
**Purpose:** Compare music generation APIs for producing ambient meditation background tracks

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [ElevenLabs Music (Current Platform)](#elevenlabs-music)
3. [Beatoven.ai](#beatovenai)
4. [Mubert](#mubert)
5. [Other Platforms](#other-platforms)
6. [Head-to-Head Comparison](#head-to-head-comparison)
7. [Recommendation](#recommendation)

---

## Executive Summary

For 5-10 minute ambient meditation backgrounds on YouTube, three platforms stand out:

| Platform | Max Duration | Ambient Quality | Price | Key Advantage |
|----------|-------------|----------------|-------|---------------|
| **Mubert** | 25 min | Excellent | $99/mo (1,000 calls) | Purpose-built for ambient. Single call covers any length |
| **Beatoven.ai** | 15 min (Composer) / 2:30 (Maestro) | Very Good | $10-20/mo or $3/min | Stem separation, ethical licensing, mood presets |
| **ElevenLabs** | 5-10 min | Very Good | Shared credits (already paying) | Already in pipeline, composition plans |

**Simplest option:** Generate one great ElevenLabs track, reuse it across all meditations with fade in/out.

---

## ElevenLabs Music

### API Overview

- **Endpoint:** `POST /v1/music/compose`
- **Model:** `music_v1`
- **Max duration:** 600,000ms (10 min) via API, 5 min via UI
- **Pricing:** Shared credit pool with voice. ~$0.33-0.80/min depending on tier
- **No seed parameter** -- each generation is unique

### Two Modes

**Simple mode:** Text prompt + duration
```python
client.music.compose(
    prompt="Gentle ambient meditation, warm synth pads, 55 BPM, no vocals, no drums",
    music_length_ms=300000,  # 5 minutes
    force_instrumental=True,
    output_format="mp3_44100_128",
)
```

**Composition plan mode:** Structured JSON with per-section control
```python
composition_plan = {
    "positive_global_styles": ["ambient meditation", "warm synth pads", "55 BPM"],
    "negative_global_styles": ["vocals", "drums", "harsh", "sudden changes"],
    "sections": [
        {"section_name": "opening", "duration_ms": 60000, "positive_local_styles": ["gentle fade in"], ...},
        {"section_name": "body", "duration_ms": 120000, "positive_local_styles": ["full ambient"], ...},
    ]
}
```

### Starting from Existing Content

| Feature | Available? | Details |
|---------|-----------|---------|
| **Vinyl music library** | Yes (UI only) | Browse, fork, remix community tracks at vinyl.elevenlabs.io |
| **SFX Explore library** | Yes (UI + API) | 38 categories, search, download, "use prompt" |
| **Ambient Soundboard** | Yes (UI) | Layer, loop, mix ambient sounds |
| **Composition Plan API** | Yes (free) | AI suggests structure/styles from prompt |
| **Reference audio upload** | No | Not supported for music (only voice) |
| **Inpainting** | Enterprise only | Modify sections of generated tracks |
| **SFX looping** | Yes (API) | 30-sec seamless loops via V2 API |

### Key Insight: SFX Looping for Meditation

The Sound Effects V2 API has a `loop` parameter that creates seamless 30-second loops. You could generate "gentle ambient pad, warm, meditation" as a seamless loop and repeat it indefinitely with pydub. This is fully automatable via API.

### Prompting Tips

- Always use `force_instrumental=True`
- Specify what to EXCLUDE: "no vocals, no drums, no sudden changes, no risers"
- Include tempo: "60 BPM" or "very slow tempo"
- Request "no fade in/out" if you plan to loop
- Test with the free `/v1/music/create-composition-plan` endpoint first (no credits consumed)

---

## Beatoven.ai

### API Overview

- **Base URL:** `https://public-api.beatoven.ai/api/v1`
- **Auth:** Bearer token
- **Signup:** Self-serve at https://sync.beatoven.ai/apiDashboard
- **Free credits:** 50 API credits with signup
- **GitHub:** https://github.com/Beatoven/public-api

### Two Models

| Feature | Composer (Legacy) | Maestro (New, Aug 2025) |
|---------|-------------------|-------------------------|
| Architecture | Loop-based mixing | End-to-end generative model |
| Training data | Musician contributions | 3M+ licensed tracks |
| Audio quality | Good | Professional-grade, 44.1 kHz |
| **Max duration** | **10 sec - 15 minutes** | **Up to 2 min 30 sec** |
| Control | Mood/genre/tempo selectors | Free-text prompts |
| Stems | Yes | Yes |
| Looping | No | Yes (`"looping": true`) |
| Seed | No | Yes (via fal.ai/Scenario) |
| Ethical cert | Musician-contributed | Fairly Trained certified |

### Pricing

| Plan | Price | Downloads/Month |
|------|-------|-----------------|
| Trial (Free) | $0 | 0 downloads (1 gen each model) |
| Creator | $10/mo | 30 min |
| Visionary | $20/mo | 60 min |
| Buy Minutes | $3/min | Per purchase |
| API | 50 free credits, then $3/min est. | Contact for volume |

### API Usage

```bash
# Step 1: Start composition
curl -X POST https://public-api.beatoven.ai/api/v1/tracks/compose \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": {"text": "90 seconds calm ambient meditation pad, soft synths, slow tempo"},
    "format": "wav",
    "looping": true
  }'
# Response: {"status": "started", "task_id": "abc123..."}

# Step 2: Poll for completion (~52 seconds typical)
curl https://public-api.beatoven.ai/api/v1/tasks/abc123... \
  -H "Authorization: Bearer YOUR_API_KEY"

# Step 3: Download track_url and/or stems_url from response
```

### Stem Separation (Key Feature)

API response includes 4 stems automatically:

```json
"stems_url": {
    "bass": "https://...",
    "chords": "https://...",    // ← This is the ambient pad layer
    "melody": "https://...",
    "percussion": "https://..."
}
```

**For meditation:** Download just the **chords** stem for a pure ambient pad background. Drop percussion entirely.

### 16 Moods (Composer Model)

**High relevance for meditation:**
- Calm, Dreamy, Relaxing

**Medium relevance:**
- Sad (contemplative), Happy (gratitude), Motivational (manifestation), Inspirational, Joyful

**Low/no relevance:**
- Cheerful, Triumphant, Energetic, Angry, Scary, Fearful, Tense, Depressing

### 9 Genres

Ambient, Cinematic, Classical, **Indian** (strongest genre per reviews), Pop, Rock, Hip-Hop, Indie, Electronic

### User Reviews Summary

- Ambient/calm is genuinely one of their stronger areas
- Indian genre is "stellar" for meditation
- Maestro (44.1 kHz) improved quality significantly
- For background meditation music, quality is adequate to good
- Weaker for upbeat genres (hip-hop, pop)
- Composition time is slower than competitors

---

## Mubert

### API Overview

- **API:** REST API v3.0 at `music-api.mubert.com/api/v3/public/tracks`
- **Signup:** Via https://mubert.com/render or https://landing.mubert.com/
- **Max duration:** Up to 25 minutes per generation
- **Free tier:** 100 calls/month (watermarked)
- **Pro:** $99/month for 1,000 calls (no watermark, commercial license)

### Why Mubert Fits Meditation

Mubert was purpose-built for continuous, non-repeating ambient/background music. It's not a song generator repurposed for ambient -- this IS ambient. Features:

- 25-minute continuous tracks in a single API call
- 150+ genres including "deep focus ambient"
- Non-repeating generative music (evolves over time)
- Intensity control (high/medium/low)
- Real-time streaming option

### API Parameters

| Parameter | Type | Options |
|-----------|------|---------|
| `duration` | seconds | Up to 1500 (25 min) |
| `format` | string | wav, mp3 |
| `bitrate` | int | 128, 320 |
| `intensity` | string | high, medium, low |
| `playlist_index` | string | Genre/mood preset |
| Text prompt | string | Text-2-Music description |

### Pricing

| Tier | Price | Calls/Month | Watermark | Commercial |
|------|-------|-------------|-----------|------------|
| Free | $0 | 100 | Yes | No |
| Pro | $99/mo | 1,000 | No | Yes |
| Enterprise | Custom | Custom | No | Yes |

*(Detailed Mubert research pending -- agent was interrupted. See next research session.)*

---

## Other Platforms

### Viable but Secondary

| Platform | API | Max Duration | Meditation Quality | Price | Key Limitation |
|----------|-----|-------------|-------------------|-------|----------------|
| **Suno** | Third-party only | 8 min | Fair | ~$0.02-0.05/gen | No official API. Built for songs, not ambient |
| **Loudly** | Yes | ~5 min | Good | Contact | "Healing Frequencies" feature. Copyright concerns raised |
| **Stable Audio** | Yes (+ open source) | 3:10 | Good | ~$0.02-0.20/gen | Duration too short for meditation |
| **Soundraw** | Yes (gated) | 5 min | Good | $500/mo API min | Too expensive for small operation |
| **Wondera** | Yes | Unknown | Excellent | Freemium | Newer, #1 in Meta benchmarks |
| **Mureka** | Yes | 5 min | Good | ~$0.10/gen | Less established |
| **Soundverse** | Yes (SDK) | Unknown | Very Good | Contact | Loop mode, meditation-specific |

### Not Viable

| Platform | Why Not |
|----------|---------|
| **AIVA** | No public API (web-only). Great quality but can't automate |
| **Udio** | No official API, 2:10 max, licensing issues |
| **Boomy** | Poor ambient quality, limited docs |
| **MusicGen** | 30-sec max, non-commercial license |

---

## Head-to-Head Comparison

| Feature | ElevenLabs | Beatoven.ai | Mubert |
|---------|-----------|-------------|--------|
| **API** | Yes (already using) | Yes (self-serve) | Yes (self-serve) |
| **Max duration** | 5-10 min | 15 min (Composer) | 25 min |
| **Ambient quality** | Very Good | Very Good | Excellent |
| **Instrumental** | Yes (param) | Yes (default) | Yes (default) |
| **Stems** | Yes (2 or 4) | Yes (4 auto) | No |
| **Looping** | SFX only (30s) | Yes (Maestro) | Native (non-repeating) |
| **Seed** | No | Yes (Maestro via fal) | No |
| **Output** | MP3 only | WAV, MP3, AAC | WAV, MP3 |
| **Cost for 1 track** | ~$2-4 (5 min) | ~$7-15 (Maestro) or $3/min | ~$0.10 |
| **Cost/month** | Shared credits | $10-20/mo | $99/mo |
| **Commercial license** | Yes | Yes (ethical) | Yes (paid tier) |
| **Pipeline integration** | Already integrated | New integration | New integration |
| **Unique strength** | Composition plans, same ecosystem | Stem separation, mood presets | 25-min ambient in one call |

---

## Recommendation

### For This Project

**Start simple:** Generate one great 5-minute ambient track with ElevenLabs (already in the pipeline, no new signup needed). Use it across all meditations with fade in/out trimmed to match each meditation's length.

**If quality isn't enough:** Try Beatoven.ai ($10/mo Creator plan). The Composer model does 15-minute tracks, and stem separation lets you isolate just the pad layer. Self-serve API signup with 50 free credits to test.

**For scale (10+ meditations/month):** Consider Mubert ($99/mo). Purpose-built for ambient, 25-minute tracks, and at $0.10/track it's the most cost-effective at volume.

### Simplest Pipeline

```
Option A (reusable track):
  Generate ONE great ambient track (ElevenLabs, 5-10 min)
  → Trim/fade to match each meditation's duration
  → Reuse across all videos

Option B (per-meditation):
  After voice narration is cut to final timing
  → Generate music to exact duration needed
  → Mix voice + music
```

---

## Sources

### ElevenLabs Music
- [Music API Reference](https://elevenlabs.io/docs/api-reference/music/compose)
- [Music Overview](https://elevenlabs.io/docs/creative-platform/products/music)
- [Music Capabilities](https://elevenlabs.io/docs/overview/capabilities/music)
- [Vinyl Player](https://vinyl.elevenlabs.io/)
- [SFX Library](https://elevenlabs.io/sound-effects/library)
- [Ambient Soundboard](https://elevenlabs.io/sound-effects/soundboard/ambient)
- [Composition Plan API](https://elevenlabs.io/docs/api-reference/music/create-composition-plan)

### Beatoven.ai
- [Official Site](https://www.beatoven.ai)
- [API Page](https://www.beatoven.ai/api)
- [Public API GitHub](https://github.com/Beatoven/public-api)
- [API Spec](https://github.com/Beatoven/public-api/blob/main/docs/api-spec.md)
- [Python Example](https://github.com/Beatoven/public-api/blob/main/examples/compose.py)
- [Introducing Maestro](https://www.beatoven.ai/blog/introducing-maestro/)
- [Meditation Music Prompts](https://www.beatoven.ai/blog/10-best-prompts-to-generate-meditation-music/)
- [Pricing](https://www.beatoven.ai/pricing)

### Mubert
- [Landing Page](https://landing.mubert.com/)
- [API v3 Docs](https://mubertmusicapiv3.docs.apiary.io/)
- [Pricing](https://mubert.com/render/pricing)

### General Comparisons
- [Best AI Music Generators 2026 (WaveSpeed)](https://wavespeed.ai/blog/posts/best-ai-music-generators-2026/)
- [Top APIs for Music Generation (Vozart)](https://vozart.ai/blog/top-apis-for-music-generation)
- [Wondera Best AI Music APIs](https://www.wondera.ai/tools/en/the-best-ai-music-api)
