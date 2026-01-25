#!/usr/bin/env python3
"""
Analyze meditation video timing patterns from VTT caption files.

Extracts:
- Speaking vs silence ratios
- Pause durations between segments
- Words per minute
- Timing patterns by video duration
"""

import re
import json
from pathlib import Path
from datetime import timedelta
from collections import defaultdict

# Base directory
BASE_DIR = Path(__file__).parent
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"
ANALYSIS_DIR = BASE_DIR / "analysis"
DOWNLOADS_DIR = BASE_DIR / "downloads"

# Ensure directories exist
ANALYSIS_DIR.mkdir(exist_ok=True)

def parse_vtt_timestamp(timestamp):
    """Convert VTT timestamp to seconds.

    Format: 00:00:12.500 or 00:12.500
    """
    parts = timestamp.strip().split(':')

    if len(parts) == 3:
        # HH:MM:SS.mmm
        hours, minutes, seconds = parts
        total_seconds = int(hours) * 3600 + int(minutes) * 60 + float(seconds)
    elif len(parts) == 2:
        # MM:SS.mmm
        minutes, seconds = parts
        total_seconds = int(minutes) * 60 + float(seconds)
    else:
        raise ValueError(f"Invalid timestamp format: {timestamp}")

    return total_seconds

def parse_json_transcript(json_path):
    """Parse JSON transcript file from youtube-transcript-api.

    Returns list of dicts: [{"start": 12.5, "end": 18.2, "text": "hello world"}, ...]
    """
    with open(json_path, 'r', encoding='utf-8') as f:
        raw_segments = json.load(f)

    segments = []

    for seg in raw_segments:
        start = seg['start']
        duration = seg['duration']
        end = start + duration
        text = seg['text']

        segments.append({
            'start': start,
            'end': end,
            'duration': duration,
            'text': text,
            'word_count': len(text.split())
        })

    return segments

