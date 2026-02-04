# ElevenLabs Voice Design v3: Best Practices & Parameter Guide

**Date:** 2026-02-01
**Research method:** T2.5 Hybrid (Perplexity synthesis + WebFetch verification)
**Purpose:** Comprehensive reference for designing and tuning meditation voices with ElevenLabs Voice Design v3

---

## Table of Contents

1. [Voice Description Prompts](#1-voice-description-prompts)
2. [Reference Audio + Prompt Strength](#2-reference-audio--prompt-strength)
3. [Guidance Scale](#3-guidance-scale)
4. [Accent Control & Drift Prevention](#4-accent-control--drift-prevention)
5. [Meditation-Specific Settings](#5-meditation-specific-settings)
6. [Common Mistakes](#6-common-mistakes)
7. [v3 vs v2 Model Comparison](#7-v3-vs-v2-model-comparison)
8. [Loudness, Quality, and Seed Parameters](#8-loudness-quality-and-seed-parameters)
9. [TTS Production Settings](#9-tts-production-settings)
10. [Quick Reference Parameter Table](#10-quick-reference-parameter-table)

---

## 1. Voice Description Prompts

### The Prompt Formula

The voice description prompt is the single most important input for voice design. ElevenLabs recommends describing **age, accent, tone, pacing, and audio quality** in a single, clear sentence.

**Example:** `"Perfect audio quality. Elderly male, thick Scottish accent, slow and reflective, gravelly timbre."`

### Key Principles

- **Be granular and descriptive.** More detail yields more accurate and nuanced results. Include age, gender, tone, accent, pacing, emotion, style, and timbre.
- **Write like you speak.** Short, specific, jargon-free prompts work best. If a word can be cut, cut it.
- **Prompts should be 250+ characters.** Very short prompts cause inconsistent outputs.
- **Include audio quality descriptors.** Add `"perfect audio quality"` or `"studio-quality recording"` for polished output. (Note: can slightly reduce accuracy for very niche voices.)
- **Preview text must match intent.** Mismatched text (calm description + angry script) produces unnatural results. Longer preview text (full sentences/paragraphs) yields more stable, expressive outputs.

### Descriptors That Work Well

| Attribute | Good Descriptors | Avoid |
|-----------|-----------------|-------|
| Accent prominence | "thick" | "strong" (less consistent) |
| Accent type | "thick French accent", "slight Southern drawl" | "foreign", "exotic" (too vague) |
| Age | "in their 40s", "elderly", "young adult" | Vague age references |
| Timbre | "deep", "gravelly", "smooth", "warm", "raspy", "breathy" | Generic descriptors |
| Pacing | "slowly", "deliberately", "conversational pace" | No pacing descriptor |

### Pacing Descriptors (Full List)

"speaking quickly", "conversational pace", "speaking slowly", "deliberate and measured", "drawn out", "hurried cadence", "relaxed", "rhythmic and musical", "erratic with abrupt pauses", "staccato delivery"

### Our Meditation Prompt (v2 Batch)

```
Perfect audio quality. A calm, warm female voice in her early 30s with a
neutral American accent and no regional dialect. Slow, drawn-out delivery
with a contemplative, intimate quality. She speaks with downward inflection
at the end of phrases, letting each word land with weight and presence.
Warm and grounded but not breathy or ethereal. Quiet confidence with a
natural conversational rhythm. Like a thoughtful friend sharing something
meaningful in a quiet room. Studio-quality recording. Slightly lower
register for warmth. Unhurried and spacious.
```
(553 characters)

---

## 2. Reference Audio + Prompt Strength

Reference audio is a **v3-exclusive feature** (`eleven_ttv_v3` only). Provide a base64-encoded audio sample, and `prompt_strength` controls the blend:

| `prompt_strength` | Behavior |
|-------------------|----------|
| **0.0** | Almost no prompt influence -- reference audio dominates |
| **0.1-0.3** | Reference close to target, prompt makes minor tweaks (accent, pacing, quality) |
| **0.3-0.5** | Balanced blend -- good starting point |
| **0.6-0.8** | Reference provides general direction, prompt defines accent/age/pacing |
| **1.0** | Almost no reference influence -- prompt dominates |

### Our Tested Values

| Batch | prompt_strength | Result |
|-------|----------------|--------|
| Very close | 0.10 | Maximum Veda Sky character retention |
| Close | 0.15 | Veda Sky dominant with subtle prompt adjustments |
| Mild | 0.20 | Slightly more prompt influence |
| First round (v1) | 0.15, 0.25, 0.35, 0.50 | 0.15 preferred by user |

---

## 3. Guidance Scale

Controls how strictly the AI follows the text prompt.

| Value | Behavior |
|-------|----------|
| **Low (0.1-0.2)** | Creative freedom; more natural/organic but may deviate from prompt |
| **Default (0.3)** | Balanced |
| **High (0.5+)** | Strict adherence; accent/tone more consistent but can sound artificial or robotic |

### Key Insight

**Short prompt + high guidance = robotic. Long prompt + moderate guidance = natural and accurate.**

Use longer, more detailed prompts at lower guidance_scale rather than cranking guidance on a short prompt.

### For Meditation

**0.25-0.35** with a detailed prompt (250+ chars). Gives creative freedom for natural output while staying on-prompt.

### Our Tested Values

| Batch | guidance_scale | Rationale |
|-------|---------------|-----------|
| Close / Very Close | 0.25 | Below default for maximum naturalness |
| Mild | 0.30 | Default for comparison |
| Guided | 0.35 | Higher to test accent anchoring |

---

## 4. Accent Control & Drift Prevention

### Why Accent Drift Happens

- Voice not trained on target language natively
- Text segments too long
- Prompt description vague about accent

### Solutions

1. **Explicitly specify accent in prompt**: "neutral American accent" or "American Midwest accent" or "American accent, no regional dialect"
2. **Keep text segments under 800-900 characters** per generation
3. **Combine accent with other traits** (age, tone, pacing) -- isolated accent descriptors drift more
4. **Use v3 audio tags in TTS**: `[American accent]` directly in text to reinforce
5. **Avoid mixing languages** in same generation -- foreign words trigger drift
6. **Use higher stability (60-75%)** in TTS to reduce random variation
7. **Specify country AND region** if possible: "American Midwest accent" more reliable than just "American accent"

### What Doesn't Work

- "strong" accent descriptor (use "thick" instead)
- Mixing accents in one prompt ("British but friendly like an American")
- Vague descriptors ("foreign", "exotic")

---

## 5. Meditation-Specific Settings

### TTS Settings for Meditation Content

| Setting | Recommended Value | Rationale |
|---------|------------------|-----------|
| **Stability** | 60-75% (0.60-0.75) | Calm and steady without becoming monotonous |
| **Similarity Boost** | 70-80% (0.70-0.80) | Clear, faithful to designed voice without artifacts |
| **Style Exaggeration** | 0% | Always zero for meditation -- non-zero causes instability |
| **Speed** | 0.7-0.85 | Slower than default for meditation pacing |
| **Speaker Boost** | true (default) | Maintains voice similarity |

### Text Formatting for Meditation Scripts

**For v2/v2.5 models (supports SSML):**
- `<break time="2.0s" />` for pauses up to 3 seconds
- Avoid excessive use -- causes instability

**For v3 model (NO SSML support):**
- Ellipses (`...`) create natural pauses -- ideal for meditation
- Dashes (`--`) create short pauses (less consistent than ellipses)
- CAPITALIZATION adds emphasis
- Standard punctuation provides natural rhythm
- Longer continuous text produces better pacing than short fragments

### v3 Audio Tags for Meditation

- `[whispers]` -- intimate, quiet passages
- `[sighs]` -- releasing tension moments
- `[gentle]` / `[calm]` -- tonal direction (experimental)
- `[slow]` -- pacing control (experimental)

Note: Tag effectiveness depends on the voice's training data.

### Known Good Library Voices for Meditation

- **Erin** -- consistently recommended as best for meditation
- **Veda Sky** -- cozy storyteller, our selected base voice
- **Bella** -- stable and calm
- **Jordan** -- suited for calm narration

---

## 6. Common Mistakes

### Voice Design Phase

| Mistake | Why It's Bad | Fix |
|---------|-------------|-----|
| Vague descriptions | Model has too little to work with | Be specific: age + accent + tone + pacing + quality |
| Mismatched preview text | Contradictory signals produce unnatural output | Match preview text mood to voice description |
| Too-short preview text | Abrupt or inconsistent results | Use full sentences/short paragraphs |
| Guidance scale > 0.5 | Robotic output | Use longer prompts at moderate guidance |
| "Perfect audio quality" on very niche prompts | Reduces accuracy for highly specific voices | Use selectively |

### TTS Phase

| Mistake | Why It's Bad | Fix |
|---------|-------------|-----|
| Stability > 85% | Monotonous, robotic delivery | Keep 60-75% for meditation |
| Stability < 30% | Unstable, unpredictable | Stay above 50% for meditation |
| Similarity boost > 85% | Audio artifacts and distortions | Keep 70-80% |
| Style exaggeration > 0 | Inconsistent speed and instability | Always 0 for meditation |
| Text segments > 800 chars | Quality, consistency, accent degradation | Break into smaller segments |
| PVCs with v3 | Not optimized yet | Use IVCs or designed voices |
| Single generation | Missing best outputs | Generate multiple, select best |

---

## 7. v3 vs v2 Model Comparison

### For Voice Design

| Feature | `eleven_ttv_v3` | `eleven_multilingual_ttv_v2` |
|---------|-----------------|------------------------------|
| **Best for** | Expressive, emotionally nuanced voices | Stable, consistent narration |
| **Languages** | 70+ | 29 |
| **Reference audio** | Supported | Not supported |
| **Prompt strength** | Supported | Not supported |
| **Audio tags** | Fully supported in TTS | Not supported |
| **Emotional range** | Higher -- sighs, whispers, laughs | More limited |
| **Stability** | Requires more tuning | More predictable |
| **Maturity** | Research preview / alpha | Production-ready |

### For TTS Production

| Model | Model ID | Latency | Char Limit | Best For |
|-------|----------|---------|------------|----------|
| **Eleven v3** | `eleven_v3` | Higher | 5,000 | Expressive delivery, audio tags |
| **Multilingual v2** | `eleven_multilingual_v2` | Higher | 10,000 | Long-form stability, SSML breaks |
| **Flash v2.5** | `eleven_flash_v2_5` | ~75ms | 40,000 | Real-time, 50% lower cost |
| **Turbo v2.5** | `eleven_turbo_v2_5` | ~250ms | 40,000 | Speed/quality balance |

### Our Recommendation

- **Voice Design:** Use `eleven_ttv_v3` (reference audio + expressiveness)
- **TTS Production:** Use `eleven_multilingual_v2` for stability with SSML breaks, test v3 for expressiveness

---

## 8. Loudness, Quality, and Seed Parameters

### Loudness

| Value | Behavior |
|-------|----------|
| **-1** | Quietest output |
| **0** | Approximately -24 LUFS |
| **0.3** | Our meditation setting |
| **0.5** | Default |
| **1** | Loudest output |

**Recommendation for meditation:** 0.0-0.3. Normalize to -16 to -20 LUFS in post-production.

### Quality

Higher quality = better output but less variety between options. Use higher for production, lower for exploration.

### Seed

- **Type:** Integer (0 to 4,294,967,295) or null
- **Behavior:** Same seed + same inputs = same voice (best effort, not guaranteed)
- **Workflow:** Generate without seed first (explore), then save `generated_voice_id` for the winner. Don't rely on seed alone -- always save the voice via API.

---

## 9. TTS Production Settings

### Settings by Script Section (Three-Speed System)

| Section | Stability | Speed | Similarity | Style | Notes |
|---------|-----------|-------|------------|-------|-------|
| **Opening (150 WPM)** | 0.55-0.65 | 1.0 | 0.75 | 0.0 | Conversational energy, more expressive |
| **Body Work (70 WPM)** | 0.65-0.70 | 0.7 | 0.75 | 0.0 | Very stable, slow, calm |
| **Closing (150 WPM)** | 0.60-0.65 | 1.0 | 0.75 | 0.0 | Return to conversational |

### Consistency Tips

- Use the same voice_id for all TTS calls
- Keep settings consistent within each section type across scripts
- Generate multiple takes, select best (v3 is nondeterministic)
- Keep text segments under 800 characters
- Post-process with consistent normalization (-16 to -20 LUFS)

### API Settings Endpoints

- **Get current settings:** `GET /v1/voices/{voice_id}/settings`
- **Update settings:** `POST /v1/voices/{voice_id}/settings`

---

## 10. Quick Reference Parameter Table

| Parameter | Context | Recommended | Range |
|-----------|---------|-------------|-------|
| **guidance_scale** | Voice Design | 0.25-0.35 | 0-1 (default 0.3) |
| **prompt_strength** | Voice Design (with ref audio) | 0.10-0.20 (close to ref) | 0-1 |
| **loudness** | Voice Design | 0.0-0.3 | -1 to 1 (default 0.5) |
| **quality** | Voice Design | Higher end | Unspecified range |
| **seed** | Voice Design | null (explore first) | 0-4,294,967,295 |
| **should_enhance** | Voice Design | true | boolean |
| **stability** | TTS (body work) | 0.65-0.70 | 0-1 |
| **stability** | TTS (opening/closing) | 0.55-0.65 | 0-1 |
| **similarity_boost** | TTS | 0.75 | 0-1 |
| **style** | TTS | 0.0 | 0-1 |
| **speed** | TTS (body work) | 0.7-0.8 | 0.7-1.2 |
| **speed** | TTS (opening/closing) | 1.0 | 0.7-1.2 |
| **model_id** | Voice Design | `eleven_ttv_v3` | - |
| **model_id** | TTS production | `eleven_multilingual_v2` (primary) | - |
| **text length** | TTS per segment | Under 800 chars | max ~900 |
| **prompt length** | Voice Design | 250+ characters | 100-1000 |

---

## Sources

- [Voice Design Documentation](https://elevenlabs.io/docs/creative-platform/voices/voice-design)
- [Voice Design v3 Blog Post](https://elevenlabs.io/blog/voice-design-v3)
- [Design a Voice API Reference](https://elevenlabs.io/docs/api-reference/text-to-voice/design)
- [TTS Best Practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
- [ElevenLabs Models Overview](https://elevenlabs.io/docs/overview/models)
- [Conversational Voice Design Guide](https://elevenlabs.io/docs/agents-platform/customization/voice/best-practices/conversational-voice-design)
- [Accent/Language Drift FAQ](https://help.elevenlabs.io/hc/en-us/articles/19631995406481-Why-does-my-voice-change-accent-or-language)
- [v3 Audio Tags: Accent Emulation](https://elevenlabs.io/blog/eleven-v3-audio-tags-emulating-accents-with-precision)
- [v3 Audio Tags Blog](https://elevenlabs.io/blog/v3-audiotags)
- [Troubleshooting Guide](https://elevenlabs.io/docs/creative-platform/troubleshooting)
- [Common Issues FAQ](https://help.elevenlabs.io/hc/en-us/articles/16102244695185-What-are-some-issues-I-might-encounter-and-how-can-I-avoid-them)
- [Create Realistic American Accent TTS](https://elevenlabs.io/blog/create-realistic-american-accent-text-to-speech)
- [Meditation AI Voices Library](https://elevenlabs.io/voice-library/meditation)
- [Voice Design Quickstart](https://elevenlabs.io/docs/developers/guides/cookbooks/voices/voice-design)
- [Voice Capabilities Overview](https://elevenlabs.io/docs/overview/capabilities/voices)
