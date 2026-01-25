#!/usr/bin/env python3
"""
ABOUTME: Downloads YouTube video transcripts in SRT format
ABOUTME: Uses yt-dlp to extract subtitles/transcripts
"""

import sys
import subprocess
from pathlib import Path

def download_transcript(youtube_url, output_dir=None):
    """
    Download transcript from YouTube video using yt-dlp
    
    Args:
        youtube_url: YouTube video URL or ID
        output_dir: Directory to save transcript (default: current/Data/transcripts)
    """
    if output_dir is None:
        output_dir = Path(__file__).parent.parent / 'Data' / 'transcripts'
    else:
        output_dir = Path(output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # yt-dlp command to download auto-generated or manual subtitles
    command = [
        'yt-dlp',
        '--skip-download',  # Don't download video
        '--write-auto-sub',  # Get auto-generated subtitles
        '--sub-lang', 'en',  # English subtitles
        '--sub-format', 'srt',  # SRT format
        '--output', str(output_dir / '%(title)s.%(ext)s'),
        youtube_url
    ]
    
    try:
        print(f"Downloading transcript from: {youtube_url}")
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print(f"✓ Transcript downloaded to: {output_dir}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error downloading transcript:")
        print(e.stderr)
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python download_youtube_transcript.py <youtube_url>")
        print("Example: python download_youtube_transcript.py https://www.youtube.com/watch?v=VIDEO_ID")
        sys.exit(1)
    
    youtube_url = sys.argv[1]
    download_transcript(youtube_url)

if __name__ == '__main__':
    main()
