# Local Machine Extraction Guide

Simple instructions for extracting meditation video transcripts on your local computer.

---

## Why Run Locally?

YouTube blocks cloud/VPS IP addresses but allows residential IPs (home internet). Running this on your local machine is:
- ✅ Free
- ✅ Fast (~2 minutes total)
- ✅ No setup required
- ✅ No proxy configuration needed

---

## Quick Start (5 Steps)

### Step 1: Install Python Library

```bash
pip install youtube-transcript-api
```

### Step 2: Download the Script

Option A - Copy from VPS:
```bash
scp vps:/home/claude/YouTube_Meditation/research/timing/extract_transcripts.py .
```

Option B - I can provide the script content to copy/paste into a local file

### Step 3: Run the Script

```bash
python extract_transcripts.py
```

### Step 4: Wait (~2 Minutes)

The script will extract all 8 video transcripts and save them as JSON files in `transcripts/` directory.

### Step 5: Upload Results Back to VPS

```bash
scp transcripts/*.json vps:/home/claude/YouTube_Meditation/research/timing/transcripts/
```

---

## Expected Output

```
============================================================
MEDITATION TRANSCRIPT EXTRACTION
Using youtube-transcript-api
============================================================

Videos to extract: 8

============================================================
Extracting: 01_gratitude_5min
YouTube ID: VXEw31M4vW8
Theme: gratitude | Duration: 10min
============================================================
✓ Success!
  Segments: 156
  Duration: 612.3 seconds (10.2 minutes)
  Words: 1,234
  Saved: 01_gratitude_5min.json

[... continues for all 8 videos ...]

============================================================
EXTRACTION SUMMARY
============================================================
✓ Successful: 8/8
✗ Failed: 0/8

Transcripts saved in: transcripts/
Next step: Run analyze_timing.py to extract pause patterns
```

---

## Transcript Format

Each JSON file contains an array of segments with precise timestamps:

```json
[
  {
    "start": 0.0,
    "duration": 3.5,
    "text": "Welcome to this guided meditation"
  },
  {
    "start": 3.5,
    "duration": 4.2,
    "text": "Find a comfortable position"
  },
  {
    "start": 12.8,
    "duration": 5.1,
    "text": "Take a deep breath in"
  }
]
```

The `start` field shows when each phrase begins, and `duration` shows how long it was spoken. Gaps between segments reveal pause durations.

---

## Troubleshooting

**Issue:** `ModuleNotFoundError: No module named 'youtube_transcript_api'`
- **Fix:** Run `pip install youtube-transcript-api`

**Issue:** Script fails with IP blocking error (even on local machine)
- **Cause:** VPN or proxy that makes you look like a datacenter
- **Fix:** Temporarily disable VPN and run again

**Issue:** "No transcript available" for a specific video
- **Cause:** Video doesn't have captions enabled
- **Fix:** This is expected for some videos - the script will skip and continue

---

## What Happens Next?

Once transcripts are uploaded back to the VPS, I'll run `analyze_timing.py` to:
1. Calculate pause durations between spoken segments
2. Analyze speaking vs silence ratios
3. Identify patterns by video duration (5min vs 10min vs 30min vs 60min)
4. Create timing templates for script writing
5. Develop timing notation system (~ = half breath, ~~ = full breath, etc.)

This timing data will be the foundation for creating authentic meditation pacing in our generated content.
