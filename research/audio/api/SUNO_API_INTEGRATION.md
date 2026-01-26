# Suno AI API Integration Research

**Research Date**: 2026-01-26
**Purpose**: Evaluate Suno AI API for programmatic meditation background music generation

---

## Executive Summary

**Key Finding**: Suno AI does **not offer an official public API** as of January 2026. However, multiple third-party providers offer unofficial API access with varying levels of reliability, pricing, and features.

**Recommendation for Production**:
- **Short-term/prototype**: Use third-party APIs with caution
- **Production**: Consider building a reusable music library rather than generating on-demand
- **Alternative**: Use Suno's web interface for bulk generation, then manage locally

---

## 1. API Access & Authentication

### Official vs Unofficial Access

**Official Status:**
- Suno AI has NO official public API as of January 2026
- All API access is through third-party unofficial services
- After late-2025 settlement with major labels, Suno committed to tighter control over downloads and licensed models

**Risk Assessment:**
- Unofficial APIs are suitable for personal projects, experiments, and prototypes
- For business-critical, production-level applications, the instability and legal ambiguity make them a risky bet
- APIs may break or change without notice
- Legal status for commercial use is unclear

### Authentication Methods

**Method 1: Cookie-Based Authentication** (GitHub implementations)
```python
# Extract cookie from browser
# 1. Navigate to suno.com/create
# 2. Open Developer Tools (F12)
# 3. Network tab → Refresh page
# 4. Find request with __clerk_api_version
# 5. Copy Cookie value

from suno import Suno

client = Suno(
    cookie='YOUR_COOKIE_HERE',
    model_version=ModelVersions.CHIRP_V3_5
)
```

**Method 2: API Key Authentication** (Third-party providers)
```python
import requests

headers = {
    'Authorization': f'Bearer {API_KEY}',
    'Content-Type': 'application/json'
}

response = requests.post(
    'https://api.provider.com/v1/generate',
    headers=headers,
    json=payload
)
```

### Third-Party API Providers

| Provider | Authentication | Pricing | Notes |
|----------|---------------|---------|-------|
| **AIMLAPI** | API Key | ~$0.04/call | Stable, affordable |
| **Lyrica/Suno-API.com** | API Key | $1,250/25k credits | Markets as "official" |
| **Apiframe** | API Key | $19/mo (3k credits) | Free tier: 300 credits |
| **SunoAPI.org** | Bearer Token | ~$0.01/call | 75% cheaper than "official" |
| **Goapiai** | API Key | $0.02/call | 50% cheaper |
| **LaoZhang.ai** | Bearer Token | Custom pricing | Full API wrapper |

---

## 2. Rate Limits & Quotas

### Credit System

**Suno's Credit Model:**
- 1 song generation = ~5 credits (average)
- Extended/continued songs = additional credits
- Free tier: 50 credits/day (~10 songs/day)

**Third-Party API Quotas:**

| Plan Type | Monthly Credits | Songs/Month | Cost |
|-----------|----------------|-------------|------|
| Free | 300 | ~60 | $0 |
| Starter | 3,000 | ~600 | $19 |
| Pro | 10,000 | ~2,000 | Custom |

### Direct Suno Subscription (for comparison)

| Plan | Cost | Credits/Month | Songs/Month |
|------|------|---------------|-------------|
| Free | $0 | 50/day | ~300/month |
| Pro | $10/mo ($8 annual) | 2,500 | ~500 |
| Premier | $30/mo ($24 annual) | 10,000 | ~2,000 |

**Note**: Pro/Premier required for WAV downloads

---

## 3. Music Generation via API

### Available Models

| Model | Quality | Max Duration | Status |
|-------|---------|--------------|--------|
| v3.5 | Good | 2-3 min | Stable |
| v4.0 | Improved | 4 min | Current |
| v4.5 | Studio | 8 min | Latest |

### Python SDK/Library Options

**Option 1: SunoAI (PyPI)**
```bash
pip install SunoAI
```

```python
from suno import Suno, ModelVersions

client = Suno(
    cookie='YOUR_COOKIE_HERE',
    model_version=ModelVersions.CHIRP_V3_5
)

# Generate music
songs = client.generate(
    prompt="A serene ambient soundscape for meditation",
    is_custom=False,
    wait_audio=True
)

# Download
for song in songs:
    file_path = client.download(song=song)
    print(f"Downloaded: {file_path}")
```

**Features:**
- Chirp v3 model support
- Built-in music downloader
- Song information retrieval
- Simple async handling

**Option 2: suno-api (PyPI)**
```bash
pip install suno-api
```

```python
from suno_api import SunoClient

client = SunoClient(api_key='YOUR_API_KEY')

# Generate
result = client.create_song(
    prompt="Ambient meditation music",
    wait_for_completion=True
)

# Check credits
balance = client.get_credits()
print(f"Credits remaining: {balance}")

# Download
client.download_song(result['id'], output_path='meditation.mp3')
```

**Features:**
- 10 credits per call (2 songs)
- Song listing and retrieval
- Credit balance checking
- Download capabilities

