#!/usr/bin/env python3
"""
Extract timestamped transcripts from meditation videos using youtube-transcript-api.
This approach works reliably without bot protection issues.
"""

import json
from pathlib import Path
from youtube_transcript_api import YouTubeTranscriptApi

# Base directory
BASE_DIR = Path(__file__).parent
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"

# Ensure directory exists
TRANSCRIPTS_DIR.mkdir(exist_ok=True)

# Video IDs extracted from URLs in video_urls.txt
VIDEOS = [
    {"id": "01_gratitude_5min", "youtube_id": "VXEw31M4vW8", "theme": "gratitude", "duration": "10min"},
    {"id": "02_manifestation_5min", "youtube_id": "psx_NGVO4JQ", "theme": "manifestation", "duration": "5min"},
    {"id": "03_manifestation_10min", "youtube_id": "xEm-a0AhLu0", "theme": "manifestation", "duration": "10min"},
    {"id": "04_gratitude_10min", "youtube_id": "-2UdK96JpnU", "theme": "gratitude", "duration": "10min"},
    {"id": "05_sleep_30min", "youtube_id": "dpEGwJ6Iw0A", "theme": "sleep", "duration": "30min"},
    {"id": "06_manifestation_20min", "youtube_id": "R6gtRK2oBmU", "theme": "manifestation", "duration": "20min"},
    {"id": "07_sleep_60min", "youtube_id": "N4qCFFBrrgk", "theme": "sleep", "duration": "60min"},
    {"id": "08_sleep_60min_hypnosis", "youtube_id": "gBHLMkBnWB8", "theme": "sleep", "duration": "60min"},
]

def extract_transcript(video_info):
    """Extract transcript for a single video."""
    video_id = video_info["id"]
    youtube_id = video_info["youtube_id"]

    print(f"\n{'='*60}")
    print(f"Extracting: {video_id}")
    print(f"YouTube ID: {youtube_id}")
    print(f"Theme: {video_info['theme']} | Duration: {video_info['duration']}")
    print(f"{'='*60}")

    try:
        # Create API instance and fetch transcript
        api = YouTubeTranscriptApi()
        fetched_transcript = api.fetch(youtube_id, languages=["en"])

        # Convert FetchedTranscript to list of dicts
        transcript = [
            {
                "start": segment.start,
                "duration": segment.duration,
                "text": segment.text
            }
            for segment in fetched_transcript
        ]

        # Save raw transcript
        json_file = TRANSCRIPTS_DIR / f"{video_id}.json"
        with open(json_file, 'w') as f:
            json.dump(transcript, f, indent=2)

        # Calculate stats
        total_segments = len(transcript)
        total_duration = transcript[-1]['start'] + transcript[-1]['duration']
        total_text = ' '.join([seg['text'] for seg in transcript])
        word_count = len(total_text.split())

        print(f"✓ Success!")
        print(f"  Segments: {total_segments}")
        print(f"  Duration: {total_duration:.1f} seconds ({total_duration/60:.1f} minutes)")
        print(f"  Words: {word_count}")
        print(f"  Saved: {json_file.name}")

        return True

    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def main():
    """Main execution."""
    print("="*60)
    print("MEDITATION TRANSCRIPT EXTRACTION")
    print("Using youtube-transcript-api")
    print("="*60)
    print(f"\nTranscripts directory: {TRANSCRIPTS_DIR}")
    print(f"Videos to extract: {len(VIDEOS)}\n")

    success_count = 0
    fail_count = 0

    for video in VIDEOS:
        if extract_transcript(video):
            success_count += 1
        else:
            fail_count += 1

    # Summary
    print(f"\n{'='*60}")
    print("EXTRACTION SUMMARY")
    print(f"{'='*60}")
    print(f"✓ Successful: {success_count}/{len(VIDEOS)}")
    print(f"✗ Failed: {fail_count}/{len(VIDEOS)}")

    if success_count > 0:
        print(f"\nTranscripts saved in: {TRANSCRIPTS_DIR}/")
        print(f"Next step: Run analyze_timing.py to extract pause patterns")
    else:
        print(f"\nAll extractions failed. Check error messages above.")

if __name__ == "__main__":
    main()
