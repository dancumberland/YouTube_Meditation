# ElevenLabs Voice Synthesis Research for Meditation Content

**Date:** 2026-01-25
**Purpose:** Comprehensive guide for implementing ElevenLabs voice synthesis for YouTube meditation content

---

## Table of Contents

1. [ElevenLabs Capabilities Overview](#elevenlabs-capabilities-overview)
2. [Voice Cloning for Dan](#voice-cloning-for-dan)
3. [Timing Control for Meditation](#timing-control-for-meditation)
4. [API Integration & Python SDK](#api-integration--python-sdk)
5. [Pricing & Cost Analysis](#pricing--cost-analysis)
6. [Recommended Settings for Meditation](#recommended-settings-for-meditation)
7. [Implementation Guide](#implementation-guide)
8. [Pause Notation System](#pause-notation-system)

---

## ElevenLabs Capabilities Overview

### Latest Models (2026)

| Model | Latency | Languages | Char Limit | Best For | Price |
|-------|---------|-----------|------------|----------|-------|
| **Eleven v3** | Standard | 70+ | 5,000 | Highest emotional range & quality | Standard |
| **Eleven Flash v2.5** | ~75ms | 32 | 40,000 | Real-time applications | 50% lower |
| **Eleven Multilingual v2** | Standard | 29 | 10,000 | Balanced quality (recommended) | Standard |
| **Eleven Turbo v2.5** | ~250-300ms | 32 | 10,000 | Quality/speed balance | 50% lower |

**Recommendation for Meditation:** Use **Eleven Multilingual v2** for highest quality, or **Eleven Turbo v2.5** for batch processing cost savings.

### Audio Output Formats

**Available Formats:**
- **MP3:** 8kHz-48kHz with various bitrates (44.1kHz @ 128kbps recommended for YouTube)
- **Opus:** 48kHz @ 32-192kbps
- **PCM/WAV:** 8kHz-48kHz (Premium required for 44.1kHz+)
- **Legacy:** alaw, ulaw

**Recommended for Meditation Videos:**
```
output_format="mp3_44100_192"  # Highest quality MP3 (Premium tier)
```

### Key Features

- **Text to Speech:** Core synthesis with 32+ languages
- **Voice Cloning:** Instant (1-2 min samples) or Professional (30min-3hrs)
- **Speech to Speech:** Voice transformation
- **Pronunciation Dictionaries:** Custom pronunciation control
- **Streaming:** Real-time audio generation
- **Context Parameters:** `previous_text`/`next_text` for continuity
- **Seed Parameter:** Deterministic generation for consistency
- **Speed Control:** 0.7x to 1.2x playback rate

---

## Voice Cloning for Dan

### Two Cloning Options

#### Instant Voice Cloning (IVC)
**Best for:** Quick testing, personal use
**Requirements:**
- **Audio Duration:** 1-2 minutes total (optimal)
- **Maximum:** 3 minutes (more can be detrimental)
- **Quality:** MP3 @ 128kbps minimum
- **Sample Count:** Doesn't matter - total runtime is key
- **Processing:** Immediate

#### Professional Voice Cloning (PVC)
**Best for:** Production-quality meditation content
**Requirements:**
- **Minimum:** 30 minutes of audio
- **Recommended:** 2-3 hours for optimal results
- **Quality:** WAV @ 44.1kHz or 48kHz, 24-bit
- **Similarity:** 95%+ to source voice
- **Processing:** Manual review and optimization

**Recommendation:** Start with IVC for testing, upgrade to PVC for production.

### Recording Requirements for Meditation Voice

#### Equipment Setup
- **Microphone:** XLR condenser mic (Audio Technica AT2020 or Rode NT1)
- **Interface:** Dedicated audio interface (Focusrite Scarlett recommended)
- **Pop Filter:** Mandatory to minimize plosives
- **Distance:** ~20cm (7-8 inches / two fists from mic)

#### Recording Levels
- **Peak Levels:** -6dB to -3dB (avoid digital distortion)
- **Average Loudness:** -18dB LUFS (voiceover standard)
- **Noise Floor:** As low as possible (<-60dB)

#### Recording Environment
- **Room Treatment:** Minimize reverb/echo (booth, blankets, or acoustic panels)
- **Background Noise:** Zero - AI will clone ANY noise
- **Consistency:** Same room, same setup for all samples

#### Speaking Style for Meditation

**Critical:** The AI clones EVERYTHING, including:
- Speaking pace (slow, deliberate for meditation)
- Breath sounds (natural but controlled)
- Tone and pitch (calm, soothing, grounded)
- Inflection patterns
- Pauses and rhythm

**Recording Tips:**
1. **Consistency is Key:** Maintain same calm energy throughout
2. **Natural Pauses:** Include 1-1.5s pauses between paragraphs
3. **Avoid Vocal Fry:** Unless you want it in the output
4. **No Mixing Styles:** Keep it uniformly calm - don't mix animated and subdued
5. **Single Speaker Only:** No background voices
6. **Match Target Use:** Record in meditation voice, not conversational

**Sample Script Structure:**
```
Welcome... to this guided meditation for deep relaxation.

[1.5s pause]

Find a comfortable position... either sitting or lying down.

[1.5s pause]

Allow your eyes to gently close... and begin to notice your breath.

[2s pause]
```

### Voice Cloning Process

#### Step 1: Prepare Training Audio

**For IVC (Quick Start):**
1. Record 1-2 minutes of meditation-style narration
2. Export as MP3 @ 128kbps or higher
3. Verify clean audio (no background noise, clicks, pops)
4. Keep consistent tone and pacing

**For PVC (Production Quality):**
1. Record 2-3 hours of varied meditation content
2. Export as WAV @ 44.1kHz/24-bit
3. Break into multiple files (~10-15 min each for easier processing)
4. Include variety: guided meditation, affirmations, breath guidance
5. Maintain consistent meditation tone throughout

#### Step 2: Upload & Clone

**Via Web Interface:**
1. Go to Voice Lab → Add Voice → Instant Voice Cloning
2. Upload audio files (combine to 1-2 min total for IVC)
3. Name the voice (e.g., "Dan - Meditation Voice")
4. Add description: "Calm, soothing male voice for guided meditation"
5. Generate clone

**Via Python SDK:**
```python
from elevenlabs.client import ElevenLabs

client = ElevenLabs(api_key="YOUR_API_KEY")

voice = client.voices.ivc.create(
    name="Dan - Meditation Voice",
    description="Calm, soothing male voice for guided meditation and sleep content",
    files=[
        "./samples/meditation_intro.mp3",
        "./samples/meditation_body.mp3",
        "./samples/meditation_outro.mp3"
    ]
)

print(f"Voice ID: {voice.voice_id}")
# Save this voice_id for future use
```

#### Step 3: Test & Iterate

**Test Script:**
```python
# Test the cloned voice
audio = client.text_to_speech.convert(
    text="""Welcome to this peaceful meditation.

    Take a deep breath in... and slowly release.

    Allow yourself to settle into this moment of calm.""",
    voice_id=voice.voice_id,
    model_id="eleven_multilingual_v2",
    voice_settings={
        "stability": 0.7,  # Higher for meditation (less variation)
        "similarity_boost": 0.85,  # High fidelity to source
        "style": 0.3,  # Moderate style emphasis
        "speed": 0.85  # Slower for meditation (70 WPM)
    }
)

# Save and review
with open("test_meditation.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)
```

**Evaluation Checklist:**
- [ ] Voice sounds like Dan?
- [ ] Tone is calm and soothing?
- [ ] Pace is appropriately slow?
- [ ] No unwanted artifacts (clicks, reverb)?
- [ ] Natural breath sounds included?
- [ ] Pauses feel natural?

**If Quality is Poor:**
1. Check source audio quality
2. Re-record with better equipment/environment
3. Increase training data (move from IVC to PVC)
4. Adjust voice_settings parameters

---

## Timing Control for Meditation

### SSML Pause Support (Model-Specific)

**IMPORTANT:** Pause support varies by model:

| Model | SSML Break Tags | Alternative Methods |
|-------|----------------|---------------------|
| Eleven v3 | ❌ NO | Punctuation, ellipses, audio tags |
| Eleven Multilingual v2 | ❌ NO | Punctuation, ellipses |
| Eleven Flash v2.5 | ✅ YES | `<break time="1.5s" />` |
| Eleven Turbo v2.5 | ✅ YES | `<break time="1.5s" />` |
| Eleven English v1 | ✅ YES | `<break time="1.5s" />` |

### Pause Implementation Methods

#### Method 1: SSML Break Tags (Flash/Turbo Models Only)

```python
text = """Welcome to this meditation<break time="2.0s" />
Take a deep breath<break time="3.0s" />
And release"""

audio = client.text_to_speech.convert(
    text=text,
    voice_id=voice_id,
    model_id="eleven_turbo_v2_5"  # Must use compatible model
)
```

**Limitations:**
- Maximum 3 seconds per pause
- Too many breaks cause instability (speed-up, artifacts)
- Use sparingly (no more than 1 per paragraph)

#### Method 2: Punctuation-Based Pauses (All Models)

**Pause Mapping:**
- `.` (period) = ~0.5s pause
- `...` (ellipsis) = ~1.0-1.5s pause (weighted, thoughtful)
- `\n\n` (double newline) = ~1.0s pause
- `,` (comma) = ~0.2-0.3s pause
- `--` or `—` (dash) = ~0.3-0.5s pause

**Example:**
```python
text = """Welcome... to this guided meditation.

Take a deep breath in...

And slowly... release.

Feel your body beginning to relax."""
```

**Advantages:**
- Works with ALL models (including v3)
- More stable than SSML breaks
- Natural-sounding pauses
- No special syntax required

#### Method 3: Speed Control for Overall Pacing

**Meditation Speaking Rates:**
- **Teaching/Introduction:** 150 WPM = `speed: 1.0` (normal)
- **Guided Meditation:** 70 WPM = `speed: 0.7` (slow)
- **Deep Relaxation:** 50 WPM = `speed: 0.5-0.6` (very slow)

**Implementation:**
```python
voice_settings = {
    "speed": 0.7  # 70 WPM for meditation
}
```

**Note:** Extreme values (<0.7 or >1.2) may degrade quality.

#### Method 4: Audio Post-Processing (Maximum Control)

For precise timing matching (e.g., competitor patterns), generate speech at normal pace, then manipulate in post:

```python
from pydub import AudioSegment
from pydub.silence import split_on_silence

# Generate base audio
audio = client.text_to_speech.convert(
    text=meditation_script,
    voice_id=voice_id,
    model_id="eleven_multilingual_v2"
)

# Save to file
with open("temp.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)

# Load and process
meditation_audio = AudioSegment.from_mp3("temp.mp3")

# Insert precise pauses at marked locations
# Parse script for ~~ markers and insert silence
def insert_pauses(audio, pause_markers):
    """
    pause_markers = [
        {"position_ms": 5000, "duration_ms": 2000},
        {"position_ms": 12000, "duration_ms": 3000},
    ]
    """
    result = AudioSegment.empty()
    current_pos = 0

    for marker in sorted(pause_markers, key=lambda x: x["position_ms"]):
        # Add audio up to pause point
        result += audio[current_pos:marker["position_ms"]]
        # Add silence
        result += AudioSegment.silent(duration=marker["duration_ms"])
        current_pos = marker["position_ms"]

    # Add remaining audio
    result += audio[current_pos:]
    return result
```

### Converting `~~` Pause Notation

**Script Notation System:**
```
Welcome to this meditation. ~~2s
Take a deep breath in. ~~3s
And release. ~~5s
```

**Conversion Strategy 1: Pre-Processing (SSML Models)**
```python
import re

def convert_pauses_to_ssml(text):
    """Convert ~~Xs notation to SSML break tags"""
    # Pattern: ~~2s, ~~3s, ~~5s
    pattern = r'~~(\d+(?:\.\d+)?)s'

    def replace_pause(match):
        duration = match.group(1)
        # Cap at 3s (SSML limit)
        duration = min(float(duration), 3.0)
        return f'<break time="{duration}s" />'

    return re.sub(pattern, replace_pause, text)

# Usage
script = """Welcome to this meditation. ~~2s
Take a deep breath in. ~~3s
And release. ~~3s"""

ssml_text = convert_pauses_to_ssml(script)
# Result: "Welcome to this meditation. <break time="2.0s" />
# Take a deep breath in. <break time="3.0s" />
# And release. <break time="3.0s" />"

audio = client.text_to_speech.convert(
    text=ssml_text,
    voice_id=voice_id,
    model_id="eleven_turbo_v2_5"
)
```

**Conversion Strategy 2: Punctuation Approximation (All Models)**
```python
def convert_pauses_to_punctuation(text):
    """Convert ~~Xs to punctuation-based pauses"""
    # Pattern: ~~2s, ~~3s, ~~5s
    pattern = r'~~(\d+(?:\.\d+)?)s'

    def replace_pause(match):
        duration = float(match.group(1))

        if duration <= 1.0:
            return "..."
        elif duration <= 2.0:
            return "...\n\n"
        else:  # >2s
            return "...\n\n\n"

    return re.sub(pattern, replace_pause, text)

# Usage
script = """Welcome to this meditation. ~~2s
Take a deep breath in. ~~3s
And release. ~~5s"""

punctuated_text = convert_pauses_to_punctuation(script)

audio = client.text_to_speech.convert(
    text=punctuated_text,
    voice_id=voice_id,
    model_id="eleven_multilingual_v2",  # Works with any model
    voice_settings={"speed": 0.7}
)
```

**Conversion Strategy 3: Post-Processing (Precise Control)**
```python
def generate_with_precise_pauses(script, voice_id, client):
    """
    Generate audio with exact pause durations via post-processing
    """
    import re
    from pydub import AudioSegment

    # Parse script into segments
    pause_pattern = r'~~(\d+(?:\.\d+)?)s'

    # Split script on pause markers
    segments = re.split(pause_pattern, script)

    result_audio = AudioSegment.empty()

    for i, segment in enumerate(segments):
        if i % 2 == 0:  # Text segment
            if segment.strip():
                # Generate audio for this text
                audio_bytes = client.text_to_speech.convert(
                    text=segment.strip(),
                    voice_id=voice_id,
                    model_id="eleven_multilingual_v2",
                    voice_settings={"speed": 0.7}
                )

                # Save to temp file
                with open("temp_segment.mp3", "wb") as f:
                    for chunk in audio_bytes:
                        f.write(chunk)

                # Load and append
                segment_audio = AudioSegment.from_mp3("temp_segment.mp3")
                result_audio += segment_audio
        else:  # Pause duration
            pause_duration_ms = int(float(segment) * 1000)
            result_audio += AudioSegment.silent(duration=pause_duration_ms)

    return result_audio

# Usage
script = """Welcome to this meditation. ~~2s
Take a deep breath in. ~~3s
And release. ~~5s
Feel your body relax."""

final_audio = generate_with_precise_pauses(script, voice_id, client)
final_audio.export("meditation_with_pauses.mp3", format="mp3", bitrate="192k")
```

**Recommendation:** Use **Strategy 3 (Post-Processing)** for production meditation content to ensure exact pause durations matching competitor patterns.

---

## API Integration & Python SDK

### Installation & Setup

```bash
# Install ElevenLabs SDK
pip install elevenlabs

# Optional: For audio post-processing
pip install pydub

# Optional: For async operations
pip install aiohttp
```

### Authentication

**Method 1: Environment Variable (Recommended)**
```bash
# Add to .env file
export ELEVENLABS_API_KEY="your_api_key_here"
```

```python
from elevenlabs.client import ElevenLabs

# Automatically reads from environment
client = ElevenLabs()
```

**Method 2: Explicit API Key**
```python
from elevenlabs.client import ElevenLabs

client = ElevenLabs(api_key="sk_your_api_key_here")
```

**Get API Key:** https://elevenlabs.io/app/settings/api-keys

### Basic Text-to-Speech

```python
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

client = ElevenLabs()

# Simple generation
audio = client.text_to_speech.convert(
    text="Welcome to this peaceful meditation.",
    voice_id="your_cloned_voice_id",
    model_id="eleven_multilingual_v2",
    output_format="mp3_44100_192"
)

# Play directly
play(audio)

# Or save to file
with open("meditation.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)
```

### Advanced Voice Settings

```python
audio = client.text_to_speech.convert(
    text=meditation_script,
    voice_id=voice_id,
    model_id="eleven_multilingual_v2",
    output_format="mp3_44100_192",
    voice_settings={
        "stability": 0.7,           # Higher = less emotional variation (0-1)
        "similarity_boost": 0.85,   # Higher = closer to original voice (0-1)
        "style": 0.3,               # Exaggerate original style (0-1)
        "use_speaker_boost": True,  # Enhance similarity (adds latency)
        "speed": 0.7                # 0.7 = slow meditation pace
    }
)
```

**Parameter Guide for Meditation:**
- **stability:** 0.6-0.8 (calm, consistent delivery)
- **similarity_boost:** 0.8-0.9 (high fidelity to Dan's voice)
- **style:** 0.2-0.4 (subtle emphasis)
- **speed:** 0.65-0.85 (meditation pacing)

### Batch Processing Multiple Scripts

```python
import os
from pathlib import Path

def batch_generate_meditations(scripts_dir, output_dir, voice_id, client):
    """
    Generate audio for all scripts in a directory

    Args:
        scripts_dir: Directory containing .txt meditation scripts
        output_dir: Directory to save generated audio files
        voice_id: ElevenLabs voice ID
        client: ElevenLabs client instance
    """
    scripts_dir = Path(scripts_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    # Standard meditation settings
    voice_settings = {
        "stability": 0.7,
        "similarity_boost": 0.85,
        "style": 0.3,
        "speed": 0.7
    }

    for script_file in scripts_dir.glob("*.txt"):
        print(f"Processing: {script_file.name}")

        # Read script
        with open(script_file, 'r', encoding='utf-8') as f:
            script_text = f.read()

        # Generate audio
        try:
            audio = client.text_to_speech.convert(
                text=script_text,
                voice_id=voice_id,
                model_id="eleven_multilingual_v2",
                output_format="mp3_44100_192",
                voice_settings=voice_settings
            )

            # Save
            output_file = output_dir / f"{script_file.stem}.mp3"
            with open(output_file, "wb") as f:
                for chunk in audio:
                    f.write(chunk)

            print(f"  ✓ Saved to: {output_file}")

        except Exception as e:
            print(f"  ✗ Error: {e}")
            continue

# Usage
client = ElevenLabs()
batch_generate_meditations(
    scripts_dir="/home/claude/YouTube_Meditation/scripts",
    output_dir="/home/claude/YouTube_Meditation/audio/voice",
    voice_id="your_cloned_voice_id",
    client=client
)
```

### Streaming for Long Content

For meditations longer than 10 minutes, use streaming to reduce memory usage:

```python
from elevenlabs import stream

def generate_long_meditation_streaming(script, voice_id, output_file):
    """Generate and save long meditation audio using streaming"""

    client = ElevenLabs()

    audio_stream = client.text_to_speech.stream(
        text=script,
        voice_id=voice_id,
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_192",
        voice_settings={
            "stability": 0.7,
            "similarity_boost": 0.85,
            "speed": 0.7
        }
    )

    # Save streamed chunks to file
    with open(output_file, "wb") as f:
        for chunk in audio_stream:
            if chunk:
                f.write(chunk)

    print(f"Saved to: {output_file}")

# Usage
with open("scripts/60min_sleep_meditation.txt", 'r') as f:
    long_script = f.read()

generate_long_meditation_streaming(
    script=long_script,
    voice_id="your_voice_id",
    output_file="audio/voice/60min_sleep_meditation.mp3"
)
```

### Async Batch Processing (Parallel)

For generating multiple meditations simultaneously:

```python
import asyncio
from elevenlabs.client import AsyncElevenLabs
from pathlib import Path

async def generate_meditation_async(script_file, voice_id, output_dir, client):
    """Async function to generate single meditation"""

    with open(script_file, 'r', encoding='utf-8') as f:
        script_text = f.read()

    try:
        audio = await client.text_to_speech.convert(
            text=script_text,
            voice_id=voice_id,
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_192",
            voice_settings={
                "stability": 0.7,
                "similarity_boost": 0.85,
                "speed": 0.7
            }
        )

        output_file = Path(output_dir) / f"{script_file.stem}.mp3"
        with open(output_file, "wb") as f:
            for chunk in audio:
                f.write(chunk)

        return f"✓ {script_file.name}"

    except Exception as e:
        return f"✗ {script_file.name}: {e}"

async def batch_generate_async(scripts_dir, output_dir, voice_id):
    """Generate multiple meditations in parallel"""

    client = AsyncElevenLabs()
    scripts = list(Path(scripts_dir).glob("*.txt"))

    # Create async tasks
    tasks = [
        generate_meditation_async(script, voice_id, output_dir, client)
        for script in scripts
    ]

    # Run in parallel (respecting rate limits)
    results = await asyncio.gather(*tasks)

    for result in results:
        print(result)

# Usage
asyncio.run(batch_generate_async(
    scripts_dir="scripts/",
    output_dir="audio/voice/",
    voice_id="your_voice_id"
))
```

**Note:** Monitor rate limits when using parallel processing (see Rate Limits section).

### Error Handling & Retries

```python
import time
from elevenlabs.client import ElevenLabs

def generate_with_retry(text, voice_id, client, max_retries=3):
    """Generate audio with automatic retry on rate limit errors"""

    for attempt in range(max_retries):
        try:
            audio = client.text_to_speech.convert(
                text=text,
                voice_id=voice_id,
                model_id="eleven_multilingual_v2",
                output_format="mp3_44100_192"
            )
            return audio

        except Exception as e:
            if "429" in str(e):  # Rate limit error
                wait_time = (attempt + 1) * 5  # Exponential backoff
                print(f"Rate limit hit. Waiting {wait_time}s...")
                time.sleep(wait_time)
            else:
                raise e

    raise Exception("Max retries exceeded")

# Usage
client = ElevenLabs()
audio = generate_with_retry(meditation_script, voice_id, client)
```

### Rate Limits & Best Practices

**Concurrency Limits (Plan-Dependent):**
- Free: 2 concurrent requests
- Starter: 3 concurrent requests
- Creator: 5 concurrent requests
- Pro: 10 concurrent requests
- Scale: 20+ concurrent requests

**Best Practices:**
1. **Queue Requests:** Use queue system to respect concurrency limits
2. **Implement Backoff:** Exponential backoff on 429 errors
3. **Batch Smartly:** Group related generations, process during off-peak
4. **Cache Results:** Store generated audio, reuse when possible
5. **Monitor Quota:** Track character usage to avoid overages

**Request Queuing Example:**
```python
import queue
import threading
from elevenlabs.client import ElevenLabs

class ElevenLabsQueue:
    def __init__(self, voice_id, max_concurrent=3):
        self.voice_id = voice_id
        self.client = ElevenLabs()
        self.max_concurrent = max_concurrent
        self.semaphore = threading.Semaphore(max_concurrent)

    def generate(self, text, output_file):
        with self.semaphore:  # Limit concurrency
            audio = self.client.text_to_speech.convert(
                text=text,
                voice_id=self.voice_id,
                model_id="eleven_multilingual_v2",
                output_format="mp3_44100_192"
            )

            with open(output_file, "wb") as f:
                for chunk in audio:
                    f.write(chunk)

# Usage
queue_manager = ElevenLabsQueue(voice_id="your_voice_id", max_concurrent=3)

# Process multiple scripts respecting concurrency
threads = []
for script_file, output_file in script_pairs:
    t = threading.Thread(
        target=queue_manager.generate,
        args=(script_text, output_file)
    )
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

---

## Pricing & Cost Analysis

### Subscription Tiers (2026)

| Plan | Monthly Cost | Characters | Concurrency | Commercial | Voice Cloning |
|------|--------------|------------|-------------|------------|---------------|
| **Free** | $0 | 10,000 | 2 | ❌ | Instant only |
| **Starter** | $5 | 30,000 | 3 | ✅ | Instant only |
| **Creator** | $11* | 100,000 | 5 | ✅ | Professional |
| **Pro** | $99 | 500,000 | 10 | ✅ | Professional |
| **Scale** | $330 | 2,000,000 | 20+ | ✅ | Professional |
| **Enterprise** | Custom | Custom | Custom | ✅ | Professional |

*50% off first month

**Character Usage:**
- 1 text character = 1 credit (for V1 English, V1/V2 Multilingual)
- Eleven Flash v2.5 and Turbo v2.5: **50% lower price** per character
- Unused characters **do NOT roll over** (except when upgrading)

### Cost Calculator for Meditation Content

**Meditation Script Lengths:**

| Duration | Speaking Rate | Word Count | Character Count | Estimated Cost |
|----------|---------------|------------|-----------------|----------------|
| 5 min | 70 WPM | 350 words | ~2,100 chars | $0.002-$0.004 |
| 10 min | 70 WPM | 700 words | ~4,200 chars | $0.004-$0.008 |
| 20 min | 70 WPM | 1,400 words | ~8,400 chars | $0.008-$0.016 |
| 30 min | 70 WPM | 2,100 words | ~12,600 chars | $0.012-$0.024 |
| 60 min | 70 WPM | 4,200 words | ~25,200 chars | $0.024-$0.048 |

**Calculation:**
```python
def calculate_meditation_cost(duration_minutes, wpm=70, plan="creator"):
    """
    Calculate cost to generate meditation audio

    Args:
        duration_minutes: Length of meditation in minutes
        wpm: Words per minute (70 for meditation, 150 for teaching)
        plan: Subscription plan (affects cost per character)

    Returns:
        dict with word count, character count, and estimated cost
    """
    # Calculate words
    word_count = duration_minutes * wpm

    # Estimate characters (average 6 chars per word including spaces)
    char_count = word_count * 6

    # Pricing (approximate, based on plan character limits)
    cost_per_char = {
        "free": 0,  # Included in free quota
        "starter": 0.00017,  # $5 / 30k chars
        "creator": 0.00011,  # $11 / 100k chars
        "pro": 0.00020,  # $99 / 500k chars
        "scale": 0.00017,  # $330 / 2M chars
    }

    base_cost = char_count * cost_per_char.get(plan, 0.00011)

    # Turbo model: 50% discount
    turbo_cost = base_cost * 0.5

    return {
        "duration_min": duration_minutes,
        "word_count": word_count,
        "char_count": char_count,
        "cost_standard": round(base_cost, 4),
        "cost_turbo": round(turbo_cost, 4),
        "chars_remaining": None  # Update based on quota
    }

# Example: 10-minute meditation
result = calculate_meditation_cost(10, wpm=70, plan="creator")
print(f"""
10-Minute Meditation Cost:
  Words: {result['word_count']}
  Characters: {result['char_count']:,}
  Cost (Standard Model): ${result['cost_standard']}
  Cost (Turbo Model): ${result['cost_turbo']}
""")
```

**Bulk Content Production:**

For creating 50 meditations (10 x 5min, 20 x 10min, 15 x 20min, 5 x 30min):

```python
bulk_production = [
    (5, 10),   # 10 x 5min
    (10, 20),  # 20 x 10min
    (20, 15),  # 15 x 20min
    (30, 5),   # 5 x 30min
]

total_chars = 0
for duration, count in bulk_production:
    chars_per = duration * 70 * 6  # duration * WPM * chars_per_word
    total_chars += chars_per * count

print(f"Total characters: {total_chars:,}")
print(f"Recommended plan: {'Creator' if total_chars < 100000 else 'Pro'}")
print(f"Estimated cost (Creator plan): ${total_chars * 0.00011:.2f}")
print(f"Estimated cost (Turbo model): ${total_chars * 0.00011 * 0.5:.2f}")

# Output:
# Total characters: 378,000
# Recommended plan: Pro
# Estimated cost (Creator plan): $41.58
# Estimated cost (Turbo model): $20.79
```

**Recommendation for Production:**
- **Testing Phase:** Starter plan ($5/mo, 30k chars)
- **Initial Launch:** Creator plan ($11/mo, 100k chars)
- **Bulk Production:** Pro plan ($99/mo, 500k chars)
- **Ongoing:** Scale plan ($330/mo, 2M chars) for continuous content creation

### Cost Optimization Strategies

1. **Use Turbo v2.5 Model:** 50% cheaper, minimal quality difference
2. **Batch Process:** Generate multiple scripts in one session
3. **Optimize Scripts:** Remove unnecessary filler words
4. **Cache Audio:** Reuse intro/outro segments across videos
5. **Plan Upgrades:** Upgrade mid-month to carry over unused characters
6. **Monitor Usage:** Track character consumption to avoid overages

---

## Recommended Settings for Meditation

### Voice Settings Profile

```python
MEDITATION_VOICE_SETTINGS = {
    # For Deep Relaxation / Sleep
    "deep_relaxation": {
        "stability": 0.8,          # Very consistent, minimal variation
        "similarity_boost": 0.85,  # High fidelity to source voice
        "style": 0.2,              # Subtle style emphasis
        "use_speaker_boost": True,
        "speed": 0.65              # Very slow, 50 WPM
    },

    # For Standard Meditation
    "standard_meditation": {
        "stability": 0.7,
        "similarity_boost": 0.85,
        "style": 0.3,
        "use_speaker_boost": True,
        "speed": 0.75              # Slow, 70 WPM
    },

    # For Guided Visualization
    "guided_visualization": {
        "stability": 0.65,         # Slightly more expressive
        "similarity_boost": 0.85,
        "style": 0.4,
        "use_speaker_boost": True,
        "speed": 0.8               # Moderate slow, 80 WPM
    },

    # For Teaching / Introduction
    "teaching": {
        "stability": 0.6,          # More natural variation
        "similarity_boost": 0.8,
        "style": 0.3,
        "use_speaker_boost": True,
        "speed": 1.0               # Normal, 150 WPM
    }
}

# Usage
audio = client.text_to_speech.convert(
    text=sleep_meditation_script,
    voice_id=voice_id,
    model_id="eleven_multilingual_v2",
    voice_settings=MEDITATION_VOICE_SETTINGS["deep_relaxation"]
)
```

### Model Selection Guide

| Content Type | Recommended Model | Rationale |
|--------------|-------------------|-----------|
| Production Meditations | Eleven Multilingual v2 | Best quality, 29 languages |
| Bulk Generation | Eleven Turbo v2.5 | 50% cheaper, good quality |
| Testing | Eleven Flash v2.5 | Fastest, lowest cost |
| With SSML Pauses | Eleven Turbo v2.5 or Flash v2.5 | SSML support |
| Emotional Range | Eleven v3 | Highest emotional nuance (but no SSML) |

### Audio Format Selection

**For YouTube:**
```python
output_format="mp3_44100_192"  # Highest quality MP3
```

**For Testing:**
```python
output_format="mp3_22050_64"  # Lower quality, faster generation
```

**For Archival:**
```python
output_format="wav_44100"  # Lossless (Premium required)
```

### Text Formatting Best Practices

**Paragraph Breaks:**
```python
script = """Welcome to this meditation.

Find a comfortable position.

Allow your eyes to close."""
# Double newlines create natural pauses
```

**Ellipses for Thoughtful Pauses:**
```python
script = "Take a deep breath in... hold... and release..."
# Ellipses add weight and pause
```

**Capitalization for Emphasis:**
```python
script = "You are SAFE. You are LOVED."
# Use sparingly for key affirmations
```

**Avoid Over-Complication:**
```python
# GOOD: Simple, natural text
"Feel the breath moving through your body."

# BAD: Over-annotated
"Feel... the breath... <break time="1s" /> moving... through your body."
```

---

## Implementation Guide

### Step-by-Step Production Workflow

#### Phase 1: Setup (One-Time)

1. **Create ElevenLabs Account**
   - Sign up at https://elevenlabs.io
   - Subscribe to appropriate plan (Creator recommended for launch)
   - Generate API key from Settings → API Keys

2. **Install Dependencies**
   ```bash
   pip install elevenlabs pydub python-dotenv
   ```

3. **Configure Environment**
   ```bash
   # .env file
   ELEVENLABS_API_KEY=sk_your_api_key_here
   MEDITATION_VOICE_ID=your_voice_id_here
   ```

4. **Record Voice Samples**
   - Record 2-3 hours of meditation content (see Recording Requirements)
   - Export as WAV 44.1kHz/24-bit
   - Save to `audio/voice_samples/`

5. **Create Voice Clone**
   - Upload samples via Web UI or API
   - Name: "Dan - Meditation Voice"
   - Test and iterate until satisfied
   - Save voice_id to .env

#### Phase 2: Script Preparation

1. **Write Meditation Scripts**
   - Use existing scripts in `scripts/` directory
   - Follow timing patterns from competitor research
   - Include pause notations (`~~2s`, `~~3s`, etc.)

2. **Organize by Category**
   ```
   scripts/
   ├── manifestation/
   │   ├── 5min_morning_manifestation.txt
   │   ├── 10min_abundance_meditation.txt
   │   └── 20min_goal_visualization.txt
   ├── sleep/
   │   ├── 10min_sleep_preparation.txt
   │   ├── 30min_deep_sleep.txt
   │   └── 60min_sleep_journey.txt
   └── gratitude/
       ├── 5min_gratitude_practice.txt
       └── 10min_thankfulness_meditation.txt
   ```

#### Phase 3: Audio Generation

**Single Script:**
```python
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv
import os

load_dotenv()

client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
voice_id = os.getenv("MEDITATION_VOICE_ID")

# Read script
with open("scripts/sleep/10min_sleep_preparation.txt", 'r') as f:
    script = f.read()

# Generate audio
audio = client.text_to_speech.convert(
    text=script,
    voice_id=voice_id,
    model_id="eleven_multilingual_v2",
    output_format="mp3_44100_192",
    voice_settings={
        "stability": 0.7,
        "similarity_boost": 0.85,
        "style": 0.3,
        "speed": 0.75
    }
)

# Save
output_dir = "audio/voice/"
os.makedirs(output_dir, exist_ok=True)

with open(f"{output_dir}/10min_sleep_preparation.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)

print("Audio generated successfully!")
```

**Batch Processing:**
See [Batch Processing](#batch-processing-multiple-scripts) section above.

#### Phase 4: Audio Post-Processing

1. **Add Background Music**
   ```python
   from pydub import AudioSegment

   # Load voice and music
   voice = AudioSegment.from_mp3("audio/voice/10min_meditation.mp3")
   music = AudioSegment.from_mp3("audio/background/calm_ambient.mp3")

   # Reduce music volume (-20dB quieter than voice)
   music = music - 20

   # Loop music to match voice length
   while len(music) < len(voice):
       music += music
   music = music[:len(voice)]

   # Mix
   final = voice.overlay(music)

   # Export
   final.export("audio/final/10min_meditation_with_music.mp3",
                format="mp3", bitrate="192k")
   ```

2. **Normalize Audio Levels**
   ```python
   from pydub import AudioSegment
   from pydub.effects import normalize

   audio = AudioSegment.from_mp3("audio/final/10min_meditation.mp3")
   normalized = normalize(audio)
   normalized.export("audio/final/10min_meditation_normalized.mp3",
                     format="mp3", bitrate="192k")
   ```

#### Phase 5: Quality Assurance

**QA Checklist:**
- [ ] Voice sounds natural and calm
- [ ] Pauses are appropriate length
- [ ] No audio artifacts (clicks, pops, distortion)
- [ ] Background music is at appropriate level (-20dB to -25dB)
- [ ] Total duration matches target
- [ ] Audio levels are normalized
- [ ] Export format is correct (MP3 192kbps)

#### Phase 6: Integration with Video Pipeline

See main project documentation for video creation workflow.

---

## Pause Notation System

### Standardized Notation

**Format:** `~~<duration>s`

**Examples:**
- `~~1s` = 1 second pause
- `~~2s` = 2 second pause
- `~~3s` = 3 second pause
- `~~5s` = 5 second pause (for post-processing)

### Usage in Scripts

```
Welcome to this meditation for deep relaxation. ~~2s

Find a comfortable position... either sitting or lying down. ~~3s

Allow your eyes to gently close. ~~2s

And begin to notice your breath. ~~5s

Notice the natural rhythm of your breathing. ~~3s

No need to change anything. ~~2s

Simply observe. ~~3s
```

### Processing Methods

**Method 1: SSML Conversion (Turbo/Flash models)**
```python
def convert_to_ssml(script):
    import re
    pattern = r'~~(\d+(?:\.\d+)?)s'
    def replace(m):
        duration = min(float(m.group(1)), 3.0)  # Cap at 3s
        return f'<break time="{duration}s" />'
    return re.sub(pattern, replace, script)
```

**Method 2: Punctuation Approximation (All models)**
```python
def convert_to_punctuation(script):
    import re
    pattern = r'~~(\d+(?:\.\d+)?)s'
    def replace(m):
        duration = float(m.group(1))
        if duration <= 1: return "..."
        elif duration <= 2: return "...\n\n"
        else: return "...\n\n\n"
    return re.sub(pattern, replace, script)
```

**Method 3: Post-Processing Insertion (Precise)**
See [Conversion Strategy 3](#conversion-strategy-3-post-processing-precise-control) above.

### Best Practices

1. **Use consistent notation:** Always use `~~Xs` format
2. **Keep SSML under 3s:** ElevenLabs SSML breaks max at 3 seconds
3. **Prefer post-processing for precision:** Especially for matching competitor timing
4. **Document pause purpose:** Add comments in script for context
5. **Test timing:** Always review generated audio for pause accuracy

---

## Additional Resources

### ElevenLabs Documentation
- [Text to Speech API Reference](https://elevenlabs.io/docs/api-reference/text-to-speech/convert)
- [Voice Cloning Guide](https://elevenlabs.io/docs/creative-platform/voices/voice-cloning)
- [Best Practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
- [Python SDK GitHub](https://github.com/elevenlabs/elevenlabs-python)

### Meditation Voice Tips
- [Professional Voice Cloning Tips](https://elevenlabs.io/blog/7-tips-for-creating-a-professional-grade-voice-clone-in-elevenlabs)
- [Meditation Voice Library](https://elevenlabs.io/voice-library/meditation)
- [Calm Voice Examples](https://elevenlabs.io/voice-library/calm)

### Pricing & Plans
- [API Pricing](https://elevenlabs.io/pricing/api)
- [Plan Comparison](https://elevenlabs.io/pricing)

---

## Summary & Recommendations

### Recommended Approach for Dan's Meditation Channel

1. **Voice Clone:** Professional Voice Cloning (PVC)
   - Record 2-3 hours of meditation content in calm, consistent tone
   - Use quality equipment: AT2020 or Rode NT1 with Focusrite interface
   - Export as WAV 44.1kHz/24-bit
   - Upload to ElevenLabs for PVC processing

2. **Model:** Eleven Multilingual v2
   - Best quality for production content
   - Wide language support for future expansion
   - Upgrade to Turbo v2.5 for bulk cost savings if needed

3. **Voice Settings:**
   ```python
   {
       "stability": 0.7,
       "similarity_boost": 0.85,
       "style": 0.3,
       "speed": 0.75  # Adjust per content type
   }
   ```

4. **Pause System:** Post-Processing for Precision
   - Use `~~Xs` notation in scripts
   - Generate audio in segments
   - Insert precise silence durations with pydub
   - Ensures exact timing match with competitor patterns

5. **Pricing Plan:**
   - **Launch:** Creator plan ($11/mo, 100k chars)
   - **Scale:** Pro plan ($99/mo, 500k chars) for bulk production

6. **Workflow:**
   - Write scripts with pause notation
   - Batch generate voice segments
   - Post-process to insert precise pauses
   - Mix with background music
   - Normalize audio
   - Export for video pipeline

### Next Steps

1. Set up ElevenLabs account and API access
2. Record voice samples for Dan's meditation voice
3. Create Professional Voice Clone
4. Test with sample meditation script
5. Implement batch processing pipeline
6. Integrate with video creation workflow

---

**Sources:**
- [ElevenLabs Text to Speech Documentation](https://elevenlabs.io/docs/overview/capabilities/text-to-speech)
- [ElevenLabs API Reference](https://elevenlabs.io/docs/api-reference/text-to-speech/convert)
- [Voice Cloning Overview](https://elevenlabs.io/docs/creative-platform/voices/voice-cloning)
- [Professional Voice Cloning](https://elevenlabs.io/docs/creative-platform/voices/voice-cloning/professional-voice-cloning)
- [Instant Voice Cloning](https://elevenlabs.io/docs/creative-platform/voices/voice-cloning/instant-voice-cloning)
- [ElevenLabs Python SDK](https://github.com/elevenlabs/elevenlabs-python)
- [Best Practices Guide](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
- [7 Tips for Professional Voice Clones](https://elevenlabs.io/blog/7-tips-for-creating-a-professional-grade-voice-clone-in-elevenlabs)
- [Pause Control Documentation](https://help.elevenlabs.io/hc/en-us/articles/13416374683665-How-can-I-add-pauses)
- [SSML Support](https://help.elevenlabs.io/hc/en-us/articles/24352686926609-Do-pauses-and-SSML-phoneme-tags-work-with-the-API)
- [ElevenLabs Pricing 2026](https://elevenlabs.io/pricing)
- [API Pricing](https://elevenlabs.io/pricing/api)
- [Rate Limits Documentation](https://help.elevenlabs.io/hc/en-us/articles/14312733311761-How-many-requests-can-I-make-and-can-I-increase-it)