**Option 3: Third-Party REST API (sunoapi.org)**
```python
import requests
import time

class SunoAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = 'https://api.sunoapi.org/api/v1'
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }

    def generate_music(self, **options):
        """Generate music with custom parameters"""
        response = requests.post(
            f'{self.base_url}/generate',
            headers=self.headers,
            json=options
        )
        result = response.json()
        if result['code'] != 200:
            raise Exception(f"Generation failed: {result['msg']}")
        return result['data']['taskId']

    def get_task_status(self, task_id):
        """Check generation status"""
        response = requests.get(
            f'{self.base_url}/task/{task_id}',
            headers=self.headers
        )
        return response.json()['data']

    def wait_for_completion(self, task_id, max_wait_time=600):
        """Wait for song to be generated"""
        start_time = time.time()
        while time.time() - start_time < max_wait_time:
            status = self.get_task_status(task_id)
            if status['status'] == 'SUCCESS':
                return status['response']
            elif status['status'] == 'FAILED':
                raise Exception(f"Generation failed: {status.get('error')}")
            time.sleep(5)  # Poll every 5 seconds
        raise TimeoutError("Generation timeout")

    def download_audio(self, audio_url, output_path):
        """Download generated audio file"""
        response = requests.get(audio_url, stream=True)
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        return output_path
```

### Request Format for Meditation Music

**Basic Structure:**
```json
{
  "model": "suno-v4",
  "prompt": "Deep ambient soundscape for meditation",
  "options": {
    "genre": "ambient",
    "tempo": "slow",
    "duration": 60,
    "instrumental": true,
    "custom_params": {
      "bpm": 60,
      "key": "D Major",
      "mood": "peaceful"
    }
  }
}
```

**Structured Prompt Format:**
```
[GENRE: Ambient Electronic]
[BPM: 60]
[Key: D Major]
[Mood: Peaceful, Meditative]
[Instrumentation: Soft Synth Pads, Subtle Piano Echoes, Rain FX]
[Style: No percussion, no vocals, seamless loop]
```

### Parameters for Ambient Meditation Music

**Essential Elements:**

1. **Genre & Style**
   - Ambient, Ambient Electronic, Meditative Ambient, Deep Ambient
   - Specify "no vocals", "instrumental only"

2. **Tempo (BPM)**
   - Sleep: 40-60 BPM
   - Meditation: 60-80 BPM
   - Relaxation: 70-90 BPM

3. **Mood Keywords**
   - Peaceful, Calming, Soothing, Serene, Tranquil
   - Floating, Ethereal, Dreamy, Contemplative

4. **Instrumentation**
   - Soft synth pads, warm drones
   - Tibetan singing bowls, crystal bowls
   - Subtle piano echoes, gentle strings
   - Nature sounds: rain, ocean waves, forest
   - Field recordings, ambient textures

5. **Technical Specifications**
   - "Very slow movement"
   - "No melody focus"
   - "No percussion" or "minimal rhythm"
   - "Seamless loop" (for continuous playback)

### Example Prompts (Tested & Effective)

**Deep Sleep Meditation:**
```
Deep ambient soundscape with warm evolving pads, no melody focus,
no percussion, no vocals, very slow movement, floating and calming
feeling, perfect for sleep and meditation, seamless loop.
```

**Tibetan Bowl Meditation:**
```
Meditation ambient music with Tibetan singing bowls, airy textures,
very slow pace, no rhythm, no vocals, spiritual and peaceful mood,
designed for deep relaxation and sleep, seamless loop.
```

**Nature-Based Relaxation:**
```
Ambient, slow tempo, soothing piano with soft background strings,
gentle rain sounds, forest atmosphere, no vocals, perfect for
relaxation and sleep.
```

**Urban Meditation:**
```
Ambient, Reflective, Sitar, Urban meditation, Lo-fi textures,
Indian classical influence, 60 BPM, no percussion, no vocals.
```

**Manifestation Focus:**
```
[GENRE: Ambient Electronic]
[BPM: 70]
[Key: C Major]
[Mood: Uplifting, Hopeful, Empowering]
[Instrumentation: Warm Synth Pads, Subtle Bells, Gentle Harmonics]
[Style: Evolving, no vocals, positive energy, seamless loop]
```

### Batch Generation Capabilities

**Sequential Generation:**
```python
prompts = [
    "Deep ambient for sleep meditation",
    "Tibetan bowls for mindfulness",
    "Nature sounds for relaxation",
    "Manifestation ambient music",
    "Gratitude meditation soundscape"
]

results = []
for prompt in prompts:
    task_id = api.generate_music(prompt=prompt, model="suno-v4")
    results.append(task_id)
    time.sleep(2)  # Rate limiting

# Wait for all to complete
songs = []
for task_id in results:
    song = api.wait_for_completion(task_id)
    songs.append(song)
```

**Parallel Generation** (if API supports):
```python
import concurrent.futures

def generate_and_download(prompt, index):
    task_id = api.generate_music(prompt=prompt)
    song = api.wait_for_completion(task_id)
    output_path = f"meditation_{index}.mp3"
    api.download_audio(song['audio_url'], output_path)
    return output_path

with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    futures = [
        executor.submit(generate_and_download, p, i)
        for i, p in enumerate(prompts)
    ]
    results = [f.result() for f in futures]
```

---

## 4. Response Handling

### Generation Time

**Synchronous vs Async:**
- Most APIs use **async generation** (webhook/polling model)
- Generation time: 30 seconds - 3 minutes (depends on duration)
- v4.5 model: Faster than v3.5

**Async Workflow:**
```python
# 1. Submit generation request
task_id = api.generate_music(prompt="...", callback_url="https://yourdomain.com/webhook")

# 2. Poll for completion (if no webhook)
while True:
    status = api.get_task_status(task_id)
    if status['status'] == 'SUCCESS':
        audio_url = status['audio_url']
        break
    elif status['status'] == 'FAILED':
        raise Exception(status['error'])
    time.sleep(5)

# 3. Download when ready
api.download_audio(audio_url, 'output.mp3')
```

