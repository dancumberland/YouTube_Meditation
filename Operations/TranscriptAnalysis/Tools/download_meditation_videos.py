#!/usr/bin/env python3
"""
ABOUTME: Downloads meditation videos from YouTube with anti-blocking measures
ABOUTME: Includes transcripts with precise timing for pacing analysis
"""

import sys
import subprocess
import time
from pathlib import Path

def download_meditation_video(youtube_url, output_dir=None, video_only=False):
    """
    Download meditation video with transcript and timing data.
    Uses anti-blocking measures to avoid YouTube rate limits.
    
    Args:
        youtube_url: YouTube video URL
        output_dir: Directory to save files (default: Data/meditation_videos)
        video_only: If True, skip transcript download
    """
    if output_dir is None:
        base_dir = Path(__file__).parent.parent / 'Data'
        output_dir = base_dir / 'meditation_videos'
    else:
        output_dir = Path(output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    transcript_dir = Path(__file__).parent.parent / 'Data' / 'transcripts'
    transcript_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Downloading from: {youtube_url}")
    print(f"Output directory: {output_dir}")
    
    # Download transcript with timing (SRT format - has precise timestamps)
    if not video_only:
        print("\n[1/2] Downloading transcript with timing data...")
        transcript_command = [
            'yt-dlp',
            '--skip-download',              # Don't download video
            '--write-auto-sub',             # Get auto-generated subtitles
            '--write-sub',                  # Also try manual subtitles (better quality)
            '--sub-lang', 'en',             # English
            '--sub-format', 'srt',          # SRT format (has timestamps)
            '--sleep-interval', '2',        # Wait 2 seconds between requests
            '--max-sleep-interval', '5',    # Random sleep up to 5 seconds
            '--output', str(transcript_dir / '%(title)s.%(ext)s'),
            youtube_url
        ]
        
        try:
            subprocess.run(transcript_command, check=True, capture_output=True, text=True)
            print(f"✓ Transcript downloaded to: {transcript_dir}")
        except subprocess.CalledProcessError as e:
            print(f"⚠ Warning: Could not download transcript")
            print(e.stderr)
    
    # Download video (for visual timing reference if needed)
    print("\n[2/2] Downloading video...")
    video_command = [
        'yt-dlp',
        '-f', 'best[ext=mp4][height<=1080]',  # Best MP4 up to 1080p
        '--sleep-interval', '2',               # Anti-blocking: wait between requests
        '--max-sleep-interval', '5',           # Random sleep
        '--limit-rate', '2M',                  # Limit to 2MB/s (less suspicious)
        '--user-agent', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
        '--output', str(output_dir / '%(title)s.%(ext)s'),
        youtube_url
    ]
    
    try:
        result = subprocess.run(video_command, check=True, capture_output=True, text=True)
        print(f"✓ Video downloaded to: {output_dir}")
        print("\n" + "="*60)
        print("SUCCESS! Files ready for analysis.")
        print("="*60)
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error downloading video:")
        print(e.stderr)
        if 'HTTP Error 429' in e.stderr or 'Too Many Requests' in e.stderr:
            print("\n⚠ YouTube rate limit detected.")
            print("Solutions:")
            print("1. Wait 10-15 minutes and try again")
            print("2. Use --cookies-from-browser chrome (requires browser on VPS)")
            print("3. Download in smaller batches with delays")
        return False

def download_audio_only(youtube_url, output_dir=None):
    """
    Download just the audio (faster, smaller files).
    Good for timing analysis when you don't need video.
    """
    if output_dir is None:
        output_dir = Path(__file__).parent.parent / 'Data' / 'meditation_audio'
    else:
        output_dir = Path(output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Downloading audio from: {youtube_url}")
    
    command = [
        'yt-dlp',
        '-x',                              # Extract audio only
        '--audio-format', 'mp3',           # Convert to MP3
        '--audio-quality', '0',            # Best quality
        '--sleep-interval', '2',
        '--max-sleep-interval', '5',
        '--output', str(output_dir / '%(title)s.%(ext)s'),
        youtube_url
    ]
    
    try:
        subprocess.run(command, check=True, capture_output=True, text=True)
        print(f"✓ Audio downloaded to: {output_dir}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error downloading audio:")
        print(e.stderr)
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python download_meditation_videos.py <youtube_url> [--audio-only]")
        print("")
        print("Examples:")
        print("  # Download video + transcript with timing")
        print("  python download_meditation_videos.py 'https://www.youtube.com/watch?v=VIDEO_ID'")
        print("")
        print("  # Download audio only (faster, smaller)")
        print("  python download_meditation_videos.py 'https://www.youtube.com/watch?v=VIDEO_ID' --audio-only")
        sys.exit(1)
    
    youtube_url = sys.argv[1]
    audio_only = '--audio-only' in sys.argv
    
    if audio_only:
        download_audio_only(youtube_url)
    else:
        download_meditation_video(youtube_url)

if __name__ == '__main__':
    main()
