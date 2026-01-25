#!/usr/bin/env python3
"""
Download meditation videos using direct URLs.
Simpler approach without browser cookies.
"""

import os
import subprocess
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent
DOWNLOADS_DIR = BASE_DIR / "downloads"
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"
URLS_FILE = BASE_DIR / "video_urls.txt"

# Ensure directories exist
DOWNLOADS_DIR.mkdir(exist_ok=True)
TRANSCRIPTS_DIR.mkdir(exist_ok=True)

def load_video_urls():
    """Load video URLs from file."""
    videos = []

    with open(URLS_FILE, 'r') as f:
        for line in f:
            line = line.strip()
            # Skip comments and empty lines
            if not line or line.startswith('#'):
                continue

            parts = line.split('|')
            if len(parts) >= 4:
                videos.append({
                    'id': parts[0],
                    'url': parts[1],
                    'theme': parts[2],
                    'duration': parts[3]
                })

    return videos

def download_subtitles_only(video_info):
    """Download only subtitles (no video/audio) to save time and space."""
    video_id = video_info["id"]
    url = video_info["url"]

    print(f"\n{'='*60}")
    print(f"Downloading subtitles: {video_id}")
    print(f"URL: {url}")
    print(f"{'='*60}\n")

    # Output template
    output_template = str(DOWNLOADS_DIR / f"{video_id}.%(ext)s")

    # Try multiple subtitle download strategies
    strategies = [
        # Strategy 1: Auto-generated captions only (fastest)
        {
            "name": "Auto-generated captions",
            "cmd": [
                "yt-dlp",
                url,
                "--skip-download",
                "--write-auto-sub",
                "--sub-lang", "en",
                "--sub-format", "vtt",
                "--write-info-json",
                "--output", output_template
            ]
        },
        # Strategy 2: Any English subtitles
        {
            "name": "Manual or auto captions",
            "cmd": [
                "yt-dlp",
                url,
                "--skip-download",
                "--write-sub",
                "--write-auto-sub",
                "--sub-lang", "en",
                "--sub-format", "vtt",
                "--write-info-json",
                "--output", output_template
            ]
        },
        # Strategy 3: With user-agent spoofing
        {
            "name": "With user-agent",
            "cmd": [
                "yt-dlp",
                url,
                "--skip-download",
                "--write-auto-sub",
                "--sub-lang", "en",
                "--sub-format", "vtt",
                "--write-info-json",
                "--user-agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "--output", output_template
            ]
        }
    ]

    # Try each strategy
    for strategy in strategies:
        print(f"Trying: {strategy['name']}")
        try:
            result = subprocess.run(
                strategy['cmd'],
                check=True,
                capture_output=True,
                text=True,
                timeout=60
            )
            print(f"✓ Success with: {strategy['name']}")

            # Check if we got the subtitle file
            vtt_file = DOWNLOADS_DIR / f"{video_id}.en.vtt"
            if vtt_file.exists():
                print(f"✓ Subtitle file created: {vtt_file.name}")
                return True

        except subprocess.TimeoutExpired:
            print(f"✗ Timeout with {strategy['name']}")
            continue
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed with {strategy['name']}: {e}")
            if "Sign in" in e.stderr or "bot" in e.stderr:
                print("  (Bot detection - trying next strategy)")
            continue

    print(f"✗ All strategies failed for {video_id}")
    return False

def organize_files():
    """Move subtitle files to transcripts directory."""
    print(f"\n{'='*60}")
    print("Organizing files...")
    print(f"{'='*60}\n")

    caption_count = 0
    for vtt_file in DOWNLOADS_DIR.glob("*.vtt"):
        dest = TRANSCRIPTS_DIR / vtt_file.name
        vtt_file.rename(dest)
        caption_count += 1
        print(f"✓ Moved: {vtt_file.name}")

    print(f"\nTotal captions: {caption_count}")

def main():
    """Main execution."""
    print("="*60)
    print("MEDITATION SUBTITLE DOWNLOAD")
    print("="*60)

    if not URLS_FILE.exists():
        print(f"\n✗ URLs file not found: {URLS_FILE}")
        return

    videos = load_video_urls()

    print(f"\nDownload directory: {DOWNLOADS_DIR}")
    print(f"Transcripts directory: {TRANSCRIPTS_DIR}")
    print(f"\nVideos to download: {len(videos)}")

    success_count = 0
    fail_count = 0

    for video in videos:
        if download_subtitles_only(video):
            success_count += 1
        else:
            fail_count += 1

    # Organize files
    organize_files()

    # Summary
    print(f"\n{'='*60}")
    print("DOWNLOAD SUMMARY")
    print(f"{'='*60}")
    print(f"✓ Successful: {success_count}/{len(videos)}")
    print(f"✗ Failed: {fail_count}/{len(videos)}")

    if success_count > 0:
        print(f"\nNext step: Run analyze_timing.py")
    else:
        print(f"\nAll downloads failed. This is likely due to YouTube bot protection.")
        print(f"Manual alternative:")
        print(f"1. Open each video URL in your browser")
        print(f"2. Click the '...' menu → 'Show transcript'")
        print(f"3. Copy transcript and save to research/timing/transcripts/")

if __name__ == "__main__":
    main()