**Webhook Callback** (recommended for production):
```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def suno_webhook():
    data = request.json
    task_id = data['task_id']
    status = data['status']

    if status == 'SUCCESS':
        audio_url = data['audio_url']
        # Download and process
        download_and_store(audio_url, task_id)

    return {'status': 'ok'}
```

### Audio Format Returned

**MP3 Format (Default):**
- Default for all generations
- Immediately available after generation
- Lossy compression
- File size: ~3-5 MB per minute
- Quality: Good for streaming/YouTube

**WAV Format (Premium):**
- **Only available with Pro/Premier subscriptions**
- Must be explicitly requested (not auto-generated)
- Lossless quality
- File size: ~30-50 MB per minute
- Use for professional/archival purposes

**API Format Specification:**
```python
# Request WAV conversion
api.convert_to_wav(song_id='abc123')

# Or specify in initial request (some providers)
api.generate_music(
    prompt="...",
    output_format="wav"  # Requires Pro/Premier
)
```

**Format Comparison:**

| Format | Availability | Quality | Size (5 min) | Use Case |
|--------|--------------|---------|--------------|----------|
| MP3 | All users | Good | ~15-25 MB | YouTube, streaming |
| WAV | Pro/Premier only | Lossless | ~150-250 MB | Editing, archival |

### Download & Storage

**Direct Download:**
```python
import requests
from pathlib import Path

def download_audio(url, output_path, format='mp3'):
    """Download audio file from Suno API"""
    response = requests.get(url, stream=True)
    response.raise_for_status()

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

    return output_file
```

**Batch Download with Metadata:**
```python
import json
from datetime import datetime

def download_with_metadata(song_data, base_dir='audio/background'):
    """Download song and save metadata"""
    song_id = song_data['id']
    audio_url = song_data['audio_url']

    # Create filename
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{song_id}_{timestamp}.mp3"
    filepath = Path(base_dir) / filename

    # Download audio
    download_audio(audio_url, filepath)

    # Save metadata
    metadata = {
        'id': song_id,
        'prompt': song_data['prompt'],
        'duration': song_data['duration'],
        'model': song_data['model'],
        'created_at': timestamp,
        'file_path': str(filepath)
    }

    metadata_path = filepath.with_suffix('.json')
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)

    return filepath, metadata_path
```

### Error Handling

**Common Errors:**

| Error | Cause | Solution |
|-------|-------|----------|
| 401 Unauthorized | Invalid API key/cookie | Refresh authentication |
| 429 Too Many Requests | Rate limit exceeded | Implement backoff |
| 402 Payment Required | Insufficient credits | Purchase more credits |
| 500 Internal Error | Suno server issue | Retry with exponential backoff |
| 504 Timeout | Generation taking too long | Increase timeout, poll status |

**Robust Error Handling:**
```python
import time
from requests.exceptions import RequestException

class SunoAPIError(Exception):
    pass

def generate_with_retry(api, prompt, max_retries=3):
    """Generate music with exponential backoff retry"""
    for attempt in range(max_retries):
        try:
            task_id = api.generate_music(prompt=prompt)
            song = api.wait_for_completion(task_id, max_wait_time=300)
            return song

        except RequestException as e:
            if attempt == max_retries - 1:
                raise SunoAPIError(f"Failed after {max_retries} attempts: {e}")

            wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
            print(f"Attempt {attempt + 1} failed, retrying in {wait_time}s...")
            time.sleep(wait_time)

        except TimeoutError:
            if attempt == max_retries - 1:
                raise SunoAPIError("Generation timeout after retries")

            print(f"Timeout on attempt {attempt + 1}, retrying...")
            time.sleep(5)
```

---

## 5. Production Usage Best Practices

### Strategy for Meditation Background Music

**Option A: Build a Reusable Library** (Recommended)
```
Approach:
1. Generate 20-30 high-quality ambient tracks upfront
2. Store with metadata (theme, duration, BPM, mood)
3. Reuse across multiple meditation videos
4. Periodically add new tracks (monthly)

Pros:
- No API dependency for video creation
- Consistent quality and style
- Lower long-term costs
- Faster video production

Cons:
- Upfront time investment
- Less variety per video
```

**Option B: Generate Per Video** (Not Recommended)
```
Approach:
1. Generate unique background music for each video
2. Customize to exact script length and theme

Pros:
- Unique music per video
- Perfect length matching

Cons:
- High API costs at scale
- Production bottleneck (30s-3min wait)
- API reliability risk
- Inconsistent quality
```

**Option C: Hybrid Approach**
```
Approach:
1. Maintain library of 10-15 core tracks
2. Generate custom tracks for special videos
3. Extend existing tracks when needed

Pros:
- Balance of efficiency and customization
- Lower costs than full per-video generation
- Flexibility for special content

Cons:
- Some complexity in track management
```

### Building a Music Library Programmatically

**Library Structure:**
```
audio/background/
├── library/
│   ├── sleep/
│   │   ├── sleep_deep_ambient_01.mp3
│   │   ├── sleep_deep_ambient_01.json
│   │   ├── sleep_ocean_waves_01.mp3
│   │   └── sleep_ocean_waves_01.json
│   ├── meditation/
│   │   ├── meditation_tibetan_bowls_01.mp3
│   │   └── meditation_tibetan_bowls_01.json
│   ├── manifestation/
│   └── gratitude/
└── library_index.json
```