def parse_vtt_file(vtt_path):
    """Parse VTT caption file and extract timestamped segments.

    Returns list of dicts: [{"start": 12.5, "end": 18.2, "text": "hello world"}, ...]
    """
    with open(vtt_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split by double newline to get caption blocks
    blocks = content.split('\n\n')

    segments = []

    for block in blocks:
        lines = block.strip().split('\n')

        # Skip header and empty blocks
        if not lines or 'WEBVTT' in lines[0] or '-->' not in block:
            continue

        # Find timestamp line
        timestamp_line = None
        text_lines = []

        for line in lines:
            if '-->' in line:
                timestamp_line = line
            elif timestamp_line and line.strip():
                # Remove HTML tags and formatting
                clean_line = re.sub(r'<[^>]+>', '', line)
                if clean_line.strip():
                    text_lines.append(clean_line.strip())

        if timestamp_line and text_lines:
            # Parse timestamps
            match = re.search(r'([\d:\.]+)\s+-->\s+([\d:\.]+)', timestamp_line)
            if match:
                start_time = parse_vtt_timestamp(match.group(1))
                end_time = parse_vtt_timestamp(match.group(2))
                text = ' '.join(text_lines)

                segments.append({
                    'start': start_time,
                    'end': end_time,
                    'duration': end_time - start_time,
                    'text': text,
                    'word_count': len(text.split())
                })

    return segments

def calculate_pauses(segments):
    """Calculate pause durations between speaking segments."""
    pauses = []

    for i in range(len(segments) - 1):
        current_end = segments[i]['end']
        next_start = segments[i + 1]['start']
        pause_duration = next_start - current_end

        if pause_duration > 0:
            pauses.append({
                'after_text': segments[i]['text'],
                'before_text': segments[i + 1]['text'],
                'duration': pause_duration,
                'timestamp': current_end
            })

    return pauses

def analyze_video(video_id, transcript_path, info_path):
    """Analyze timing for a single video."""
    print(f"\n{'='*60}")
    print(f"Analyzing: {video_id}")
    print(f"{'='*60}\n")

    # Load metadata
    metadata = {}
    if info_path.exists():
        with open(info_path) as f:
            info = json.load(f)
            metadata = {
                'title': info.get('title', 'N/A'),
                'duration': info.get('duration', 0),
                'views': info.get('view_count', 0),
                'channel': info.get('channel', 'N/A'),
                'url': info.get('webpage_url', 'N/A')
            }
            print(f"Title: {metadata['title']}")
            print(f"Duration: {metadata['duration']} seconds ({metadata['duration']//60} min)")
            print(f"Channel: {metadata['channel']}")
            print(f"Views: {metadata['views']:,}\n")

    # Parse captions - support both JSON and VTT formats
    if transcript_path.suffix == '.json':
        segments = parse_json_transcript(transcript_path)
    else:
        segments = parse_vtt_file(transcript_path)

    pauses = calculate_pauses(segments)

    # Calculate statistics
    total_speaking_time = sum(s['duration'] for s in segments)
    total_pause_time = sum(p['duration'] for p in pauses)
    total_words = sum(s['word_count'] for s in segments)
    video_duration = metadata.get('duration', segments[-1]['end'] if segments else 0)

    speaking_percentage = (total_speaking_time / video_duration * 100) if video_duration > 0 else 0
    silence_percentage = 100 - speaking_percentage

    words_per_minute = (total_words / (total_speaking_time / 60)) if total_speaking_time > 0 else 0

    # Pause categorization
    short_pauses = [p for p in pauses if p['duration'] < 3]
    medium_pauses = [p for p in pauses if 3 <= p['duration'] < 8]
    long_pauses = [p for p in pauses if 8 <= p['duration'] < 15]
    very_long_pauses = [p for p in pauses if p['duration'] >= 15]

    avg_pause = sum(p['duration'] for p in pauses) / len(pauses) if pauses else 0

    # Print analysis
    print("TIMING STATISTICS:")
    print(f"  Total segments: {len(segments)}")
    print(f"  Total pauses: {len(pauses)}")
    print(f"  Video duration: {video_duration:.1f}s ({video_duration//60}min {video_duration%60:.0f}s)")
    print(f"  Total speaking time: {total_speaking_time:.1f}s ({speaking_percentage:.1f}%)")
    print(f"  Total silence time: {total_pause_time:.1f}s ({silence_percentage:.1f}%)")
    print(f"  Total words: {total_words}")
    print(f"  Words per minute: {words_per_minute:.1f} WPM")

    print(f"\nPAUSE DISTRIBUTION:")
    print(f"  Short (< 3s): {len(short_pauses)} pauses, avg {sum(p['duration'] for p in short_pauses)/len(short_pauses):.1f}s" if short_pauses else "  Short (< 3s): 0 pauses")
    print(f"  Medium (3-8s): {len(medium_pauses)} pauses, avg {sum(p['duration'] for p in medium_pauses)/len(medium_pauses):.1f}s" if medium_pauses else "  Medium (3-8s): 0 pauses")
    print(f"  Long (8-15s): {len(long_pauses)} pauses, avg {sum(p['duration'] for p in long_pauses)/len(long_pauses):.1f}s" if long_pauses else "  Long (8-15s): 0 pauses")
    print(f"  Very Long (15s+): {len(very_long_pauses)} pauses, avg {sum(p['duration'] for p in very_long_pauses)/len(very_long_pauses):.1f}s" if very_long_pauses else "  Very Long (15s+): 0 pauses")
    print(f"  Average pause: {avg_pause:.1f}s")

    # Return results
    return {
        'video_id': video_id,
        'metadata': metadata,
        'stats': {
            'total_segments': len(segments),
            'total_pauses': len(pauses),
            'video_duration': video_duration,
            'speaking_time': total_speaking_time,
            'silence_time': total_pause_time,
            'speaking_percentage': speaking_percentage,
            'silence_percentage': silence_percentage,
            'total_words': total_words,
            'words_per_minute': words_per_minute,
            'average_pause': avg_pause,
            'pause_distribution': {
                'short': len(short_pauses),
                'medium': len(medium_pauses),
                'long': len(long_pauses),
                'very_long': len(very_long_pauses)
            }
        },
        'segments': segments,
        'pauses': pauses
    }

def generate_timing_report(results):
    """Generate comprehensive timing report."""
    report_path = ANALYSIS_DIR / "TIMING_REPORT.md"

    # Group by duration category
    by_duration = defaultdict(list)
    for result in results:
        duration = result['metadata'].get('duration', 0)
        if duration < 600:  # < 10 min
            by_duration['5-10min'].append(result)
        elif duration < 1800:  # < 30 min
            by_duration['10-30min'].append(result)
        elif duration < 3600:  # < 60 min
            by_duration['30-60min'].append(result)
        else:
            by_duration['60min+'].append(result)

    with open(report_path, 'w') as f:
        f.write("# Meditation Timing Analysis Report\n\n")
        f.write("**Analysis Date**: 2026-01-25\n")
        f.write(f"**Videos Analyzed**: {len(results)}\n\n")
        f.write("---\n\n")

        # Overall patterns
        f.write("## Overall Patterns\n\n")

        avg_speaking_pct = sum(r['stats']['speaking_percentage'] for r in results) / len(results)
        avg_wpm = sum(r['stats']['words_per_minute'] for r in results) / len(results)
        avg_pause = sum(r['stats']['average_pause'] for r in results) / len(results)

        f.write(f"**Average Speaking Time**: {avg_speaking_pct:.1f}% of video\n")
        f.write(f"**Average Silence Time**: {100-avg_speaking_pct:.1f}% of video\n")
        f.write(f"**Average Words Per Minute**: {avg_wpm:.1f} WPM (normal speech: 125-150 WPM)\n")
        f.write(f"**Average Pause Duration**: {avg_pause:.1f} seconds\n\n")

        # By duration
        f.write("## Patterns by Video Duration\n\n")

        for duration_cat in ['5-10min', '10-30min', '30-60min', '60min+']:
            vids = by_duration.get(duration_cat, [])
            if not vids:
                continue

            f.write(f"### {duration_cat} Videos ({len(vids)} analyzed)\n\n")

            avg_speak = sum(v['stats']['speaking_percentage'] for v in vids) / len(vids)
            avg_wpm_cat = sum(v['stats']['words_per_minute'] for v in vids) / len(vids)
            avg_pause_cat = sum(v['stats']['average_pause'] for v in vids) / len(vids)

            f.write(f"- **Speaking**: {avg_speak:.1f}% | **Silence**: {100-avg_speak:.1f}%\n")
            f.write(f"- **Words/Minute**: {avg_wpm_cat:.1f} WPM\n")
            f.write(f"- **Average Pause**: {avg_pause_cat:.1f}s\n\n")

            # List videos in category
            for vid in vids:
                f.write(f"  - **{vid['video_id']}**: {vid['metadata'].get('title', 'N/A')}\n")
                f.write(f"    - {vid['stats']['speaking_percentage']:.1f}% speaking, ")
                f.write(f"{vid['stats']['words_per_minute']:.1f} WPM, ")
                f.write(f"{vid['stats']['average_pause']:.1f}s avg pause\n")

            f.write("\n")

        # Individual video details
        f.write("## Individual Video Analysis\n\n")

        for result in results:
            f.write(f"### {result['video_id']}\n\n")
            f.write(f"**Title**: {result['metadata'].get('title', 'N/A')}\n")
            f.write(f"**Channel**: {result['metadata'].get('channel', 'N/A')}\n")
            f.write(f"**Duration**: {result['metadata'].get('duration', 0)//60}:{result['metadata'].get('duration', 0)%60:02d}\n")
            f.write(f"**Views**: {result['metadata'].get('views', 0):,}\n")
            f.write(f"**URL**: {result['metadata'].get('url', 'N/A')}\n\n")

            stats = result['stats']
            f.write(f"**Timing Statistics**:\n")
            f.write(f"- Speaking: {stats['speaking_percentage']:.1f}% ({stats['speaking_time']:.0f}s)\n")
            f.write(f"- Silence: {stats['silence_percentage']:.1f}% ({stats['silence_time']:.0f}s)\n")
            f.write(f"- Words/Minute: {stats['words_per_minute']:.1f} WPM\n")
            f.write(f"- Average Pause: {stats['average_pause']:.1f}s\n")
            f.write(f"- Total Words: {stats['total_words']}\n\n")

            dist = stats['pause_distribution']
            f.write(f"**Pause Distribution**:\n")
            f.write(f"- Short (< 3s): {dist['short']} pauses\n")
            f.write(f"- Medium (3-8s): {dist['medium']} pauses\n")
            f.write(f"- Long (8-15s): {dist['long']} pauses\n")
            f.write(f"- Very Long (15s+): {dist['very_long']} pauses\n\n")

            f.write("---\n\n")

        # Recommendations
        f.write("## Recommendations for Script Writing\n\n")
        f.write("Based on the analysis of top-performing meditation videos:\n\n")
        f.write("### Timing Guidelines\n\n")
        f.write(f"1. **Speaking Ratio**: Aim for {avg_speaking_pct:.0f}% speaking, {100-avg_speaking_pct:.0f}% silence\n")
        f.write(f"2. **Speaking Pace**: {avg_wpm:.0f} words per minute (much slower than normal speech)\n")
        f.write(f"3. **Pause Duration**: Average {avg_pause:.0f} seconds between segments\n\n")

        f.write("### Pause Notation System\n\n")
        f.write("```\n")
        f.write("~ = Short pause (2-3 seconds) - after brief instruction\n")
        f.write("~~ = Medium pause (5-8 seconds) - after affirmation or visualization\n")
        f.write("~~~ = Long pause (10-15 seconds) - for breathing or contemplation\n")
        f.write("~~~~ = Very long pause (20+ seconds) - deep meditation periods\n")
        f.write("```\n\n")

        f.write("### Example Script with Timing\n\n")
        f.write("```\n")
        f.write("Welcome to this meditation. Find a comfortable position. ~\n\n")
        f.write("Take a deep breath in... and slowly exhale. ~~\n\n")
        f.write("Feel your body beginning to relax. Allow any tension to melt away. ~~\n\n")
        f.write("(Continue with your visualization or affirmations) ~~~\n")
        f.write("```\n\n")

    print(f"\n✓ Report saved to: {report_path}")
    return report_path

def main():
    """Main execution."""
    print("="*60)
    print("MEDITATION TIMING ANALYSIS")
    print("="*60)

    # Find all transcript files (JSON or VTT)
    json_files = list(TRANSCRIPTS_DIR.glob("*.json"))
    vtt_files = list(TRANSCRIPTS_DIR.glob("*.vtt"))
    transcript_files = json_files + vtt_files

    if not transcript_files:
        print("\n✗ No transcript files found in transcripts directory")
        print(f"  Expected location: {TRANSCRIPTS_DIR}")
        print("\nPlease run extract_transcripts.py first.")
        return

    print(f"\nFound {len(transcript_files)} transcript files")
    print(f"  JSON: {len(json_files)}")
    print(f"  VTT: {len(vtt_files)}")

    results = []

    for transcript_path in transcript_files:
        # Extract video ID from filename
        video_id = transcript_path.stem
        info_path = DOWNLOADS_DIR / f"{video_id}.info.json"

        try:
            result = analyze_video(video_id, transcript_path, info_path)
            results.append(result)

            # Save individual analysis
            output_path = ANALYSIS_DIR / f"{video_id}_analysis.json"
            with open(output_path, 'w') as f:
                json.dump(result, f, indent=2)
            print(f"✓ Saved analysis: {output_path.name}")

        except Exception as e:
            print(f"✗ Error analyzing {video_id}: {e}")
            import traceback
            traceback.print_exc()

    # Generate comprehensive report
    if results:
        generate_timing_report(results)

        print(f"\n{'='*60}")
        print("ANALYSIS COMPLETE")
        print(f"{'='*60}")
        print(f"✓ Videos analyzed: {len(results)}")
        print(f"✓ Reports saved to: {ANALYSIS_DIR}")
        print(f"\nNext steps:")
        print("1. Review TIMING_REPORT.md for patterns")
        print("2. Use timing templates for script writing")
        print("3. Apply pause notation system to meditation scripts")

if __name__ == "__main__":
    main()
