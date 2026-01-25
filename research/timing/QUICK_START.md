# Quick Start: Extract YouTube Transcripts

**TL;DR**: Use `youtube-transcript-api` on your local machine. It's free, simple, and works.

---

## Installation (30 seconds)

```bash
pip install youtube-transcript-api
```

---

## Extract One Video (1 minute)

```python
from youtube_transcript_api import YouTubeTranscriptApi

# Get transcript with timestamps
video_id = "dQw4w9WgXcQ"  # Replace with actual video ID
transcript = YouTubeTranscriptApi.get_transcript(video_id)

# Print it
for entry in transcript:
    print(f"{entry['start']:.2f}s - {entry['text']}")
```

**Output format**:
```python
[
    {'text': 'Welcome to this meditation', 'start': 0.0, 'duration': 2.5},
    {'text': 'Take a deep breath', 'start': 2.5, 'duration': 3.0},
    {'text': 'and relax', 'start': 5.5, 'duration': 1.8}
]
```

---

## Extract All 8 Videos (5 minutes)

```python
import json
from youtube_transcript_api import YouTubeTranscriptApi

video_ids = [
    "video_id_1",
    "video_id_2",
    "video_id_3",
    "video_id_4",
    "video_id_5",
    "video_id_6",
    "video_id_7",
    "video_id_8",
]

for vid in video_ids:
    try:
        transcript = YouTubeTranscriptApi.get_transcript(vid)

        # Save to JSON
        with open(f"{vid}.json", 'w') as f:
            json.dump(transcript, f, indent=2)

        print(f"✓ Extracted {vid}")
    except Exception as e:
        print(f"✗ Failed {vid}: {e}")
```

---

## Analyze Pause Timing (what you need)

```python
import json

def calculate_pauses(transcript):
    """Calculate pause durations between segments"""
    pauses = []
    for i in range(len(transcript) - 1):
        current_end = transcript[i]['start'] + transcript[i]['duration']
        next_start = transcript[i+1]['start']
        pause = next_start - current_end
        pauses.append({
            'duration': pause,
            'after': transcript[i]['text'],
            'before': transcript[i+1]['text']
        })
    return pauses

# Load transcript
with open('video_id_1.json') as f:
    transcript = json.load(f)

# Analyze pauses
pauses = calculate_pauses(transcript)

# Categorize pauses (for timing notation)
short = [p for p in pauses if p['duration'] < 1.0]   # ~ (half breath)
medium = [p for p in pauses if 1.0 <= p['duration'] < 2.0]  # ~~ (full breath)
long = [p for p in pauses if p['duration'] >= 2.0]   # ~~~ (contemplation)

print(f"Average pause: {sum(p['duration'] for p in pauses) / len(pauses):.2f}s")
print(f"Short pauses (< 1s): {len(short)}")
print(f"Medium pauses (1-2s): {len(medium)}")
print(f"Long pauses (> 2s): {len(long)}")
```

---

## Why This Works (and yt-dlp didn't)

| Tool | Local Machine | VPS/Cloud |
|------|---------------|-----------|
| youtube-transcript-api | ✅ Works free | ❌ Needs proxy (~$5) |
| yt-dlp | ✅ With cookies | ❌ Blocked (datacenter IP) |

**Bottom line**: Run it locally. No proxy needed. No cookies needed. Just works.

---

## If It Fails

**"TranscriptsDisabled" error**: Video has captions disabled. Try a different video.

**"VideoUnavailable" error**: Invalid video ID or video deleted.

**"TooManyRequests" error**: YouTube rate-limiting you. Wait 5 minutes or use Tor proxy.

---

## Next Steps

1. Extract 8 transcripts (use script above)
2. Analyze pause patterns (use pause script above)
3. Create timing notation system
4. Build timing templates by video length

See `DOWNLOAD_SOLUTIONS.md` for full documentation.