**Generation Script:**
```python
#!/usr/bin/env python3
"""
Build meditation music library using Suno API
"""

import json
from pathlib import Path
from suno_api import SunoAPI

# Library configuration
LIBRARY_CONFIG = {
    'sleep': [
        {
            'name': 'deep_ambient_01',
            'prompt': 'Deep ambient soundscape with warm evolving pads, no melody focus, no percussion, no vocals, very slow movement, floating and calming feeling, perfect for sleep and meditation, seamless loop.',
            'duration': 300,  # 5 minutes
            'bpm': 50
        },
        {
            'name': 'ocean_waves_01',
            'prompt': 'Gentle ocean waves with soft ambient pads, no percussion, no vocals, peaceful and calming, perfect for deep sleep, seamless loop.',
            'duration': 600,  # 10 minutes
            'bpm': 55
        },
        # Add more sleep tracks...
    ],
    'meditation': [
        {
            'name': 'tibetan_bowls_01',
            'prompt': 'Meditation ambient music with Tibetan singing bowls, airy textures, very slow pace, no rhythm, no vocals, spiritual and peaceful mood, designed for deep relaxation and sleep, seamless loop.',
            'duration': 600,
            'bpm': 60
        },
        # Add more meditation tracks...
    ],
    'manifestation': [
        # Manifestation-themed tracks...
    ],
    'gratitude': [
        # Gratitude-themed tracks...
    ]
}

def build_library(api, base_dir='audio/background/library'):
    """Generate complete music library"""
    base_path = Path(base_dir)
    index = {}

    for category, tracks in LIBRARY_CONFIG.items():
        category_path = base_path / category
        category_path.mkdir(parents=True, exist_ok=True)

        print(f"\n=== Generating {category.upper()} tracks ===")
        index[category] = []

        for track_config in tracks:
            print(f"Generating: {track_config['name']}...")

            try:
                # Generate
                song = generate_with_retry(
                    api,
                    prompt=track_config['prompt'],
                    duration=track_config['duration']
                )

                # Download
                filename = f"{track_config['name']}.mp3"
                filepath = category_path / filename
                api.download_audio(song['audio_url'], filepath)

                # Save metadata
                metadata = {
                    'name': track_config['name'],
                    'category': category,
                    'prompt': track_config['prompt'],
                    'duration': track_config['duration'],
                    'bpm': track_config['bpm'],
                    'suno_id': song['id'],
                    'file_path': str(filepath),
                    'generated_at': datetime.now().isoformat()
                }

                metadata_path = filepath.with_suffix('.json')
                with open(metadata_path, 'w') as f:
                    json.dump(metadata, f, indent=2)

                index[category].append(metadata)
                print(f"✓ Saved: {filepath}")

            except Exception as e:
                print(f"✗ Failed: {track_config['name']} - {e}")
                continue

    # Save library index
    index_path = base_path / 'library_index.json'
    with open(index_path, 'w') as f:
        json.dump(index, f, indent=2)

    print(f"\n✓ Library index saved: {index_path}")
    return index

if __name__ == '__main__':
    api = SunoAPI(api_key='YOUR_API_KEY')
    build_library(api)
```

**Library Selection Logic:**
```python
def select_background_music(script_theme, script_duration):
    """Select appropriate background music from library"""
    with open('audio/background/library/library_index.json') as f:
        library = json.load(f)

    # Map meditation theme to music category
    theme_mapping = {
        'sleep': 'sleep',
        'manifestation': 'manifestation',
        'gratitude': 'gratitude',
        'mindfulness': 'meditation',
        'relaxation': 'meditation'
    }

    category = theme_mapping.get(script_theme, 'meditation')
    tracks = library.get(category, [])

    # Find track with duration >= script duration
    suitable_tracks = [
        t for t in tracks
        if t['duration'] >= script_duration
    ]

    if not suitable_tracks:
        # Fall back to longest available
        suitable_tracks = sorted(tracks, key=lambda t: t['duration'], reverse=True)

    # Return first match (or implement more sophisticated selection)
    return suitable_tracks[0] if suitable_tracks else None
```

### Reusing Tracks vs Generating New

**When to Reuse:**
- Standard meditation videos (sleep, mindfulness, relaxation)
- Similar themes and durations
- Building content library quickly
- Cost optimization

**When to Generate New:**
- Special/premium content
- Specific cultural themes (e.g., Japanese Zen, Indian meditation)
- Unique collaborations
- Testing new meditation styles

**Hybrid Strategy:**
```python
def get_background_music(script_data, force_new=False):
    """Get background music - reuse library or generate new"""

    if not force_new:
        # Try library first
        track = select_background_music(
            script_data['theme'],
            script_data['duration']
        )
        if track:
            print(f"Using library track: {track['name']}")
            return track['file_path']

    # Generate new if needed
    print("Generating custom track...")
    prompt = create_music_prompt(script_data)
    song = api.generate_music(prompt=prompt)

    # Download and save to library
    filepath = save_to_library(song, script_data)
    return filepath
```

### Cost Optimization Strategies

**1. Build Core Library Upfront**
```
Initial investment: 30 tracks × $0.02 = $0.60
Ongoing: ~5 new tracks/month × $0.02 = $0.10/month

vs.

Per-video generation: 100 videos × $0.02 = $2.00
```

**2. Extend Tracks Instead of Generating**
```python
# Cheaper: Extend existing 5min track to 10min
api.extend_audio(song_id='existing_track', duration=600)
# Cost: ~1 generation

# vs. Generate new 10min track from scratch
# Cost: ~2 generations (more expensive)
```

**3. Use Free Tier for Testing**
```
Free tier: 300 credits = ~60 songs
Use for:
- Testing prompts
- Quality evaluation
- Building initial library
Then switch to paid for production
```

