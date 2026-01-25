# YouTube Transcript Analysis System

Extract and analyze voice patterns from YouTube meditation videos.

## Overview

This system allows you to:
1. Download transcripts from YouTube meditation videos
2. Analyze meditation-specific voice patterns
3. Extract calming phrases, pacing patterns, and meditation language
4. Build a meditation voice reference library

## Directory Structure

```
Operations/TranscriptAnalysis/
├── README.md
├── Tools/
│   ├── download_youtube_transcript.py    # Download YouTube transcripts
│   └── analyze_meditation_voice.py       # Analyze meditation voice patterns
└── Data/
    ├── transcripts/                      # Downloaded SRT files
    └── analysis_output/                  # Analysis results
```

## Usage

### 1. Download YouTube Transcript

```bash
# Activate virtual environment
cd ~/YouTube_Meditation
source venv/bin/activate

# Download transcript from a meditation video
python Operations/TranscriptAnalysis/Tools/download_youtube_transcript.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

The transcript will be saved as an SRT file in `Operations/TranscriptAnalysis/Data/transcripts/`

### 2. Analyze Meditation Voice Patterns

Once you have one or more transcripts downloaded:

```bash
python Operations/TranscriptAnalysis/Tools/analyze_meditation_voice.py
```

This will:
- Process all .srt files in the transcripts directory
- Extract calming phrases and meditation instructions
- Identify repetitive patterns (meditation anchors)
- Analyze pacing and style characteristics
- Generate a report in `Data/analysis_output/meditation_voice_analysis.md`

## What It Extracts

### Calming Phrases
- Breathing instructions
- Release/relaxation language
- Awareness cues
- Visualization prompts
- Mood-setting words
- Affirmations

### Meditation Instructions
- Focus instructions
- Breath guidance
- Permission statements
- Mind-wandering handling
- Pacing cues

### Repetitive Patterns
- Meditation anchors (phrases that repeat)
- Common transitions
- Signature phrases

### Pacing Analysis
- Pause indicators
- Slow pacing words
- Breath references
- Present moment language
- Body awareness cues
- Emotional vocabulary

## Example Workflow

```bash
# 1. Download transcripts from competitor meditation channels
python Tools/download_youtube_transcript.py "https://youtube.com/watch?v=meditation1"
python Tools/download_youtube_transcript.py "https://youtube.com/watch?v=meditation2"
python Tools/download_youtube_transcript.py "https://youtube.com/watch?v=meditation3"

# 2. Analyze all downloaded transcripts
python Tools/analyze_meditation_voice.py

# 3. Review the analysis
cat Data/analysis_output/meditation_voice_analysis.md
```

## Integration with Voice Generation

Use the extracted patterns to:
- Guide meditation script writing
- Identify effective calming phrases
- Understand optimal pacing
- Learn meditation-specific language patterns
- Build consistent voice across videos

## Dependencies

Already installed in project venv:
- yt-dlp (YouTube transcript download)
- python standard library (pathlib, re, collections)

## Notes

- YouTube auto-generated transcripts may have minor errors
- Manual transcripts (if available) are more accurate
- Analyze multiple successful meditation videos to find common patterns
- Look for phrases that appear across multiple sources
- Pay attention to pacing patterns - meditation uses slower, more deliberate language

---

**Adapted from**: Fruitful AI Content project's brand voice extraction system
**Purpose**: Build meditation-specific voice patterns for YouTube content
