# Video Assembly Architecture for Meditation Content Pipeline

**Last Updated:** 2026-01-25
**Purpose:** Complete technical architecture for assembling meditation videos from voice, music, and images

---

## Table of Contents

1. [Pipeline Overview](#pipeline-overview)
2. [Audio Mixing Architecture](#audio-mixing-architecture)
3. [Video Assembly Architecture](#video-assembly-architecture)
4. [Complete Pipeline Steps](#complete-pipeline-steps)
5. [Technical Stack](#technical-stack)
6. [Quality Settings & Standards](#quality-settings--standards)
7. [Batch Processing Architecture](#batch-processing-architecture)
8. [File Structure & Storage](#file-structure--storage)
9. [Code Examples](#code-examples)
10. [Troubleshooting](#troubleshooting)

---

## Pipeline Overview

### Complete Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                      MEDITATION VIDEO PIPELINE                   │
└─────────────────────────────────────────────────────────────────┘

STEP 1: VOICE GENERATION
┌──────────────────┐
│  11 Labs API     │ → voice_raw.mp3 (with timing markers)
│  Voice Synthesis │
└──────────────────┘

STEP 2: BACKGROUND MUSIC
┌──────────────────┐
│  Music Library   │ → background_music.mp3
│  or Suno API     │
└──────────────────┘

STEP 3: AUDIO MIXING
┌──────────────────┐
│  PyDub / FFmpeg  │ → mixed_audio.mp3
│  - Normalize     │    - Voice: -14 LUFS
│  - Volume Balance│    - Music: -30 to -35 dB (quiet background)
│  - Fade in/out   │    - Fade in: 2-3s
│  - Mix tracks    │    - Fade out: 5-8s
└──────────────────┘

STEP 4: VIDEO ASSEMBLY
┌──────────────────┐
│  FFmpeg          │ → final_video.mp4
│  Image + Audio   │    - 1920x1080 (16:9)
│  → MP4           │    - H.264, AAC
│                  │    - Optimized for YouTube
└──────────────────┘

STEP 5: METADATA & UPLOAD
┌──────────────────┐
│  YouTube API     │ → Published Video
│  Upload + Meta   │    - Title, description, tags
│                  │    - Custom thumbnail
└──────────────────┘
```

---

## Audio Mixing Architecture

### 1. Volume Balancing for Meditation Content

**Target Levels:**
- **Voice:** Primary content at -14 LUFS (integrated loudness)
- **Background Music:** -30 to -35 dB relative to voice (subtle, non-distracting)
- **True Peak:** -1 dBTP (prevents clipping)

**Why -14 LUFS for Voice?**
- Industry standard for YouTube, Spotify, and most streaming platforms
- Provides comfortable listening experience without fatigue
- Maintains dynamic range suitable for meditation content
- Avoids aggressive compression ("loudness wars")

**Why -30 to -35 dB for Music?**
- Music should be barely audible, creating ambiance without competing with voice
- Meditation listeners focus on voice guidance, not music
- Allows voice clarity and intelligibility

### 2. Audio Mixing Methods

#### Option A: FFmpeg (Command-line, Fast)

**Basic Voice + Music Mix:**
```bash
ffmpeg -i voice.mp3 -i music.mp3 \
  -filter_complex "[0:a]volume=1.0[voice];[1:a]volume=0.15[music];[voice][music]amix=inputs=2:duration=first" \
  -c:a aac -b:a 192k mixed_audio.mp3
```

**With Fade In/Out for Music:**
```bash
ffmpeg -i voice.mp3 -i music.mp3 \
  -filter_complex "\
    [0:a]volume=1.0[voice];\
    [1:a]afade=t=in:st=0:d=3,afade=t=out:st=595:d=5,volume=0.15[music];\
    [voice][music]amix=inputs=2:duration=first" \
  -c:a aac -b:a 192k mixed_audio.mp3
```

**Parameters Explained:**
- `afade=t=in:st=0:d=3` → Fade in starting at 0s for 3 seconds
- `afade=t=out:st=595:d=5` → Fade out starting at 595s (for 10min video) for 5 seconds
- `volume=0.15` → Music at 15% volume (approximately -35 dB)
- `amix=inputs=2:duration=first` → Mix 2 inputs, use duration of first (voice)
- `-b:a 192k` → Audio bitrate 192kbps (high quality)

**With Normalization:**
```bash
ffmpeg -i voice.mp3 -i music.mp3 \
  -filter_complex "\
    [0:a]loudnorm=I=-14:TP=-1:LRA=11[voice];\
    [1:a]afade=t=in:st=0:d=3,afade=t=out:st=595:d=5,volume=0.15[music];\
    [voice][music]amix=inputs=2:duration=first:normalize=0" \
  -c:a aac -b:a 192k mixed_audio.mp3
```

**Parameters:**
- `loudnorm=I=-14:TP=-1:LRA=11` → Normalize to -14 LUFS integrated, -1 dBTP true peak, 11 LU loudness range

#### Option B: PyDub (Python, More Control)

**Installation:**
```bash
pip install pydub
# Also requires ffmpeg to be installed
sudo apt-get install ffmpeg  # Linux
brew install ffmpeg          # macOS
```

**Basic Mixing Example:**
```python
from pydub import AudioSegment
from pydub.effects import normalize

# Load audio files
voice = AudioSegment.from_mp3("voice.mp3")
music = AudioSegment.from_mp3("background_music.mp3")

# Normalize voice to -14 LUFS equivalent
# Note: PyDub's normalize() brings max to 0 dBFS, so we adjust to -14 dBFS
voice_normalized = normalize(voice)
target_dBFS = -14.0
change_in_dBFS = target_dBFS - voice_normalized.dBFS
voice_normalized = voice_normalized.apply_gain(change_in_dBFS)

# Reduce music volume (to approximately -35 dB relative to voice)
music_quiet = music - 35  # Reduce by 35 dB

# Match music length to voice length
if len(music) < len(voice):
    # Loop music if needed
    repeats = (len(voice) // len(music)) + 1
    music_quiet = music_quiet * repeats
    music_quiet = music_quiet[:len(voice)]
else:
    # Trim music to voice length
    music_quiet = music_quiet[:len(voice)]

# Apply fade in/out to music
music_faded = music_quiet.fade_in(3000).fade_out(5000)  # 3s in, 5s out

# Mix voice and music
mixed = voice_normalized.overlay(music_faded)

# Export
mixed.export("mixed_audio.mp3", format="mp3", bitrate="192k")
```

**Advanced Mixing with Dynamic Ducking:**
```python
from pydub import AudioSegment
from pydub.effects import normalize, compress_dynamic_range
import numpy as np

def create_meditation_mix(voice_path, music_path, output_path):
    """
    Create professional meditation audio mix with:
    - Voice normalization to -14 LUFS
    - Background music at -35 dB
    - Music fade in/out
    - Optional ducking (music quieter when voice speaks)
    """
    # Load files
    voice = AudioSegment.from_file(voice_path)
    music = AudioSegment.from_file(music_path)

    # Normalize voice
    voice_normalized = normalize(voice)
    target_dBFS = -14.0
    change = target_dBFS - voice_normalized.dBFS
    voice_normalized = voice_normalized.apply_gain(change)

    # Process music
    music_quiet = music - 35  # -35 dB quieter

    # Match lengths (loop or trim)
    if len(music) < len(voice):
        repeats = (len(voice) // len(music)) + 1
        music_quiet = music_quiet * repeats
    music_quiet = music_quiet[:len(voice)]

    # Fade in/out
    fade_in_ms = 3000   # 3 seconds
    fade_out_ms = 5000  # 5 seconds
    music_faded = music_quiet.fade_in(fade_in_ms).fade_out(fade_out_ms)

    # Mix
    mixed = voice_normalized.overlay(music_faded)

    # Export with high quality
    mixed.export(
        output_path,
        format="mp3",
        bitrate="192k",
        parameters=["-q:a", "0"]  # Highest quality VBR
    )

    return output_path

# Usage
create_meditation_mix("voice.mp3", "music.mp3", "mixed_audio.mp3")
```

### 3. Audio Normalization Standards

**LUFS (Loudness Units relative to Full Scale):**

| Platform | Target LUFS | True Peak | Notes |
|----------|-------------|-----------|-------|
| YouTube | -14 LUFS | -1 dBTP | Recommended for meditation content |
| Spotify | -14 LUFS | -1 dBTP | Standard across platforms |
| Apple Music | -16 LUFS | -1 dBTP | Slightly quieter |
| Tidal | -14 LUFS | -1 dBTP | Standard |

**For Meditation Videos:**
- **Target:** -14 LUFS integrated loudness
- **True Peak:** -1 dBTP (prevents digital clipping)
- **Loudness Range (LRA):** 8-12 LU (maintains dynamic range)
- **Avoid aggressive compression** - meditation should be calming, not fatiguing

### 4. Fade In/Out Timing

**Music Fade In:**
- **Duration:** 2-3 seconds
- **Start:** 0 seconds (beginning of track)
- **Purpose:** Gentle introduction, not jarring

**Music Fade Out:**
- **Duration:** 5-8 seconds
- **Start:** (Total Duration - Fade Duration)
- **Purpose:** Gradual ending for peaceful conclusion

**Voice (Optional):**
- Typically no fade for meditation guidance
- Voice should start and end cleanly
- Final "thank you" or outro can have subtle 1-2s fade

---

## Video Assembly Architecture

### 1. Static Image + Audio → Video (FFmpeg)

**Basic Command:**
```bash
ffmpeg -loop 1 -i cover_image.png -i mixed_audio.mp3 \
  -c:v libx264 -tune stillimage -pix_fmt yuv420p \
  -c:a aac -b:a 192k \
  -shortest \
  output_video.mp4
```

**YouTube-Optimized Command (High Quality):**
```bash
ffmpeg -loop 1 -framerate 1 -i cover_image.png -i mixed_audio.mp3 \
  -c:v libx264 \
  -preset slow \
  -tune stillimage \
  -crf 18 \
  -pix_fmt yuv420p \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black" \
  -r 1 \
  -movflags +faststart \
  -c:a aac -b:a 192k -ar 48000 \
  -shortest \
  output_video.mp4
```

**Parameters Explained:**

| Parameter | Purpose |
|-----------|---------|
| `-loop 1` | Loop the image for entire duration |
| `-framerate 1` | Input framerate (1 fps for static image) |
| `-c:v libx264` | Video codec: H.264 (most compatible) |
| `-preset slow` | Encoding speed vs compression (slow = better compression) |
| `-tune stillimage` | Optimize encoding for static images |
| `-crf 18` | Quality level (0-51, lower = better; 18 = high quality) |
| `-pix_fmt yuv420p` | Pixel format (required for broad compatibility) |
| `-vf "scale=..."` | Scale to 1920x1080, maintain aspect ratio, add black padding |
| `-r 1` | Output framerate (1 fps sufficient for static image) |
| `-movflags +faststart` | Enable fast start for web streaming (metadata at beginning) |
| `-c:a aac` | Audio codec: AAC |
| `-b:a 192k` | Audio bitrate: 192 kbps |
| `-ar 48000` | Audio sample rate: 48 kHz (YouTube standard) |
| `-shortest` | End video when shortest input (audio) ends |

**File Size Optimization (Lower Quality, Smaller File):**
```bash
ffmpeg -loop 1 -framerate 1 -i cover_image.png -i mixed_audio.mp3 \
  -c:v libx264 \
  -preset ultrafast \
  -tune stillimage \
  -crf 23 \
  -pix_fmt yuv420p \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black" \
  -r 1 \
  -movflags +faststart \
  -c:a aac -b:a 128k -ar 48000 \
  -shortest \
  output_video.mp4
```

**Key Changes for Smaller Files:**
- `-preset ultrafast` → Faster encoding, less compression
- `-crf 23` → Lower quality (23 is "good", 18 is "high")
- `-b:a 128k` → Lower audio bitrate

### 2. MoviePy Alternative (Python)

**Installation:**
```bash
pip install moviepy
```

**Basic Example:**
```python
from moviepy.editor import AudioFileClip, ImageClip

def create_video_from_image_and_audio(image_path, audio_path, output_path):
    """
    Create video from static image and audio file
    """
    # Load audio to get duration
    audio = AudioFileClip(audio_path)
    duration = audio.duration

    # Create video from image
    video = ImageClip(image_path, duration=duration)
    video = video.set_audio(audio)

    # Set to 1920x1080 (16:9)
    video = video.resize(height=1080)

    # Export
    video.write_videofile(
        output_path,
        fps=1,  # 1 fps for static image
        codec='libx264',
        audio_codec='aac',
        bitrate='8000k',
        audio_bitrate='192k',
        preset='slow',
        ffmpeg_params=['-crf', '18', '-pix_fmt', 'yuv420p']
    )

    # Clean up
    audio.close()
    video.close()

# Usage
create_video_from_image_and_audio(
    "cover_image.png",
    "mixed_audio.mp3",
    "output_video.mp4"
)
```

**Advanced with Aspect Ratio Control:**
```python
from moviepy.editor import AudioFileClip, ImageClip
import moviepy.video.fx.all as vfx

def create_youtube_video(image_path, audio_path, output_path, quality="high"):
    """
    Create YouTube-optimized video

    Args:
        quality: "high" (CRF 18, 192k audio) or "medium" (CRF 23, 128k audio)
    """
    # Load audio
    audio = AudioFileClip(audio_path)
    duration = audio.duration

    # Load and process image
    video = ImageClip(image_path, duration=duration)

    # Resize to 1920x1080 maintaining aspect ratio
    video = video.resize(height=1080, width=1920)

    # Set audio
    video = video.set_audio(audio)

    # Quality settings
    if quality == "high":
        bitrate = "8000k"
        audio_bitrate = "192k"
        crf = "18"
    else:
        bitrate = "5000k"
        audio_bitrate = "128k"
        crf = "23"

    # Export
    video.write_videofile(
        output_path,
        fps=1,
        codec='libx264',
        audio_codec='aac',
        bitrate=bitrate,
        audio_bitrate=audio_bitrate,
        preset='slow',
        ffmpeg_params=[
            '-crf', crf,
            '-pix_fmt', 'yuv420p',
            '-movflags', '+faststart'
        ]
    )

    # Cleanup
    audio.close()
    video.close()

    return output_path
```

### 3. YouTube Video Specifications (2026)

**Recommended Settings:**

| Setting | Value | Notes |
|---------|-------|-------|
| **Container** | MP4 | Most compatible |
| **Video Codec** | H.264 (libx264) | Universal support |
| **Audio Codec** | AAC-LC | Standard for YouTube |
| **Resolution** | 1920x1080 (1080p) | Full HD standard |
| **Aspect Ratio** | 16:9 | YouTube default |
| **Framerate** | 1 fps (static) or 24/30 fps | 1 fps sufficient for still image |
| **Video Bitrate** | 8 Mbps (1080p) | YouTube recommended |
| **Audio Bitrate** | 192 kbps (stereo) | High quality |
| **Audio Sample Rate** | 48 kHz | YouTube standard |
| **CRF** | 18 (high quality) or 23 (good) | Lower = better quality |
| **Pixel Format** | yuv420p | Required for compatibility |

**File Size Expectations (10-minute meditation):**

| Quality | Approximate Size |
|---------|------------------|
| High (CRF 18, 8 Mbps) | ~60-80 MB |
| Medium (CRF 23, 5 Mbps) | ~40-60 MB |
| Audio (192 kbps) | ~14 MB |

**Note:** Static image videos compress extremely well due to no motion between frames.

---

## Complete Pipeline Steps

### Step-by-Step Implementation

#### Step 1: Generate Voice with 11 Labs

```python
import requests
import os

def generate_voice_elevenlabs(script_text, output_path, voice_id="21m00Tcm4TlvDq8ikWAM"):
    """
    Generate meditation voice using 11 Labs API

    Args:
        script_text: Full meditation script
        output_path: Where to save MP3
        voice_id: 11 Labs voice ID (default: Rachel - calm, soothing)
    """
    api_key = os.environ.get("ELEVENLABS_API_KEY")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": api_key
    }

    data = {
        "text": script_text,
        "model_id": "eleven_monolingual_v1",
        "voice_settings": {
            "stability": 0.75,      # Higher = more consistent
            "similarity_boost": 0.8, # Higher = closer to original voice
            "style": 0.5,           # Expressiveness
            "use_speaker_boost": True
        }
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code == 200:
        with open(output_path, 'wb') as f:
            f.write(response.content)
        return output_path
    else:
        raise Exception(f"11 Labs API error: {response.status_code} - {response.text}")

# Usage
script = """
Welcome to this 10-minute meditation for manifestation.
Find a comfortable position, and gently close your eyes...
[Full script here]
"""

generate_voice_elevenlabs(script, "audio/voice/meditation_voice.mp3")
```

#### Step 2: Get/Generate Background Music

```python
# Option A: Use existing music library
import shutil

def get_background_music(theme="calm", duration_minutes=10):
    """
    Get appropriate background music from library
    """
    music_library = {
        "calm": "audio/background/calm_ambient.mp3",
        "sleep": "audio/background/sleep_waves.mp3",
        "manifestation": "audio/background/uplifting_ambient.mp3"
    }

    source = music_library.get(theme, music_library["calm"])

    # Could add logic here to trim/loop to match duration
    return source

# Option B: Generate with Suno (if API available)
def generate_background_music_suno(style="calm ambient meditation", duration=600):
    """
    Generate background music with Suno API
    (Placeholder - actual implementation depends on Suno API)
    """
    # This would call Suno API with appropriate parameters
    pass
```

#### Step 3: Mix Voice + Background Music

```python
from pydub import AudioSegment
from pydub.effects import normalize

def mix_meditation_audio(voice_path, music_path, output_path):
    """
    Professional meditation audio mixing
    """
    # Load
    voice = AudioSegment.from_mp3(voice_path)
    music = AudioSegment.from_mp3(music_path)

    # Normalize voice to -14 LUFS equivalent
    voice_normalized = normalize(voice)
    target_dBFS = -14.0
    change = target_dBFS - voice_normalized.dBFS
    voice_normalized = voice_normalized.apply_gain(change)

    # Quiet music (-35 dB)
    music_quiet = music - 35

    # Match lengths
    if len(music) < len(voice):
        repeats = (len(voice) // len(music)) + 1
        music_quiet = music_quiet * repeats
    music_quiet = music_quiet[:len(voice)]

    # Fade in/out music
    music_faded = music_quiet.fade_in(3000).fade_out(5000)

    # Mix
    mixed = voice_normalized.overlay(music_faded)

    # Export
    mixed.export(output_path, format="mp3", bitrate="192k")

    return output_path

# Usage
mix_meditation_audio(
    "audio/voice/meditation_voice.mp3",
    "audio/background/calm_ambient.mp3",
    "audio/mixed/meditation_mixed.mp3"
)
```

#### Step 4: Create Video from Image + Audio

```python
import subprocess

def create_meditation_video(image_path, audio_path, output_path, quality="high"):
    """
    Create YouTube-ready video from image and audio
    """
    # Quality presets
    presets = {
        "high": {
            "preset": "slow",
            "crf": "18",
            "video_bitrate": "8000k",
            "audio_bitrate": "192k"
        },
        "medium": {
            "preset": "medium",
            "crf": "23",
            "video_bitrate": "5000k",
            "audio_bitrate": "128k"
        }
    }

    settings = presets.get(quality, presets["high"])

    cmd = [
        "ffmpeg",
        "-loop", "1",
        "-framerate", "1",
        "-i", image_path,
        "-i", audio_path,
        "-c:v", "libx264",
        "-preset", settings["preset"],
        "-tune", "stillimage",
        "-crf", settings["crf"],
        "-pix_fmt", "yuv420p",
        "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black",
        "-r", "1",
        "-movflags", "+faststart",
        "-c:a", "aac",
        "-b:a", settings["audio_bitrate"],
        "-ar", "48000",
        "-shortest",
        "-y",  # Overwrite without asking
        output_path
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise Exception(f"FFmpeg error: {result.stderr}")

    return output_path

# Usage
create_meditation_video(
    "cover_images/manifestation_10min.png",
    "audio/mixed/meditation_mixed.mp3",
    "video/manifestation_10min.mp4",
    quality="high"
)
```

#### Step 5: Add Metadata and Upload to YouTube

```python
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

def upload_to_youtube(video_path, title, description, tags, thumbnail_path=None):
    """
    Upload video to YouTube with metadata
    """
    # Build YouTube API client
    credentials = Credentials.from_authorized_user_file('token.json')
    youtube = build('youtube', 'v3', credentials=credentials)

    # Video metadata
    body = {
        'snippet': {
            'title': title,
            'description': description,
            'tags': tags,
            'categoryId': '22'  # People & Blogs (meditation fits here)
        },
        'status': {
            'privacyStatus': 'public',  # or 'private', 'unlisted'
            'selfDeclaredMadeForKids': False
        }
    }

    # Upload video
    media = MediaFileUpload(video_path, chunksize=-1, resumable=True)

    request = youtube.videos().insert(
        part='snippet,status',
        body=body,
        media_body=media
    )

    response = request.execute()
    video_id = response['id']

    # Upload custom thumbnail (if provided)
    if thumbnail_path:
        youtube.thumbnails().set(
            videoId=video_id,
            media_body=MediaFileUpload(thumbnail_path)
        ).execute()

    return f"https://www.youtube.com/watch?v={video_id}"

# Usage
video_url = upload_to_youtube(
    video_path="video/manifestation_10min.mp4",
    title="10 Minute Guided Meditation for Manifestation | Deep Relaxation",
    description="""Welcome to this powerful 10-minute guided meditation...

    🌟 What you'll experience:
    - Deep relaxation
    - Manifestation visualization
    - Positive affirmations

    Perfect for morning or evening practice.""",
    tags=["meditation", "manifestation", "guided meditation", "10 minutes"],
    thumbnail_path="cover_images/manifestation_10min_thumbnail.png"
)

print(f"Video uploaded: {video_url}")
```

#### Complete Pipeline Script

```python
import os
from pathlib import Path

class MeditationVideoPipeline:
    """
    Complete end-to-end meditation video creation pipeline
    """

    def __init__(self, base_dir="/home/claude/YouTube_Meditation"):
        self.base_dir = Path(base_dir)
        self.audio_dir = self.base_dir / "audio"
        self.video_dir = self.base_dir / "video"
        self.cover_dir = self.base_dir / "cover_images"

    def create_meditation_video(
        self,
        script_text,
        theme,
        duration_minutes,
        output_name,
        quality="high"
    ):
        """
        Complete pipeline: script → voice → mix → video → upload

        Returns:
            YouTube video URL
        """
        print(f"🎬 Starting pipeline for: {output_name}")

        # Step 1: Generate voice
        print("🎙️ Step 1: Generating voice...")
        voice_path = self.audio_dir / "voice" / f"{output_name}_voice.mp3"
        self.generate_voice(script_text, voice_path)

        # Step 2: Get background music
        print("🎵 Step 2: Getting background music...")
        music_path = self.get_music(theme, duration_minutes)

        # Step 3: Mix audio
        print("🎚️ Step 3: Mixing audio...")
        mixed_path = self.audio_dir / "mixed" / f"{output_name}_mixed.mp3"
        self.mix_audio(voice_path, music_path, mixed_path)

        # Step 4: Create video
        print("🎬 Step 4: Creating video...")
        cover_path = self.cover_dir / f"{output_name}.png"
        video_path = self.video_dir / f"{output_name}.mp4"
        self.create_video(cover_path, mixed_path, video_path, quality)

        # Step 5: Upload to YouTube
        print("📤 Step 5: Uploading to YouTube...")
        video_url = self.upload_video(
            video_path,
            output_name,
            theme,
            duration_minutes
        )

        print(f"✅ Complete! Video URL: {video_url}")
        return video_url

    def generate_voice(self, script_text, output_path):
        # Implementation from Step 1
        pass

    def get_music(self, theme, duration_minutes):
        # Implementation from Step 2
        pass

    def mix_audio(self, voice_path, music_path, output_path):
        # Implementation from Step 3
        pass

    def create_video(self, image_path, audio_path, output_path, quality):
        # Implementation from Step 4
        pass

    def upload_video(self, video_path, name, theme, duration):
        # Implementation from Step 5
        pass

# Usage
pipeline = MeditationVideoPipeline()

script = """
Welcome to this 10-minute meditation for manifestation...
[Full script]
"""

video_url = pipeline.create_meditation_video(
    script_text=script,
    theme="manifestation",
    duration_minutes=10,
    output_name="manifestation_10min_v1",
    quality="high"
)
```

---

## Technical Stack

### Required Tools & Libraries

#### System Dependencies

```bash
# FFmpeg (required for audio/video processing)
sudo apt-get install ffmpeg  # Ubuntu/Debian
brew install ffmpeg          # macOS

# Python 3.9+ (recommended)
python --version
```

#### Python Libraries

```bash
# Core audio/video processing
pip install pydub            # Audio manipulation
pip install moviepy          # Video creation (optional, uses ffmpeg)
pip install ffmpeg-python    # FFmpeg Python bindings (optional)

# 11 Labs API
pip install elevenlabs       # Official 11 Labs SDK
# OR
pip install requests         # For direct API calls

# YouTube API
pip install google-auth google-auth-oauthlib google-auth-httplib2
pip install google-api-python-client

# Image processing (for cover generation)
pip install Pillow

# Utilities
pip install python-dotenv    # Environment variable management
pip install tqdm             # Progress bars
pip install requests         # HTTP requests
```

#### Optional Tools

```bash
# Audio analysis
pip install pyloudnorm       # LUFS normalization
pip install librosa          # Audio analysis
pip install soundfile        # Audio file I/O

# Advanced video editing
pip install imageio          # Image/video I/O
pip install imageio-ffmpeg   # FFmpeg bindings for imageio

# Batch processing
pip install joblib           # Parallel processing
pip install concurrent       # Async processing
```

### Tool Selection Guide

| Task | Recommended Tool | Alternative | Reason |
|------|------------------|-------------|--------|
| **Voice Generation** | 11 Labs API | Google TTS, Azure TTS | Best quality, natural voice |
| **Audio Mixing** | PyDub + FFmpeg | FFmpeg only | Python control + FFmpeg speed |
| **Video Assembly** | FFmpeg | MoviePy | Faster for static images |
| **Normalization** | FFmpeg loudnorm | PyLoudNorm | Built-in, accurate LUFS |
| **Batch Processing** | Python scripts | Bash scripts | Better error handling |
| **YouTube Upload** | YouTube Data API v3 | Manual | Automation at scale |

---

## Quality Settings & Standards

### Audio Quality Checklist

- [ ] **Voice normalized to -14 LUFS**
- [ ] **True peak at -1 dBTP** (prevents clipping)
- [ ] **Background music 30-35 dB quieter than voice**
- [ ] **Music fade in: 2-3 seconds**
- [ ] **Music fade out: 5-8 seconds**
- [ ] **Final audio bitrate: 192 kbps** (AAC)
- [ ] **Sample rate: 48 kHz**
- [ ] **Format: AAC in MP4 container**
- [ ] **No clipping or distortion** (check waveform)
- [ ] **Consistent volume throughout**

### Video Quality Checklist

- [ ] **Resolution: 1920x1080** (16:9)
- [ ] **Codec: H.264** (libx264)
- [ ] **CRF: 18** (high quality) or 23 (good quality)
- [ ] **Pixel format: yuv420p**
- [ ] **Framerate: 1 fps** (static image)
- [ ] **Fast start enabled** (movflags +faststart)
- [ ] **Video bitrate: ~8 Mbps** (1080p)
- [ ] **Container: MP4**
- [ ] **No aspect ratio distortion**
- [ ] **Black padding if needed** (centered)

### File Naming Convention

```
Format: {theme}_{duration}min_v{version}.{ext}

Examples:
- manifestation_10min_v1.mp4
- sleep_20min_v2.mp3
- gratitude_05min_v1_mixed.mp3
- manifestation_10min_v1_voice.mp3
- sleep_30min_v1_thumbnail.png
```

### Metadata Standards

**YouTube Title Format:**
```
{Duration} Minute Guided Meditation for {Theme} | {Benefit/Hook}

Examples:
- 10 Minute Guided Meditation for Manifestation | Attract Abundance
- 20 Minute Sleep Meditation | Deep Relaxation & Healing
- 5 Minute Morning Gratitude Meditation | Start Your Day Right
```

**Tags:**
```python
tags = [
    "meditation",
    theme,  # e.g., "manifestation", "sleep", "gratitude"
    f"{duration} minutes",
    "guided meditation",
    "meditation music",
    specific_keywords  # e.g., "abundance", "healing", "morning meditation"
]
```

---

## Batch Processing Architecture

### 1. Sequential Processing

**For multiple videos with limited resources:**

```python
import logging
from pathlib import Path
from typing import List, Dict

class BatchMeditationProcessor:
    """
    Process multiple meditation videos sequentially
    """

    def __init__(self, base_dir):
        self.base_dir = Path(base_dir)
        self.setup_logging()

    def setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('batch_processing.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def process_batch(self, video_configs: List[Dict]):
        """
        Process multiple videos in sequence

        Args:
            video_configs: List of dicts with:
                - script_text
                - theme
                - duration_minutes
                - output_name
                - quality
        """
        results = []

        for i, config in enumerate(video_configs, 1):
            self.logger.info(f"Processing video {i}/{len(video_configs)}: {config['output_name']}")

            try:
                result = self.process_single_video(config)
                results.append({
                    'name': config['output_name'],
                    'status': 'success',
                    'result': result
                })
                self.logger.info(f"✅ Success: {config['output_name']}")

            except Exception as e:
                self.logger.error(f"❌ Error processing {config['output_name']}: {str(e)}")
                results.append({
                    'name': config['output_name'],
                    'status': 'failed',
                    'error': str(e)
                })
                continue  # Continue with next video

        return results

    def process_single_video(self, config):
        """Process a single video through complete pipeline"""
        # Step 1: Generate voice
        voice_path = self.generate_voice(
            config['script_text'],
            config['output_name']
        )

        # Step 2: Get music
        music_path = self.get_music(
            config['theme'],
            config['duration_minutes']
        )

        # Step 3: Mix audio
        mixed_path = self.mix_audio(
            voice_path,
            music_path,
            config['output_name']
        )

        # Step 4: Create video
        video_path = self.create_video(
            config['output_name'],
            mixed_path,
            config.get('quality', 'high')
        )

        # Cleanup intermediate files (optional)
        if config.get('cleanup', True):
            self.cleanup_intermediates(voice_path, mixed_path)

        return video_path

    def cleanup_intermediates(self, *paths):
        """Remove intermediate files to save space"""
        for path in paths:
            try:
                Path(path).unlink()
                self.logger.info(f"Cleaned up: {path}")
            except Exception as e:
                self.logger.warning(f"Could not delete {path}: {str(e)}")

# Usage
processor = BatchMeditationProcessor("/home/claude/YouTube_Meditation")

configs = [
    {
        'script_text': script_10min_manifestation,
        'theme': 'manifestation',
        'duration_minutes': 10,
        'output_name': 'manifestation_10min_v1',
        'quality': 'high'
    },
    {
        'script_text': script_20min_sleep,
        'theme': 'sleep',
        'duration_minutes': 20,
        'output_name': 'sleep_20min_v1',
        'quality': 'high'
    },
    # ... more videos
]

results = processor.process_batch(configs)

# Summary
success_count = sum(1 for r in results if r['status'] == 'success')
print(f"Batch complete: {success_count}/{len(results)} successful")
```

### 2. Parallel Processing

**For faster processing with sufficient resources:**

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict
import logging

class ParallelMeditationProcessor:
    """
    Process multiple meditation videos in parallel
    """

    def __init__(self, base_dir, max_workers=3):
        self.base_dir = Path(base_dir)
        self.max_workers = max_workers
        self.setup_logging()

    def setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - [%(threadName)s] - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('parallel_processing.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def process_batch_parallel(self, video_configs: List[Dict]):
        """
        Process multiple videos in parallel

        Args:
            video_configs: List of video configuration dicts

        Returns:
            List of results with status
        """
        results = []

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all jobs
            future_to_config = {
                executor.submit(self.process_single_video, config): config
                for config in video_configs
            }

            # Process completed jobs
            for future in as_completed(future_to_config):
                config = future_to_config[future]
                try:
                    result = future.result()
                    results.append({
                        'name': config['output_name'],
                        'status': 'success',
                        'result': result
                    })
                    self.logger.info(f"✅ Completed: {config['output_name']}")

                except Exception as e:
                    results.append({
                        'name': config['output_name'],
                        'status': 'failed',
                        'error': str(e)
                    })
                    self.logger.error(f"❌ Failed: {config['output_name']} - {str(e)}")

        return results

    def process_single_video(self, config):
        """Process single video (same as sequential)"""
        # Implementation same as BatchMeditationProcessor
        pass

# Usage
processor = ParallelMeditationProcessor(
    "/home/claude/YouTube_Meditation",
    max_workers=3  # Process 3 videos simultaneously
)

results = processor.process_batch_parallel(configs)
```

### 3. Progress Tracking

```python
from tqdm import tqdm

def process_batch_with_progress(video_configs):
    """
    Process batch with visual progress bar
    """
    results = []

    with tqdm(total=len(video_configs), desc="Processing videos") as pbar:
        for config in video_configs:
            pbar.set_description(f"Processing: {config['output_name']}")

            try:
                result = process_single_video(config)
                results.append({'status': 'success', 'result': result})
                pbar.update(1)

            except Exception as e:
                results.append({'status': 'failed', 'error': str(e)})
                pbar.update(1)

    return results
```

### 4. Error Recovery

```python
import json
from pathlib import Path

class ResumableBatchProcessor:
    """
    Batch processor with checkpoint/resume capability
    """

    def __init__(self, base_dir, checkpoint_file="batch_checkpoint.json"):
        self.base_dir = Path(base_dir)
        self.checkpoint_file = self.base_dir / checkpoint_file
        self.completed = self.load_checkpoint()

    def load_checkpoint(self):
        """Load previously completed videos"""
        if self.checkpoint_file.exists():
            with open(self.checkpoint_file, 'r') as f:
                return set(json.load(f))
        return set()

    def save_checkpoint(self):
        """Save progress"""
        with open(self.checkpoint_file, 'w') as f:
            json.dump(list(self.completed), f)

    def process_batch_resumable(self, video_configs):
        """
        Process batch with ability to resume after interruption
        """
        results = []

        for config in video_configs:
            name = config['output_name']

            # Skip if already completed
            if name in self.completed:
                print(f"⏭️ Skipping {name} (already completed)")
                continue

            try:
                result = process_single_video(config)
                results.append({
                    'name': name,
                    'status': 'success',
                    'result': result
                })

                # Mark as completed and save checkpoint
                self.completed.add(name)
                self.save_checkpoint()

            except Exception as e:
                results.append({
                    'name': name,
                    'status': 'failed',
                    'error': str(e)
                })
                # Don't mark as completed - will retry next run

        return results

# Usage
processor = ResumableBatchProcessor("/home/claude/YouTube_Meditation")
results = processor.process_batch_resumable(configs)

# If interrupted, run again - it will resume from last checkpoint
```

---

## File Structure & Storage

### Directory Organization

```
YouTube_Meditation/
├── audio/
│   ├── voice/              # Raw voice synthesis output
│   │   ├── manifestation_10min_v1_voice.mp3
│   │   ├── sleep_20min_v1_voice.mp3
│   │   └── gratitude_05min_v1_voice.mp3
│   ├── background/         # Background music library
│   │   ├── calm_ambient.mp3
│   │   ├── sleep_waves.mp3
│   │   └── uplifting_ambient.mp3
│   └── mixed/              # Final mixed audio (voice + music)
│       ├── manifestation_10min_v1_mixed.mp3
│       └── sleep_20min_v1_mixed.mp3
├── video/
│   ├── final/              # Final rendered videos
│   │   ├── manifestation_10min_v1.mp4
│   │   └── sleep_20min_v1.mp4
│   └── temp/               # Temporary processing files
│       └── (cleaned up after processing)
├── cover_images/
│   ├── manifestation_10min.png
│   ├── manifestation_10min_thumbnail.png  # Custom thumbnail
│   └── sleep_20min.png
├── scripts/
│   ├── manifestation/
│   │   ├── 10min.txt
│   │   └── 20min.txt
│   └── sleep/
│       ├── 10min.txt
│       └── 20min.txt
└── logs/
    ├── batch_processing.log
    ├── upload_log.json
    └── errors.log
```

### Storage Management Strategy

#### 1. Storage Lifecycle

```python
from pathlib import Path
import shutil

class StorageManager:
    """
    Manage storage across video pipeline
    """

    def __init__(self, base_dir):
        self.base_dir = Path(base_dir)

        # Storage tiers
        self.tiers = {
            'temp': self.base_dir / 'video' / 'temp',
            'audio_voice': self.base_dir / 'audio' / 'voice',
            'audio_mixed': self.base_dir / 'audio' / 'mixed',
            'video_final': self.base_dir / 'video' / 'final',
            'archive': self.base_dir / 'archive'
        }

    def cleanup_temp(self):
        """Remove all temporary files"""
        temp_dir = self.tiers['temp']
        if temp_dir.exists():
            shutil.rmtree(temp_dir)
            temp_dir.mkdir(parents=True)

    def archive_raw_voice(self, video_name):
        """
        Move raw voice files to archive after video completion
        (Can regenerate if needed, saves space)
        """
        voice_file = self.tiers['audio_voice'] / f"{video_name}_voice.mp3"
        if voice_file.exists():
            archive_dir = self.tiers['archive'] / 'voice'
            archive_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(voice_file), str(archive_dir / voice_file.name))

    def get_storage_stats(self):
        """Get storage usage by tier"""
        stats = {}
        for tier_name, tier_path in self.tiers.items():
            if tier_path.exists():
                size = sum(
                    f.stat().st_size
                    for f in tier_path.rglob('*')
                    if f.is_file()
                )
                stats[tier_name] = {
                    'size_mb': round(size / 1024 / 1024, 2),
                    'files': len(list(tier_path.rglob('*')))
                }
        return stats

    def optimize_storage(self):
        """
        Optimize storage by:
        1. Removing temp files
        2. Archiving raw voice (already in final video)
        3. Keeping only final videos and mixed audio
        """
        self.cleanup_temp()

        # Archive all raw voice files
        for voice_file in self.tiers['audio_voice'].glob('*.mp3'):
            video_name = voice_file.stem.replace('_voice', '')
            self.archive_raw_voice(video_name)

# Usage
storage = StorageManager("/home/claude/YouTube_Meditation")

# After batch processing
storage.optimize_storage()

# Check storage
stats = storage.get_storage_stats()
print("Storage usage:", stats)
```

#### 2. Retention Policy

| File Type | Retention | Reason |
|-----------|-----------|--------|
| **Final Video** | Permanent | Published product |
| **Mixed Audio** | Permanent | May need for re-renders |
| **Raw Voice** | Archive after upload | Can regenerate if needed |
| **Background Music** | Permanent | Reusable across videos |
| **Cover Images** | Permanent | May need variants |
| **Temp Files** | Delete after processing | No longer needed |
| **Logs** | 90 days | Debugging history |

#### 3. Automated Cleanup Script

```python
from datetime import datetime, timedelta
from pathlib import Path

def automated_cleanup(base_dir, retention_days=90):
    """
    Automated cleanup of old files
    """
    base = Path(base_dir)
    cutoff_date = datetime.now() - timedelta(days=retention_days)

    # Clean old logs
    log_dir = base / 'logs'
    for log_file in log_dir.glob('*.log'):
        if datetime.fromtimestamp(log_file.stat().st_mtime) < cutoff_date:
            log_file.unlink()
            print(f"Deleted old log: {log_file.name}")

    # Clean temp directory
    temp_dir = base / 'video' / 'temp'
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
        temp_dir.mkdir(parents=True)
        print("Cleaned temp directory")

    # Archive old raw voice files
    voice_dir = base / 'audio' / 'voice'
    archive_dir = base / 'archive' / 'voice'
    archive_dir.mkdir(parents=True, exist_ok=True)

    for voice_file in voice_dir.glob('*.mp3'):
        # Only archive if corresponding video exists
        video_name = voice_file.stem.replace('_voice', '')
        video_file = base / 'video' / 'final' / f"{video_name}.mp4"

        if video_file.exists():
            shutil.move(str(voice_file), str(archive_dir / voice_file.name))
            print(f"Archived: {voice_file.name}")

# Run weekly
automated_cleanup("/home/claude/YouTube_Meditation", retention_days=90)
```

---

## Code Examples

### Complete Working Example

```python
#!/usr/bin/env python3
"""
Complete meditation video creation pipeline
Demonstrates all steps from script to YouTube upload
"""

import os
import subprocess
import logging
from pathlib import Path
from typing import Optional
import requests
from pydub import AudioSegment
from pydub.effects import normalize

class MeditationVideoCreator:
    """
    End-to-end meditation video creation
    """

    def __init__(self, base_dir="/home/claude/YouTube_Meditation"):
        self.base_dir = Path(base_dir)
        self.setup_directories()
        self.setup_logging()

        # Load API keys from environment
        self.elevenlabs_key = os.getenv("ELEVENLABS_API_KEY")

    def setup_directories(self):
        """Create necessary directories"""
        dirs = [
            self.base_dir / "audio" / "voice",
            self.base_dir / "audio" / "background",
            self.base_dir / "audio" / "mixed",
            self.base_dir / "video" / "final",
            self.base_dir / "video" / "temp",
            self.base_dir / "cover_images",
            self.base_dir / "logs"
        ]
        for d in dirs:
            d.mkdir(parents=True, exist_ok=True)

    def setup_logging(self):
        """Setup logging"""
        log_file = self.base_dir / "logs" / "video_creation.log"
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def generate_voice(
        self,
        script_text: str,
        output_name: str,
        voice_id: str = "21m00Tcm4TlvDq8ikWAM"
    ) -> Path:
        """
        Generate voice using 11 Labs

        Args:
            script_text: Full meditation script
            output_name: Name for output file (without extension)
            voice_id: 11 Labs voice ID (default: Rachel)

        Returns:
            Path to generated voice file
        """
        self.logger.info(f"Generating voice for: {output_name}")

        output_path = self.base_dir / "audio" / "voice" / f"{output_name}_voice.mp3"

        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": self.elevenlabs_key
        }

        data = {
            "text": script_text,
            "model_id": "eleven_monolingual_v1",
            "voice_settings": {
                "stability": 0.75,
                "similarity_boost": 0.8,
                "style": 0.5,
                "use_speaker_boost": True
            }
        }

        response = requests.post(url, json=data, headers=headers)

        if response.status_code == 200:
            with open(output_path, 'wb') as f:
                f.write(response.content)
            self.logger.info(f"Voice generated: {output_path}")
            return output_path
        else:
            raise Exception(f"11 Labs API error: {response.status_code}")

    def mix_audio(
        self,
        voice_path: Path,
        music_path: Path,
        output_name: str
    ) -> Path:
        """
        Mix voice and background music

        Args:
            voice_path: Path to voice file
            music_path: Path to background music
            output_name: Name for output file

        Returns:
            Path to mixed audio file
        """
        self.logger.info(f"Mixing audio for: {output_name}")

        output_path = self.base_dir / "audio" / "mixed" / f"{output_name}_mixed.mp3"

        # Load audio
        voice = AudioSegment.from_file(voice_path)
        music = AudioSegment.from_file(music_path)

        # Normalize voice to -14 dBFS (approximate -14 LUFS)
        voice_normalized = normalize(voice)
        target_dBFS = -14.0
        change = target_dBFS - voice_normalized.dBFS
        voice_normalized = voice_normalized.apply_gain(change)

        # Reduce music volume
        music_quiet = music - 35  # -35 dB quieter

        # Match lengths (loop or trim music)
        if len(music) < len(voice):
            repeats = (len(voice) // len(music)) + 1
            music_quiet = music_quiet * repeats
        music_quiet = music_quiet[:len(voice)]

        # Fade in/out
        music_faded = music_quiet.fade_in(3000).fade_out(5000)

        # Mix
        mixed = voice_normalized.overlay(music_faded)

        # Export
        mixed.export(
            output_path,
            format="mp3",
            bitrate="192k",
            parameters=["-q:a", "0"]
        )

        self.logger.info(f"Audio mixed: {output_path}")
        return output_path

    def create_video(
        self,
        image_path: Path,
        audio_path: Path,
        output_name: str,
        quality: str = "high"
    ) -> Path:
        """
        Create video from image and audio

        Args:
            image_path: Path to cover image
            audio_path: Path to mixed audio
            output_name: Name for output video
            quality: "high" or "medium"

        Returns:
            Path to created video file
        """
        self.logger.info(f"Creating video for: {output_name}")

        output_path = self.base_dir / "video" / "final" / f"{output_name}.mp4"

        # Quality settings
        if quality == "high":
            preset, crf = "slow", "18"
        else:
            preset, crf = "medium", "23"

        cmd = [
            "ffmpeg",
            "-loop", "1",
            "-framerate", "1",
            "-i", str(image_path),
            "-i", str(audio_path),
            "-c:v", "libx264",
            "-preset", preset,
            "-tune", "stillimage",
            "-crf", crf,
            "-pix_fmt", "yuv420p",
            "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black",
            "-r", "1",
            "-movflags", "+faststart",
            "-c:a", "aac",
            "-b:a", "192k",
            "-ar", "48000",
            "-shortest",
            "-y",
            str(output_path)
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            raise Exception(f"FFmpeg error: {result.stderr}")

        self.logger.info(f"Video created: {output_path}")
        return output_path

    def create_complete_video(
        self,
        script_text: str,
        music_path: str,
        image_path: str,
        output_name: str,
        quality: str = "high"
    ) -> Path:
        """
        Complete pipeline: script → voice → mix → video

        Args:
            script_text: Full meditation script
            music_path: Path to background music
            image_path: Path to cover image
            output_name: Name for all output files
            quality: Video quality setting

        Returns:
            Path to final video file
        """
        self.logger.info(f"Starting complete pipeline for: {output_name}")

        # Step 1: Generate voice
        voice_path = self.generate_voice(script_text, output_name)

        # Step 2: Mix audio
        mixed_path = self.mix_audio(
            voice_path,
            Path(music_path),
            output_name
        )

        # Step 3: Create video
        video_path = self.create_video(
            Path(image_path),
            mixed_path,
            output_name,
            quality
        )

        self.logger.info(f"✅ Pipeline complete: {video_path}")
        return video_path

# Usage example
if __name__ == "__main__":
    creator = MeditationVideoCreator()

    script = """
    Welcome to this 10-minute guided meditation for manifestation.

    Find a comfortable position, either sitting or lying down.
    Gently close your eyes, and take a deep breath in through your nose...

    [Full meditation script continues...]

    Take one final deep breath, and when you're ready, gently open your eyes.
    Thank you for meditating with me today.
    """

    video_path = creator.create_complete_video(
        script_text=script,
        music_path="audio/background/calm_ambient.mp3",
        image_path="cover_images/manifestation_10min.png",
        output_name="manifestation_10min_v1",
        quality="high"
    )

    print(f"Video created: {video_path}")
```

---

## Troubleshooting

### Common Issues & Solutions

#### 1. Audio Issues

**Problem: Voice too loud or music too loud**

Solution:
```python
# Adjust volume levels
voice_normalized = voice_normalized.apply_gain(-2)  # Reduce voice by 2 dB
music_quiet = music - 40  # Make music even quieter (-40 dB instead of -35)
```

**Problem: Audio clipping/distortion**

Solution:
```python
# Check and prevent clipping
from pydub.effects import normalize

# Normalize first
audio = normalize(audio)

# Check peak level
print(f"Peak dBFS: {audio.max_dBFS}")

# If > -1 dBFS, reduce
if audio.max_dBFS > -1:
    audio = audio.apply_gain(-1 - audio.max_dBFS)
```

**Problem: Music doesn't loop smoothly**

Solution:
```python
# Use crossfade when looping
from pydub import AudioSegment

def loop_music_smoothly(music, target_length_ms, crossfade_ms=2000):
    """Loop music with crossfade"""
    looped = music
    while len(looped) < target_length_ms:
        looped = looped.append(music, crossfade=crossfade_ms)
    return looped[:target_length_ms]

music_looped = loop_music_smoothly(music, len(voice), crossfade_ms=2000)
```

**Problem: Audio normalization not accurate**

Solution:
```bash
# Use FFmpeg's loudnorm filter for accurate LUFS
ffmpeg -i input.mp3 \
  -filter:a loudnorm=I=-14:TP=-1:LRA=11 \
  -ar 48000 \
  output.mp3
```

#### 2. Video Issues

**Problem: "height not divisible by 2" error**

Solution:
```bash
# Ensure dimensions are divisible by 2
-vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
```

**Problem: Video won't play on some devices**

Solution:
```bash
# Add compatibility flags
-pix_fmt yuv420p \
-profile:v high \
-level 4.0 \
-preset slow
```

**Problem: Video file size too large**

Solution:
```bash
# For static images, use keyframe optimization
-g 600 \          # Keyframe every 600 frames (10 min at 1 fps)
-keyint_min 600 \ # Minimum keyframe interval
-sc_threshold 0   # Disable scene change detection
```

**Problem: YouTube processing takes too long**

Solution:
```bash
# Enable fast start
-movflags +faststart

# This moves metadata to beginning of file
# YouTube can start processing while upload continues
```

#### 3. FFmpeg Issues

**Problem: FFmpeg not found**

Solution:
```bash
# Linux
sudo apt-get update
sudo apt-get install ffmpeg

# macOS
brew install ffmpeg

# Verify installation
ffmpeg -version
```

**Problem: FFmpeg encoding too slow**

Solution:
```bash
# Use faster preset (but larger file)
-preset veryfast   # Instead of "slow"

# Or use hardware acceleration (if available)
-c:v h264_nvenc    # NVIDIA GPU
-c:v h264_videotoolbox  # macOS hardware encoder
```

**Problem: FFmpeg command fails silently**

Solution:
```python
# Capture and log stderr
import subprocess

result = subprocess.run(cmd, capture_output=True, text=True)
if result.returncode != 0:
    print(f"STDOUT: {result.stdout}")
    print(f"STDERR: {result.stderr}")
    raise Exception(f"FFmpeg failed with code {result.returncode}")
```

#### 4. Batch Processing Issues

**Problem: One failed video stops entire batch**

Solution:
```python
# Use try-except to continue on errors
for config in video_configs:
    try:
        process_video(config)
    except Exception as e:
        logger.error(f"Failed {config['name']}: {str(e)}")
        continue  # Continue with next video
```

**Problem: Running out of disk space**

Solution:
```python
# Clean up after each video
def process_with_cleanup(config):
    voice_path = generate_voice(...)
    mixed_path = mix_audio(...)
    video_path = create_video(...)

    # Clean up intermediates
    voice_path.unlink()  # Delete raw voice

    return video_path
```

**Problem: Memory issues with large batches**

Solution:
```python
# Process in smaller chunks
def process_in_chunks(configs, chunk_size=5):
    for i in range(0, len(configs), chunk_size):
        chunk = configs[i:i+chunk_size]
        process_batch(chunk)

        # Force garbage collection
        import gc
        gc.collect()
```

#### 5. API Issues

**Problem: 11 Labs API rate limits**

Solution:
```python
import time
from tenacity import retry, wait_exponential, stop_after_attempt

@retry(
    wait=wait_exponential(multiplier=1, min=4, max=60),
    stop=stop_after_attempt(5)
)
def generate_voice_with_retry(script_text, output_path):
    """Generate voice with automatic retry on rate limits"""
    # ... API call code ...

# Or add delays between calls
for config in configs:
    generate_voice(config)
    time.sleep(2)  # 2 second delay between API calls
```

**Problem: YouTube API quota exceeded**

Solution:
```python
# Upload in batches spread over time
# YouTube API has daily quota limits

def upload_respecting_quota(videos, max_per_day=50):
    """Upload videos respecting daily quota"""
    uploaded_today = 0

    for video in videos:
        if uploaded_today >= max_per_day:
            print(f"Daily quota reached. Stopping.")
            break

        upload_to_youtube(video)
        uploaded_today += 1
```

### Debugging Tips

**1. Enable verbose FFmpeg output:**
```bash
ffmpeg -v verbose -i input.mp3 ...
```

**2. Test with short samples first:**
```python
# Use first 30 seconds for testing
voice_sample = voice[:30000]  # 30 seconds in milliseconds
```

**3. Check intermediate files:**
```python
# Don't delete intermediates until verified
# Comment out cleanup code during debugging
```

**4. Monitor resource usage:**
```bash
# Check disk space
df -h

# Monitor memory during processing
watch -n 1 free -h

# Monitor CPU
htop
```

**5. Validate audio before video creation:**
```python
from pydub.playback import play

# Listen to mixed audio before creating video
play(mixed_audio[:10000])  # First 10 seconds
```

---

## Performance Optimization

### 1. Parallel Audio Processing

For processing multiple meditation audio mixes simultaneously:

```python
from concurrent.futures import ProcessPoolExecutor

def parallel_audio_mix(voice_music_pairs):
    """
    Mix multiple audio files in parallel
    Uses multiprocessing for CPU-intensive tasks
    """
    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = [
            executor.submit(mix_audio, voice, music, name)
            for voice, music, name in voice_music_pairs
        ]

        results = [f.result() for f in futures]

    return results
```

### 2. GPU-Accelerated Video Encoding

If NVIDIA GPU available:

```bash
ffmpeg -loop 1 -i image.png -i audio.mp3 \
  -c:v h264_nvenc \      # GPU encoder
  -preset p7 \           # Highest quality preset
  -tune stillimage \
  -crf 18 \
  -pix_fmt yuv420p \
  -r 1 \
  -c:a aac -b:a 192k \
  -shortest \
  output.mp4
```

### 3. Optimized Batch Upload

```python
from concurrent.futures import ThreadPoolExecutor

def batch_upload_youtube(video_paths, max_concurrent=3):
    """
    Upload multiple videos concurrently
    YouTube API handles concurrency well
    """
    with ThreadPoolExecutor(max_workers=max_concurrent) as executor:
        futures = [
            executor.submit(upload_to_youtube, video)
            for video in video_paths
        ]

        results = [f.result() for f in futures]

    return results
```

---

## Additional Resources

### Documentation
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)
- [PyDub Documentation](https://github.com/jiaaro/pydub)
- [MoviePy Documentation](https://zulko.github.io/moviepy/)
- [11 Labs API Documentation](https://docs.elevenlabs.io/)
- [YouTube Data API v3](https://developers.google.com/youtube/v3)

### Tools
- [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html) - Complete filter reference
- [Youlean Loudness Meter](https://youlean.co/youlean-loudness-meter/) - LUFS measurement
- [HandBrake](https://handbrake.fr/) - GUI video transcoder
- [Audacity](https://www.audacityteam.org/) - Audio editing (manual work)

### Testing & Validation
- [YouTube Recommended Upload Encoding Settings](https://support.google.com/youtube/answer/1722171)
- [Video Quality Checker](https://www.ffmpeg.media/) - Validate encoding quality
- [LUFS Calculator](https://www.loudnesspenalty.com/) - Check loudness normalization

---

## Summary & Quick Reference

### Pipeline at a Glance

```python
# 1. Generate voice
voice_path = generate_voice_elevenlabs(script, "output_voice.mp3")

# 2. Mix with music
mixed_path = mix_meditation_audio(voice_path, "music.mp3", "mixed.mp3")

# 3. Create video
video_path = create_meditation_video("image.png", mixed_path, "video.mp4")

# 4. Upload
video_url = upload_to_youtube(video_path, title, description, tags)
```

### Key Settings Reference

| Component | Setting | Value |
|-----------|---------|-------|
| Voice LUFS | `-14 LUFS` | Industry standard |
| Music Volume | `-35 dB` | Relative to voice |
| Fade In | `3 seconds` | Music |
| Fade Out | `5 seconds` | Music |
| Video Resolution | `1920x1080` | Full HD |
| Video Codec | `H.264` | libx264 |
| Video CRF | `18` | High quality |
| Audio Codec | `AAC` | 192 kbps |
| Sample Rate | `48 kHz` | YouTube standard |

### File Size Estimates

| Duration | Quality | Approx. Size |
|----------|---------|--------------|
| 5 min | High | 30-40 MB |
| 10 min | High | 60-80 MB |
| 20 min | High | 120-160 MB |
| 30 min | High | 180-240 MB |
| 60 min | High | 360-480 MB |

---

## Next Steps

1. **Set up development environment**
   - Install FFmpeg, Python libraries
   - Configure API keys (11 Labs, YouTube)
   - Create directory structure

2. **Test with single video**
   - Use provided code examples
   - Create one 5-minute test video
   - Verify quality and settings

3. **Implement batch processing**
   - Adapt batch processor code
   - Add error handling
   - Test with 3-5 videos

4. **Optimize and scale**
   - Monitor performance
   - Adjust quality/speed tradeoffs
   - Implement automated cleanup

5. **Monitor and iterate**
   - Track upload success
   - Review video quality
   - Adjust settings based on results

---

## Sources

This architecture document was compiled from extensive research on current (2026) best practices:

**Audio Mixing & Processing:**
- [Extract, Replace, and Mix Audio Tracks in FFmpeg](https://www.ffmpeg.media/articles/extract-replace-mix-audio-tracks)
- [FFmpeg Merge Video and Audio Guide](https://www.hitpaw.com/video-merger-tips/merge-video-and-audio-with-ffmpeg.html)
- [Normalizing Audio with PyDub](https://campus.datacamp.com/courses/spoken-language-processing-in-python/manipulating-audio-files-with-pydub?ex=8)
- [Audio Normalization Techniques](https://www.fastpix.io/blog/optimizing-the-loudness-of-audio-content)

**Video Assembly:**
- [Convert Audio to Video for YouTube Using FFmpeg](https://www.bannerbear.com/blog/how-to-convert-audio-to-video-for-youtube-upload-using-ffmpeg/)
- [Use FFmpeg to Convert Images to Video](https://shotstack.io/learn/use-ffmpeg-to-convert-images-to-video/)
- [YouTube Recommended Encoding Settings](https://gist.github.com/mikoim/27e4e0dc64e384adbcb91ff10a2d3678)
- [Recommended FFmpeg Settings for YouTube](https://scribbleghost.net/2018/10/26/recommended-encoding-settings-for-youtube-in-ffmpeg/)

**Audio Effects:**
- [Add Fade In/Out Effects With FFmpeg](https://dev.to/dak425/add-fade-in-and-fade-out-effects-with-ffmpeg-2bj7)
- [FFmpeg Filters Documentation](https://ffmpeg.org/ffmpeg-filters.html)

**Batch Processing:**
- [MoviePy - Video Editing with Python](https://github.com/Zulko/moviepy)
- [Editing Videos in Batch with MoviePy](https://medium.com/@zigzagyc/editing-videos-in-batch-with-moviepy-a-step-by-step-guide-799ac9cec514)
- [Klio: Audio Data Pipelines](https://klio.io/)
- [Python Batch Processing with Joblib 2026](https://johal.in/python-batch-processing-with-joblib-parallel-loky-backends-scheduling-2026/)

**YouTube Optimization:**
- [YouTube Video Size Guide 2026](https://www.outfy.com/blog/youtube-video-size-guide/)
- [Best Upload Settings for YouTube 2026](https://www.zebgardner.com/photo-and-video-editing/2026-update-best-upload-settings-for-youtube)
- [YouTube Video Best Dimensions 2026](https://riverside.fm/blog/youtube-video-size)

**Audio Mastering:**
- [Audio Mastering Loudness 2026](https://mixingmonster.com/mastering-loudness/)
- [Mastering for Streaming Platforms: LUFS](https://www.izotope.com/en/learn/mastering-for-streaming-platforms)
- [Loudness Standards Comparison Table](https://youlean.co/loudness-standards-full-comparison-table/)
- [What LUFS Level Should Your Master Be 2026](https://www.orcunayata.com/what-lufs-level-should-your-master-be)

---

**Document Version:** 1.0
**Last Updated:** 2026-01-25
**Maintained By:** YouTube_Meditation Project Team