**4. Batch Generation During Off-Peak**
```python
# Generate in batches to optimize quota usage
def batch_generate_library(configs, daily_limit=50):
    """Generate tracks in batches respecting daily limits"""
    for i, config in enumerate(configs):
        if i > 0 and i % daily_limit == 0:
            print("Daily limit reached, waiting 24 hours...")
            time.sleep(86400)  # Wait 24 hours

        generate_track(config)
```

**5. Smart Caching**
```python
import hashlib

def get_or_generate_music(prompt, duration):
    """Cache generated music by prompt hash"""
    prompt_hash = hashlib.md5(prompt.encode()).hexdigest()
    cache_file = f"cache/{prompt_hash}.mp3"

    if os.path.exists(cache_file):
        print(f"Using cached track: {prompt_hash}")
        return cache_file

    # Generate new
    song = api.generate_music(prompt=prompt, duration=duration)
    api.download_audio(song['audio_url'], cache_file)
    return cache_file
```

---

## 6. Complete Python Implementation

### Full Production-Ready Code

```python
#!/usr/bin/env python3
"""
Suno API Integration for Meditation Music Generation
Production-ready implementation with error handling and retry logic
"""

import os
import time
import json
import hashlib
import requests
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, List
from dataclasses import dataclass
from requests.exceptions import RequestException

# ============================================================================
# Configuration
# ============================================================================

@dataclass
class SunoConfig:
    """Configuration for Suno API"""
    api_key: str
    base_url: str = 'https://api.sunoapi.org/api/v1'
    max_retries: int = 3
    retry_delay: int = 2
    timeout: int = 300
    output_dir: str = 'audio/background'

# ============================================================================
# Custom Exceptions
# ============================================================================

class SunoAPIError(Exception):
    """Base exception for Suno API errors"""
    pass

class SunoAuthError(SunoAPIError):
    """Authentication error"""
    pass

class SunoGenerationError(SunoAPIError):
    """Generation error"""
    pass

class SunoTimeoutError(SunoAPIError):
    """Timeout error"""
    pass

# ============================================================================
# Main API Client
# ============================================================================

class SunoAPI:
    """
    Production-ready Suno API client for meditation music generation
    """

    def __init__(self, config: SunoConfig):
        self.config = config
        self.headers = {
            'Authorization': f'Bearer {config.api_key}',
            'Content-Type': 'application/json'
        }

    def generate_music(
        self,
        prompt: str,
        duration: int = 300,
        model: str = 'suno-v4',
        instrumental: bool = True,
        **kwargs
    ) -> str:
        """
        Generate music and return task ID

        Args:
            prompt: Music generation prompt
            duration: Desired duration in seconds
            model: Suno model version (v3.5, v4, v4.5)
            instrumental: Whether to generate instrumental only

        Returns:
            task_id: ID for tracking generation
        """
        payload = {
            'model': model,
            'prompt': prompt,
            'options': {
                'duration': duration,
                'instrumental': instrumental,
                **kwargs
            }
        }

        try:
            response = requests.post(
                f'{self.config.base_url}/generate',
                headers=self.headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()

            result = response.json()
            if result.get('code') != 200:
                raise SunoGenerationError(f"Generation failed: {result.get('msg')}")

            task_id = result['data']['taskId']
            print(f"✓ Generation started: {task_id}")
            return task_id

        except RequestException as e:
            if e.response and e.response.status_code == 401:
                raise SunoAuthError("Invalid API key")
            raise SunoGenerationError(f"Request failed: {e}")

    def get_task_status(self, task_id: str) -> Dict:
        """
        Check generation task status

        Args:
            task_id: Task ID from generate_music()

        Returns:
            Status dictionary with 'status', 'audio_url', etc.
        """
        try:
            response = requests.get(
                f'{self.config.base_url}/task/{task_id}',
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()

            result = response.json()
            return result['data']

        except RequestException as e:
            raise SunoAPIError(f"Status check failed: {e}")

    def wait_for_completion(self, task_id: str) -> Dict:
        """
        Wait for generation to complete

        Args:
            task_id: Task ID to monitor

        Returns:
            Completed song data with audio_url
        """
        start_time = time.time()
        poll_interval = 5

        while time.time() - start_time < self.config.timeout:
            try:
                status = self.get_task_status(task_id)

                if status['status'] == 'SUCCESS':
                    print(f"✓ Generation complete: {task_id}")
                    return status['response']

                elif status['status'] == 'FAILED':
                    error = status.get('error', 'Unknown error')
                    raise SunoGenerationError(f"Generation failed: {error}")

                # Still processing
                elapsed = int(time.time() - start_time)
                print(f"⏳ Generating... {elapsed}s elapsed")
                time.sleep(poll_interval)

            except SunoGenerationError:
                raise
            except Exception as e:
                print(f"⚠ Status check error: {e}, retrying...")
                time.sleep(poll_interval)

        raise SunoTimeoutError(f"Generation timeout after {self.config.timeout}s")

    def download_audio(self, url: str, output_path: Path) -> Path:
        """
        Download audio file from URL

        Args:
            url: Audio file URL
            output_path: Local file path to save

        Returns:
            Path to downloaded file
        """
        try:
            response = requests.get(url, stream=True, timeout=60)
            response.raise_for_status()

            output_path.parent.mkdir(parents=True, exist_ok=True)

            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)

            file_size = output_path.stat().st_size / (1024 * 1024)  # MB
            print(f"✓ Downloaded: {output_path} ({file_size:.2f} MB)")
            return output_path

        except RequestException as e:
            raise SunoAPIError(f"Download failed: {e}")

    def generate_with_retry(
        self,
        prompt: str,
        duration: int = 300,
        **kwargs
    ) -> Dict:
        """
        Generate music with automatic retry on failure

        Args:
            prompt: Music generation prompt
            duration: Desired duration in seconds

        Returns:
            Song data dictionary
        """
        for attempt in range(self.config.max_retries):
            try:
                task_id = self.generate_music(prompt, duration, **kwargs)
                song = self.wait_for_completion(task_id)
                return song

            except SunoTimeoutError:
                if attempt == self.config.max_retries - 1:
                    raise
                print(f"⚠ Timeout on attempt {attempt + 1}, retrying...")
                time.sleep(self.config.retry_delay)

            except SunoGenerationError as e:
                if attempt == self.config.max_retries - 1:
                    raise
                wait_time = self.config.retry_delay * (2 ** attempt)
                print(f"⚠ Attempt {attempt + 1} failed: {e}")
                print(f"  Retrying in {wait_time}s...")
                time.sleep(wait_time)

        raise SunoAPIError(f"Failed after {self.config.max_retries} attempts")

    def get_credits(self) -> int:
        """Get remaining API credits"""
        try:
            response = requests.get(
                f'{self.config.base_url}/credits',
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()
            return response.json()['data']['credits']
        except Exception as e:
            print(f"⚠ Could not fetch credits: {e}")
            return -1

# ============================================================================
# High-Level Music Generation Functions
# ============================================================================

def create_meditation_prompt(
    theme: str,
    duration: int,
    bpm: int = 60,
    include_nature: bool = False
) -> str:
    """
    Create optimized prompt for meditation music

    Args:
        theme: 'sleep', 'meditation', 'manifestation', 'gratitude'
        duration: Duration in seconds
        bpm: Beats per minute (40-80 recommended)
        include_nature: Include nature sounds

    Returns:
        Formatted prompt string
    """
    base_prompts = {
        'sleep': {
            'mood': 'deeply calming, peaceful, sleep-inducing',
            'instrumentation': 'warm evolving pads, soft drones',
            'style': 'very slow movement, no melody focus'
        },
        'meditation': {
            'mood': 'serene, contemplative, mindful',
            'instrumentation': 'Tibetan singing bowls, soft synth pads',
            'style': 'gentle, flowing, meditative'
        },
        'manifestation': {
            'mood': 'uplifting, hopeful, empowering',
            'instrumentation': 'warm synth pads, subtle bells, gentle harmonics',
            'style': 'evolving, positive energy'
        },
        'gratitude': {
            'mood': 'warm, appreciative, heart-opening',
            'instrumentation': 'soft piano, gentle strings, ambient pads',
            'style': 'flowing, emotionally resonant'
        }
    }

    config = base_prompts.get(theme, base_prompts['meditation'])

    nature_sounds = ""
    if include_nature:
        nature_options = ['gentle rain', 'ocean waves', 'forest atmosphere', 'soft wind']
        nature_sounds = f", {nature_options[hash(theme) % len(nature_options)]}"

    prompt = f"""
[GENRE: Ambient Electronic]
[BPM: {bpm}]
[Mood: {config['mood']}]
[Instrumentation: {config['instrumentation']}{nature_sounds}]
[Style: {config['style']}, no percussion, no vocals, seamless loop, instrumental only]
[Duration: {duration}s]
    """.strip()

    return prompt

def generate_meditation_track(
    api: SunoAPI,
    theme: str,
    duration: int = 300,
    output_name: Optional[str] = None,
    save_metadata: bool = True
) -> Path:
    """
    Generate and download a meditation track

    Args:
        api: SunoAPI instance
        theme: Meditation theme
        duration: Duration in seconds
        output_name: Custom output filename (without extension)
        save_metadata: Whether to save metadata JSON

    Returns:
        Path to downloaded audio file
    """
    # Create prompt
    prompt = create_meditation_prompt(theme, duration)
    print(f"\n=== Generating {theme.upper()} track ({duration}s) ===")
    print(f"Prompt: {prompt[:100]}...")

    # Generate
    song = api.generate_with_retry(prompt, duration)

    # Create output filename
    if output_name is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_name = f"{theme}_{timestamp}"

    # Download
    output_dir = Path(api.config.output_dir) / theme
    output_path = output_dir / f"{output_name}.mp3"
    api.download_audio(song['audio_url'], output_path)

    # Save metadata
    if save_metadata:
        metadata = {
            'theme': theme,
            'duration': duration,
            'prompt': prompt,
            'suno_id': song.get('id'),
            'generated_at': datetime.now().isoformat(),
            'file_path': str(output_path)
        }

        metadata_path = output_path.with_suffix('.json')
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        print(f"✓ Metadata saved: {metadata_path}")

    return output_path

# ============================================================================
# Library Building Functions
# ============================================================================

def build_music_library(
    api: SunoAPI,
    themes: List[str] = ['sleep', 'meditation', 'manifestation', 'gratitude'],
    tracks_per_theme: int = 3,
    durations: List[int] = [300, 600, 1200]  # 5min, 10min, 20min
) -> Dict:
    """
    Build a complete music library

    Args:
        api: SunoAPI instance
        themes: List of meditation themes
        tracks_per_theme: Number of tracks per theme
        durations: List of duration options

    Returns:
        Library index dictionary
    """
    library = {}

    for theme in themes:
        print(f"\n{'='*60}")
        print(f"Building {theme.upper()} library")
        print(f"{'='*60}")

        library[theme] = []

        for i in range(tracks_per_theme):
            duration = durations[i % len(durations)]
            track_name = f"{theme}_{i+1:02d}"

            try:
                filepath = generate_meditation_track(
                    api,
                    theme,
                    duration,
                    output_name=track_name
                )

                library[theme].append({
                    'name': track_name,
                    'duration': duration,
                    'file_path': str(filepath)
                })

                # Rate limiting
                time.sleep(2)

            except Exception as e:
                print(f"✗ Failed to generate {track_name}: {e}")
                continue

    # Save library index
    index_path = Path(api.config.output_dir) / 'library_index.json'
    with open(index_path, 'w') as f:
        json.dump(library, f, indent=2)

    print(f"\n{'='*60}")
    print(f"✓ Library complete: {index_path}")
    print(f"{'='*60}")

    return library

# ============================================================================
# Example Usage
# ============================================================================

def main():
    """Example usage of Suno API for meditation music"""

    # Initialize API
    config = SunoConfig(
        api_key=os.getenv('SUNO_API_KEY'),
        output_dir='audio/background'
    )
    api = SunoAPI(config)

    # Check credits
    credits = api.get_credits()
    print(f"Available credits: {credits}")

    # Example 1: Generate single track
    print("\n=== Example 1: Single Track ===")
    track = generate_meditation_track(
        api,
        theme='sleep',
        duration=300,  # 5 minutes
        output_name='sleep_deep_ambient'
    )
    print(f"Generated: {track}")

    # Example 2: Build library
    print("\n=== Example 2: Build Library ===")
    library = build_music_library(
        api,
        themes=['sleep', 'meditation'],
        tracks_per_theme=2,
        durations=[300, 600]
    )

    print("\nLibrary summary:")
    for theme, tracks in library.items():
        print(f"  {theme}: {len(tracks)} tracks")

if __name__ == '__main__':
    main()
```

