# YouTube Meditation Analysis System

Download and analyze meditation videos to extract voice patterns, timing, and pacing for script development.

## Overview

This system helps you:
1. Download meditation videos from YouTube (with anti-blocking measures)
2. Extract transcripts with precise timing data
3. Analyze voice patterns (calming phrases, meditation instructions)
4. Analyze timing/pacing (words per minute, silence percentage, phrase length)
5. Build meditation voice guidelines for your content

## Directory Structure

```
Operations/TranscriptAnalysis/
├── README.md
├── Tools/
│   ├── download_meditation_videos.py      # NEW: Download videos with anti-blocking
│   ├── download_youtube_transcript.py     # Download transcripts only
│   └── analyze_meditation_voice.py        # Analyze voice + timing patterns
└── Data/
    ├── meditation_videos/                 # Downloaded videos
    ├── meditation_audio/                  # Audio-only downloads
    ├── transcripts/                       # SRT files with timestamps
    └── analysis_output/                   # Analysis results
        ├── meditation_voice_analysis.md   # Voice patterns report
        └── meditation_timing_analysis.md  # Timing/pacing report
```

## Quick Start

### 1. Download Meditation Video for Analysis

**Option A: Video + Transcript** (for complete analysis):
```bash
cd ~/YouTube_Meditation
source venv/bin/activate

python Operations/TranscriptAnalysis/Tools/download_meditation_videos.py \
  "https://www.youtube.com/watch?v=VIDEO_ID"
```

**Option B: Audio Only** (faster, smaller):
```bash
python Operations/TranscriptAnalysis/Tools/download_meditation_videos.py \
  "https://www.youtube.com/watch?v=VIDEO_ID" --audio-only
```

**Option C: Transcript Only** (for voice patterns only):
```bash
python Operations/TranscriptAnalysis/Tools/download_youtube_transcript.py \
  "https://www.youtube.com/watch?v=VIDEO_ID"
```

### 2. Analyze Downloaded Content

```bash
python Operations/TranscriptAnalysis/Tools/analyze_meditation_voice.py
```

This generates two reports:
- `meditation_voice_analysis.md` - Voice patterns, phrases, instructions
- `meditation_timing_analysis.md` - Pacing, pauses, speaking rate

### 3. Review Results

```bash
# Voice patterns
cat Operations/TranscriptAnalysis/Data/analysis_output/meditation_voice_analysis.md

# Timing data
cat Operations/TranscriptAnalysis/Data/analysis_output/meditation_timing_analysis.md
```

---

## Anti-Blocking Features

YouTube may block rapid downloads. The new downloader includes:

✅ Rate limiting (2-5 second delays between requests)
✅ Custom user agent
✅ Download speed limiting
✅ Automatic retry logic

**If you still get blocked**:
1. Wait 10-15 minutes
2. Download one video at a time
3. Use audio-only mode (less suspicious)

---

## What Gets Analyzed

### Voice Patterns

**Calming Phrases**:
- Breathing instructions (breathe in, exhale slowly)
- Release language (let go, soften)
- Awareness cues (notice, observe)
- Visualization (imagine, picture)

**Meditation Instructions**:
- Focus guidance (bring your attention to)
- Breath cues (with each breath)
- Permission statements (allow, let)
- Mind-wandering handling (if thoughts arise)

**Repetitive Patterns**:
- Meditation anchors (phrases that repeat)
- Common transitions
- Signature phrases

### Timing/Pacing Metrics

**Speaking Rate**:
- Words per minute (target: 60-90 WPM for meditation)
- Comparison to normal speech (150+ WPM)

**Phrase Timing**:
- Average phrase length (3-5 seconds ideal)
- Distribution of short vs long phrases

**Silence Analysis**:
- Percentage of total time that's silence
- Pause patterns (after breath cues, transitions)
- Meditation target: 20-30% silence

---

## Complete Workflow Example

### Goal: Create pacing guidelines for meditation scripts

```bash
cd ~/YouTube_Meditation
source venv/bin/activate

# 1. Download 3 popular meditation videos
python Operations/TranscriptAnalysis/Tools/download_meditation_videos.py \
  "https://www.youtube.com/watch?v=VIDEO_1"

# Wait 30 seconds between downloads
sleep 30

python Operations/TranscriptAnalysis/Tools/download_meditation_videos.py \
  "https://www.youtube.com/watch?v=VIDEO_2"

sleep 30

python Operations/TranscriptAnalysis/Tools/download_meditation_videos.py \
  "https://www.youtube.com/watch?v=VIDEO_3"

# 2. Analyze all downloaded transcripts
python Operations/TranscriptAnalysis/Tools/analyze_meditation_voice.py

# 3. Review timing results
cat Operations/TranscriptAnalysis/Data/analysis_output/meditation_timing_analysis.md

# You'll see:
# - Average speaking rate: 72 WPM
# - Average phrase length: 3.8 seconds
# - Average silence: 24% of total time
# 
# Use these metrics for your script templates!
```

---

## Integration with Voice Adaptation

See `VOICE_ADAPTATION_GUIDE.md` for how to use this analysis to:

1. **Understand meditation pacing** - Extract timing patterns
2. **Learn meditation language** - Build phrase library
3. **Adapt Dan's voice** - Blend authentic voice with meditation requirements
4. **Create script templates** - Build reusable structures
5. **Test and refine** - Validate pacing matches analysis

---

## Tips & Best Practices

**Download Strategy**:
- Start with 5-10 meditation videos from different creators
- Choose videos 10-20 minutes long (similar to your target length)
- Mix guided meditations (body scan, breath work, etc.)
- Avoid very short (<5 min) or very long (>30 min) videos

**Analysis Strategy**:
- Look for patterns that appear across MULTIPLE videos
- Note phrases that repeat within a single video (anchors)
- Compare timing across different meditation styles
- Identify what feels calming vs instructional

**Voice Adaptation**:
- Don't copy competitor phrases - extract patterns
- Preserve Dan's authentic voice (Both/And, vulnerable authority)
- Use timing data to calibrate script pacing
- Test with sample audio before full production

---

## Dependencies

Already installed in project venv:
- `yt-dlp` - YouTube video/transcript download
- Python standard library (`pathlib`, `re`, `collections`)

No additional dependencies required.

---

## Troubleshooting

**"No .srt files found"**:
- Make sure you downloaded transcripts (not just video)
- Check `Data/transcripts/` directory
- Some videos don't have captions - try different videos

**"HTTP Error 429: Too Many Requests"**:
- YouTube rate limit hit
- Wait 15 minutes and try again
- Use `--audio-only` mode
- Download one video at a time with delays

**"Permission denied"**:
- Make scripts executable: `chmod +x Operations/TranscriptAnalysis/Tools/*.py`

**Analysis shows 0 results**:
- Check that SRT files have content
- Verify they're in the correct directory
- Look for error messages in analysis output

---

## See Also

- `VOICE_ADAPTATION_GUIDE.md` - Complete pipeline for adapting voice
- `INTEGRATION_GUIDE.md` - All integrated systems
- `/youtube-transcribe` command - Global transcript download skill

---

**Adapted from**: Fruitful AI Content project's brand voice extraction system  
**Purpose**: Build meditation-specific voice and pacing patterns
