#!/usr/bin/env python3
"""
Download top meditation videos and their timestamped captions for timing analysis.
"""

import os
import subprocess
import json
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent
DOWNLOADS_DIR = BASE_DIR / "downloads"
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"

# Ensure directories exist
DOWNLOADS_DIR.mkdir(exist_ok=True)
TRANSCRIPTS_DIR.mkdir(exist_ok=True)

# Video search queries
VIDEOS = [
    {
        "id": "01_gratitude_5min",
        "search": "ytsearch1:Great Meditation 10 minute morning gratitude",
        "theme": "gratitude",
        "duration": "5-10min"
    },
    {
        "id": "02_manifestation_5min",
        "search": "ytsearch1:5 minute powerful manifestation meditation guided",
        "theme": "manifestation",
        "duration": "5min"
    },
    {
        "id": "03_manifestation_10min",
        "search": "ytsearch1:PowerThoughts Meditation Club 10 minute manifestation",
        "theme": "manifestation",
        "duration": "10min"
    },
    {
        "id": "04_gratitude_10min",
        "search": "ytsearch1:The Mindful Movement gratitude meditation 10 minutes",
        "theme": "gratitude",
        "duration": "10min"
    },
    {
        "id": "05_sleep_30min",
        "search": "ytsearch1:Jason Stephenson 30 minute sleep meditation",
        "theme": "sleep",
        "duration": "30min"
    },
    {
        "id": "06_manifestation_30min",
        "search": "ytsearch1:Dr Amiett Kumar manifestation meditation 20 minutes",
        "theme": "manifestation",
        "duration": "20-30min"
    },
    {
        "id": "07_sleep_60min",
        "search": "ytsearch1:Jason Stephenson floating among the stars",
        "theme": "sleep",
        "duration": "60min"
    },
    {
        "id": "08_sleep_60min_hypnosis",
        "search": "ytsearch1:Michael Sealey sleep hypnosis 1 hour",
        "theme": "sleep",
        "duration": "60min"
    }
]

def download_video(video_info):
    """Download video audio and captions."""
    video_id = video_info["id"]
    search_query = video_info["search"]

    print(f"\n{'='*60}")
    print(f"Downloading: {video_id}")
    print(f"Search: {search_query}")
    print(f"{'='*60}\n")

    # Output template
    output_template = str(DOWNLOADS_DIR / f"{video_id}.%(ext)s")

    # yt-dlp command with browser cookies
    cmd = [
        "yt-dlp",
        search_query,
        "--cookies-from-browser", "firefox",  # Try firefox first
        "--format", "bestaudio",
        "--extract-audio",
        "--audio-format", "mp3",
        "--write-auto-sub",
        "--write-sub",
        "--sub-lang", "en",
        "--sub-format", "vtt",
        "--convert-subs", "vtt",
        "--write-info-json",
        "--output", output_template,
        "--no-playlist"
    ]

    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"✓ Downloaded: {video_id}")

        # Try to load and display metadata
        json_file = DOWNLOADS_DIR / f"{video_id}.info.json"
        if json_file.exists():
            with open(json_file) as f:
                info = json.load(f)
                print(f"  Title: {info.get('title', 'N/A')}")
                print(f"  Duration: {info.get('duration', 'N/A')} seconds")
                print(f"  Views: {info.get('view_count', 'N/A'):,}")
                print(f"  Channel: {info.get('channel', 'N/A')}")

        return True

    except subprocess.CalledProcessError as e:
        print(f"✗ Error downloading {video_id}: {e}")
        print(f"  stderr: {e.stderr}")
        return False

def organize_captions():
    """Move caption files to transcripts directory."""
    print(f"\n{'='*60}")
    print("Organizing captions...")
    print(f"{'='*60}\n")

    caption_count = 0
    for vtt_file in DOWNLOADS_DIR.glob("*.vtt"):
        dest = TRANSCRIPTS_DIR / vtt_file.name
        vtt_file.rename(dest)
        caption_count += 1
        print(f"✓ Moved: {vtt_file.name}")

    print(f"\nTotal captions moved: {caption_count}")

def main():
    """Main execution."""
    print("="*60)
    print("MEDITATION VIDEO DOWNLOAD FOR TIMING ANALYSIS")
    print("="*60)
    print(f"\nDownload directory: {DOWNLOADS_DIR}")
    print(f"Transcripts directory: {TRANSCRIPTS_DIR}")
    print(f"\nVideos to download: {len(VIDEOS)}")

    success_count = 0
    fail_count = 0

    for video in VIDEOS:
        if download_video(video):
            success_count += 1
        else:
            fail_count += 1

    # Organize captions
    organize_captions()

    # Summary
    print(f"\n{'='*60}")
    print("DOWNLOAD SUMMARY")
    print(f"{'='*60}")
    print(f"✓ Successful: {success_count}/{len(VIDEOS)}")
    print(f"✗ Failed: {fail_count}/{len(VIDEOS)}")
    print(f"\nNext step: Run timing_analysis.py to analyze pause patterns")

if __name__ == "__main__":
    main()