### Usage Instructions

**1. Installation:**
```bash
pip install requests
```

**2. Set API Key:**
```bash
export SUNO_API_KEY='your_api_key_here'
```

**3. Generate Single Track:**
```python
from suno_integration import SunoAPI, SunoConfig, generate_meditation_track

config = SunoConfig(api_key='your_key')
api = SunoAPI(config)

track = generate_meditation_track(
    api,
    theme='sleep',
    duration=600,
    output_name='sleep_ocean_waves'
)
```

**4. Build Library:**
```python
from suno_integration import build_music_library

library = build_music_library(
    api,
    themes=['sleep', 'meditation', 'manifestation'],
    tracks_per_theme=3
)
```

---

## 7. Limitations & Workarounds

### Current Limitations

| Limitation | Impact | Workaround |
|------------|--------|------------|
| **No Official API** | Reliability concerns | Use multiple providers as fallback |
| **Generation Time** | 30s-3min wait | Build library upfront, use async |
| **WAV Only for Paid** | No lossless on free tier | MP3 sufficient for YouTube |
| **Rate Limits** | Can't bulk generate instantly | Batch over time, use webhooks |
| **Cookie Expiration** | Auth breaks periodically | Refresh cookies, use API key providers |
| **No Direct Duration Control** | May generate longer/shorter | Request slightly longer, trim if needed |
| **Quality Variance** | Inconsistent results | Generate multiple, select best |
| **No Seamless Looping Guarantee** | May have abrupt endings | Test loops, extend if needed |

### Workarounds

**Reliability:**
```python
# Multi-provider fallback
PROVIDERS = [
    {'name': 'sunoapi.org', 'api_key': 'key1'},
    {'name': 'apiframe.ai', 'api_key': 'key2'},
    {'name': 'aimlapi.com', 'api_key': 'key3'}
]

def generate_with_fallback(prompt, duration):
    for provider in PROVIDERS:
        try:
            api = SunoAPI(SunoConfig(
                api_key=provider['api_key'],
                base_url=provider['base_url']
            ))
            return api.generate_with_retry(prompt, duration)
        except Exception as e:
            print(f"Provider {provider['name']} failed: {e}")
            continue

    raise Exception("All providers failed")
```

**Quality Control:**
```python
def generate_best_of_n(api, prompt, n=3):
    """Generate n tracks, return best quality"""
    tracks = []
    for i in range(n):
        try:
            track = api.generate_with_retry(prompt)
            tracks.append(track)
        except:
            continue

    # Let user select or implement auto-quality check
    print(f"Generated {len(tracks)} variants, select best:")
    for i, track in enumerate(tracks):
        print(f"{i+1}. {track['audio_url']}")

    selection = int(input("Select (1-{}): ".format(len(tracks))))
    return tracks[selection - 1]
```

**Duration Matching:**
```python
import subprocess

def trim_to_duration(audio_file, target_duration):
    """Trim audio to exact duration using ffmpeg"""
    output_file = audio_file.replace('.mp3', '_trimmed.mp3')

    subprocess.run([
        'ffmpeg', '-i', audio_file,
        '-t', str(target_duration),
        '-acodec', 'copy',
        output_file
    ])

    return output_file
```

---

## 8. Cost Analysis

### Pricing Comparison

**API vs Manual Web Interface:**

| Method | Setup | Per Track | 100 Tracks | Notes |
|--------|-------|-----------|------------|-------|
| **Web (Free)** | $0 | $0 | $0 | 10 songs/day limit |
| **Web (Pro)** | $10/mo | ~$0.02 | ~$2 | 500 songs/month |
| **API (Third-party)** | $19/mo | ~$0.006 | ~$0.60 | 3000 credits/month |
| **API (Pay-per-use)** | $0 | ~$0.02 | ~$2 | No monthly fee |

**Library Building Cost (One-time):**
```
30 tracks (comprehensive library):
- Via API: 30 × $0.02 = $0.60
- Via Pro subscription: Included in $10/month

Ongoing (5 new tracks/month):
- Via API: 5 × $0.02 = $0.10/month
- Via Pro subscription: Included
```

**Per-Video Generation Cost:**
```
100 videos × $0.02 per track = $2.00/month

vs.

Library approach: $0.60 one-time + $0.10/month ongoing
After 10 months: $1.50 total vs. $20 per-video
```

### Recommended Plan

**For YouTube Meditation Channel:**

1. **Initial Setup** (Month 1)
   - Subscribe to Pro ($10) or use API credits ($19 for 3000 credits)
   - Generate 30-50 track library
   - Cost: $10-19

2. **Ongoing** (Month 2+)
   - Use library for 90% of videos
   - Generate 5 new/custom tracks per month
   - API pay-per-use: ~$0.10/month
   - Or keep Pro if generating >25 tracks/month

**Break-even Analysis:**
- Library approach pays off after ~20 videos
- Recommended for channels publishing >10 videos/month

---

## 9. Alternatives to Consider

### Other Music Generation APIs

| Service | API Available | Pricing | Quality | Best For |
|---------|--------------|---------|---------|----------|
| **Suno AI** | Unofficial | ~$0.02/track | Excellent | Ambient, meditation |
| **Udio** | No official API | Unknown | Excellent | Music with structure |
| **MusicGen (Meta)** | Open source | Free | Good | Self-hosted |
| **AIVA** | Yes | $11-33/mo | Good | Orchestral, classical |
| **Soundraw** | Yes | $16.99/mo | Good | Royalty-free library |
| **Mubert** | Yes | API access | Good | Real-time generation |

### Recommendation

**Best for Meditation Music:**
1. **Suno AI** (via unofficial API) - Best quality for ambient
2. **MusicGen** (self-hosted) - Free, full control
3. **Royalty-free libraries** - Instant, predictable

**Production Strategy:**
- Start with Suno to build initial library (30 tracks)
- Supplement with royalty-free ambient tracks
- Consider MusicGen for unlimited free generation (requires technical setup)

---

## 10. Conclusion

### Summary

- **No official Suno API exists** - all access is via third-party unofficial providers
- **API access is viable** for building music libraries programmatically
- **Cost-effective** when building reusable library vs. per-video generation
- **Quality is excellent** for ambient meditation music
- **Reliability concerns** require multi-provider fallback strategy

### Recommended Implementation

**Phase 1: Library Building** (Week 1)
1. Subscribe to API provider or use free tier for testing
2. Generate 30 core tracks across themes (sleep, meditation, manifestation, gratitude)
3. Test quality and select best tracks
4. Store with metadata for easy selection

**Phase 2: Integration** (Week 2)
1. Implement track selection logic based on script theme/duration
2. Add background music to video creation pipeline
3. Monitor reuse patterns

**Phase 3: Optimization** (Ongoing)
1. Generate 3-5 new tracks monthly for variety
2. A/B test music impact on watch time
3. Expand library based on content needs

### Next Steps

1. **Test API provider** - Sign up for free tier, generate test tracks
2. **Evaluate quality** - Compare Suno vs. alternatives for meditation use case
3. **Build prototype library** - Generate 5-10 tracks to validate approach
4. **Integrate with pipeline** - Add to video creation workflow
5. **Monitor costs** - Track generation costs vs. value

---

## Sources

- [GitHub - gcui-art/suno-api](https://github.com/gcui-art/suno-api)
- [SunoAPI.org - Most Stable and Pricing Affordable AI Music API](https://sunoapi.org/)
- [AIMLAPI - Suno AI API](https://aimlapi.com/suno-ai-api)
- [Lyrica API - Official Suno AI Music Generation API](https://suno-api.com/)
- [Suno API Documentation](https://docs.sunoapi.org/)
- [SunoAI Python Package (PyPI)](https://pypi.org/project/SunoAI/)
- [suno-api Python Package (PyPI)](https://pypi.org/project/suno-api/)
- [LaoZhang AI - Ultimate Guide to Suno API in 2025](https://blog.laozhang.ai/ai-tools/ultimate-guide-suno-api-2025/)
- [LaoZhang AI - Suno API Pricing Comparison](https://blog.laozhang.ai/api-services/suno-api-pricing-comparison/)
- [Suno Official Pricing](https://suno.com/pricing)
- [How to Prompt Suno - Prompting AI Music](https://howtopromptsuno.com/)
- [Jack Righteous - Create Relaxing Ambient Music with SUNO AI](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/create-relaxing-ambient-music-suno-ai)
- [Medium - Complete List of Prompts & Styles for Suno AI Music (2026)](https://travisnicholson.medium.com/complete-list-of-prompts-styles-for-suno-ai-music-2024-33ecee85f180)
- [Medium - 10 Peaceful & Ambient Music Prompts for Suno AI](https://medium.com/@walidrhazzal01/10-peaceful-ambient-music-prompts-for-suno-ai-no-lyrics-sleep-deep-calm-9cdd39c64334)
- [Apiframe - Suno API for AI Music Generation](https://apiframe.ai/suno-api-for-ai-music-generation)
- [Suno API - Convert to WAV Format](https://docs.sunoapi.org/suno-api/convert-to-wav-format)
- [GitHub - Malith-Rukshan/Suno-API](https://github.com/Malith-Rukshan/Suno-API)
- [Suno API Quick Start](https://docs.sunoapi.org/suno-api/quickstart)

---

**Document Version**: 1.0
**Last Updated**: 2026-01-26
**Next Review**: Before production implementation
