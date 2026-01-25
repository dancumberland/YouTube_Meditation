#!/usr/bin/env python3
"""
ABOUTME: Analyzes meditation voice patterns from YouTube transcripts
ABOUTME: Extracts calming phrases, pacing patterns, and meditation-specific language
"""

import re
from pathlib import Path
from collections import Counter, defaultdict

def clean_srt_text(srt_path):
    """Extract dialogue from SRT file"""
    with open(srt_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    blocks = content.strip().split('\n\n')
    dialogue = []
    
    for block in blocks:
        lines = block.split('\n')
        text_lines = [l for l in lines if not re.match(r'^\d+$', l.strip()) and not '-->' in l and l.strip()]
        if text_lines:
            dialogue.extend(text_lines)
    
    clean_text = ' '.join(dialogue)
    clean_text = re.sub(r'\s+', ' ', clean_text)
    clean_text = re.sub(r'\[Music\]', '', clean_text)
    return clean_text.strip()

def extract_sentences(text):
    """Split text into sentences"""
    sentences = re.split(r'[.!?]+\s+', text)
    return [s.strip() for s in sentences if len(s.strip()) > 5]

def find_calming_phrases(sentences):
    """Find calming and soothing meditation phrases"""
    calming = []
    
    patterns = [
        (r"^(breathe|take a (deep )?breath|inhale|exhale)\s+.{5,200}[.!?]?", "breathing"),
        (r"^(let (go|it go)|release|relax|soften)\s+.{5,200}[.!?]?", "release"),
        (r"^(notice|observe|become aware|pay attention to)\s+.{5,200}[.!?]?", "awareness"),
        (r"^(imagine|visualize|picture|see)\s+.{5,200}[.!?]?", "visualization"),
        (r"(peace|calm|tranquil|serene|still|quiet|gentle|soft)", "mood"),
        (r"^(you are|you're|feeling)\s+(safe|peaceful|calm|relaxed|at ease)\s*.{0,150}[.!?]?", "affirmation"),
    ]
    
    for sentence in sentences:
        for pattern, category in patterns:
            if re.search(pattern, sentence, re.IGNORECASE):
                calming.append({
                    'text': sentence[:300],
                    'category': category
                })
                break
    
    return calming

def find_meditation_instructions(sentences):
    """Find meditation guidance and instructions"""
    instructions = []
    
    instruction_patterns = [
        (r"^(bring your attention|focus on|direct your awareness)\s+.{5,200}[.!?]?", "focus_instruction"),
        (r"^(as you (breathe|inhale|exhale)|with each breath)\s+.{5,200}[.!?]?", "breath_guidance"),
        (r"^(allow|let|permit)\s+.{5,200}[.!?]?", "permission"),
        (r"^(if (you notice|your mind wanders|thoughts arise))\s+.{5,200}[.!?]?", "mind_wandering"),
        (r"^(gently|softly|slowly)\s+.{5,200}[.!?]?", "pacing"),
    ]
    
    for sentence in sentences:
        for pattern, instruction_type in instruction_patterns:
            if re.search(pattern, sentence, re.IGNORECASE):
                instructions.append({
                    'text': sentence[:300],
                    'type': instruction_type
                })
                break
    
    return instructions

def find_repetitive_patterns(text):
    """Find phrases that repeat (meditation often uses repetition)"""
    phrases = defaultdict(int)
    
    # Common meditation phrases
    meditation_phrases = [
        r"breathe in",
        r"breathe out",
        r"let go",
        r"be present",
        r"in this moment",
        r"with each breath",
        r"notice",
        r"gently",
        r"softly",
        r"peacefully",
        r"calmly",
    ]
    
    for pattern in meditation_phrases:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            phrases[pattern] += len(matches)
    
    # Find repeated multi-word phrases
    words = text.lower().split()
    for i in range(len(words) - 2):
        three_word = ' '.join(words[i:i+3])
        if len(three_word) > 10 and len(three_word) < 40:
            phrases[three_word] += 1
    
    # Filter to meaningful repetitions
    return {k: v for k, v in phrases.items() if v >= 2}

def analyze_pacing_patterns(text):
    """Identify pacing characteristics for meditation"""
    patterns = {
        'pause_indicators': len(re.findall(r'\.\.\.|pause|silence|stillness', text, re.IGNORECASE)),
        'slow_pacing_words': len(re.findall(r'\b(slowly|gently|softly|gradually|peacefully)\b', text, re.IGNORECASE)),
        'breath_references': len(re.findall(r'\b(breath|breathe|inhale|exhale|breathing)\b', text, re.IGNORECASE)),
        'present_moment': len(re.findall(r'\b(now|present|here|this moment|right now)\b', text, re.IGNORECASE)),
        'body_awareness': len(re.findall(r'\b(body|physical|sensation|feeling|tension)\b', text, re.IGNORECASE)),
        'emotional_words': len(re.findall(r'\b(peace|calm|relax|ease|comfort|safe|gentle)\b', text, re.IGNORECASE)),
    }
    
    return patterns

def main():
    transcript_dir = Path(__file__).parent.parent / 'Data' / 'transcripts'
    output_dir = Path(__file__).parent.parent / 'Data' / 'analysis_output'
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Process all SRT files in the transcripts directory
    srt_files = list(transcript_dir.glob('*.srt'))
    
    if not srt_files:
        print(f"No .srt files found in {transcript_dir}")
        print("Please add YouTube meditation transcript files (.srt) to the transcripts directory.")
        return
    
    print(f"Analyzing {len(srt_files)} meditation transcripts for voice patterns...\n")
    
    all_calming_phrases = []
    all_instructions = []
    all_repetitive = Counter()
    all_pacing = defaultdict(int)
    
    for srt_file in srt_files:
        print(f"Analyzing {srt_file.name}...")
        
        text = clean_srt_text(srt_file)
        sentences = extract_sentences(text)
        
        # Extract patterns
        calming = find_calming_phrases(sentences)
        for c in calming:
            c['source'] = srt_file.stem
        all_calming_phrases.extend(calming)
        
        instructions = find_meditation_instructions(sentences)
        for i in instructions:
            i['source'] = srt_file.stem
        all_instructions.extend(instructions)
        
        repetitive = find_repetitive_patterns(text)
        for phrase, count in repetitive.items():
            all_repetitive[phrase] += count
        
        pacing = analyze_pacing_patterns(text)
        for key, val in pacing.items():
            all_pacing[key] += val
    
    # Generate output report
    output = []
    output.append(f"# Meditation Voice Pattern Analysis\n\n")
    output.append(f"**Analyzed**: {len(srt_files)} meditation transcripts\n")
    output.append(f"**Generated**: {Path(__file__).parent.parent.name}\n\n")
    output.append("---\n\n")
    
    # Calming Phrases
    output.append("## Calming Phrases & Language\n\n")
    output.append("| Phrase | Source | Category |\n")
    output.append("|--------|--------|----------|\n")
    for phrase in all_calming_phrases[:100]:
        text = phrase['text'].replace('|', '-').replace('\n', ' ')[:200]
        output.append(f"| {text} | {phrase['source']} | {phrase['category']} |\n")
    
    # Meditation Instructions
    output.append("\n## Meditation Instructions & Guidance\n\n")
    output.append("| Instruction | Type | Source |\n")
    output.append("|-------------|------|--------|\n")
    for instruction in all_instructions[:75]:
        text = instruction['text'].replace('|', '-').replace('\n', ' ')[:200]
        output.append(f"| {text} | {instruction['type']} | {instruction['source']} |\n")
    
    # Repetitive Patterns
    output.append("\n## Repetitive Phrases (Meditation Anchors)\n\n")
    output.append("| Phrase | Frequency | Use Case |\n")
    output.append("|--------|-----------|----------|\n")
    for phrase, count in all_repetitive.most_common(50):
        phrase_clean = phrase.replace('|', '-')
        output.append(f"| {phrase_clean} | {count} | repetition/anchor |\n")
    
    # Pacing Patterns
    output.append("\n## Pacing & Style Patterns\n\n")
    output.append(f"**Overall Analysis across {len(srt_files)} transcripts:**\n\n")
    for pattern_name, count in sorted(all_pacing.items()):
        output.append(f"- **{pattern_name.replace('_', ' ').title()}**: {count:,} instances\n")
    
    output.append("\n### Voice Characteristics:\n\n")
    output.append("- **Slow Pacing**: Emphasis on gentle, gradual language\n")
    output.append("- **Present Focus**: Strong use of 'now', 'present', 'this moment'\n")
    output.append("- **Body-Mind Connection**: Regular references to physical sensations\n")
    output.append("- **Calming Tone**: Heavy use of peaceful, soothing vocabulary\n")
    output.append("- **Breath Anchoring**: Frequent return to breath as anchor point\n")
    
    # Write output
    output_path = output_dir / 'meditation_voice_analysis.md'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.writelines(output)
    
    print(f"\n✓ Analysis complete!")
    print(f"✓ Output written to: {output_path}")
    print(f"\nExtracted:")
    print(f"  - {len(all_calming_phrases)} calming phrases")
    print(f"  - {len(all_instructions)} meditation instructions")
    print(f"  - {len(all_repetitive)} repetitive patterns")
    print(f"  - Pacing analysis across all transcripts")

if __name__ == '__main__':
    main()

def analyze_timing_from_srt(srt_path):
    """
    Extract precise timing and pacing metrics from SRT timestamps.
    SRT format includes exact timing: 00:00:00,000 --> 00:00:03,500
    """
    import re
    
    with open(srt_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    blocks = content.strip().split('\n\n')
    
    timing_data = {
        'total_duration': 0,
        'phrase_durations': [],
        'pause_durations': [],
        'words_per_minute': 0,
        'avg_phrase_length': 0,
        'silence_percentage': 0
    }
    
    previous_end_time = None
    word_count = 0
    
    for block in blocks:
        lines = block.split('\n')
        
        # Find timestamp line (format: 00:00:00,000 --> 00:00:03,500)
        timestamp_line = None
        text_content = []
        
        for line in lines:
            if '-->' in line:
                timestamp_line = line
            elif line.strip() and not re.match(r'^\d+$', line.strip()):
                # This is text content
                text_content.append(line.strip())
        
        if not timestamp_line or not text_content:
            continue
        
        # Parse timestamps
        match = re.match(r'(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})', timestamp_line)
        if match:
            # Start time
            start_h, start_m, start_s, start_ms = map(int, match.groups()[:4])
            start_time = start_h * 3600 + start_m * 60 + start_s + start_ms / 1000
            
            # End time
            end_h, end_m, end_s, end_ms = map(int, match.groups()[4:])
            end_time = end_h * 3600 + end_m * 60 + end_s + end_ms / 1000
            
            # Calculate phrase duration
            phrase_duration = end_time - start_time
            timing_data['phrase_durations'].append(phrase_duration)
            
            # Calculate pause (silence) before this phrase
            if previous_end_time is not None:
                pause = start_time - previous_end_time
                if pause > 0:
                    timing_data['pause_durations'].append(pause)
            
            # Count words in this phrase
            text = ' '.join(text_content)
            words = len(text.split())
            word_count += words
            
            previous_end_time = end_time
            timing_data['total_duration'] = end_time
    
    # Calculate averages
    if timing_data['phrase_durations']:
        timing_data['avg_phrase_length'] = sum(timing_data['phrase_durations']) / len(timing_data['phrase_durations'])
    
    if timing_data['total_duration'] > 0:
        timing_data['words_per_minute'] = (word_count / timing_data['total_duration']) * 60
        
        total_pause_time = sum(timing_data['pause_durations']) if timing_data['pause_durations'] else 0
        timing_data['silence_percentage'] = (total_pause_time / timing_data['total_duration']) * 100
    
    return timing_data

# Add to main() function - insert before output generation
def main_with_timing():
    """Enhanced main with timing analysis"""
    transcript_dir = Path(__file__).parent.parent / 'Data' / 'transcripts'
    output_dir = Path(__file__).parent.parent / 'Data' / 'analysis_output'
    output_dir.mkdir(parents=True, exist_ok=True)
    
    srt_files = list(transcript_dir.glob('*.srt'))
    
    if not srt_files:
        print(f"No .srt files found in {transcript_dir}")
        return
    
    print(f"Analyzing {len(srt_files)} meditation transcripts...\n")
    
    all_timing_data = []
    
    for srt_file in srt_files:
        print(f"Analyzing {srt_file.name}...")
        
        # Extract timing data
        timing = analyze_timing_from_srt(srt_file)
        timing['source'] = srt_file.stem
        all_timing_data.append(timing)
    
    # Generate timing analysis report
    output = []
    output.append("# Meditation Timing & Pacing Analysis\n\n")
    output.append(f"**Analyzed**: {len(srt_files)} meditation videos\n\n")
    output.append("---\n\n")
    
    output.append("## Timing Metrics\n\n")
    output.append("| Video | Duration | Words/Min | Avg Phrase (s) | Silence % |\n")
    output.append("|-------|----------|-----------|----------------|-----------|\n")
    
    for timing in all_timing_data:
        duration_min = int(timing['total_duration'] // 60)
        output.append(f"| {timing['source'][:40]} | {duration_min}m | {timing['words_per_minute']:.1f} | {timing['avg_phrase_length']:.2f} | {timing['silence_percentage']:.1f}% |\n")
    
    # Calculate overall averages
    avg_wpm = sum(t['words_per_minute'] for t in all_timing_data) / len(all_timing_data)
    avg_phrase = sum(t['avg_phrase_length'] for t in all_timing_data) / len(all_timing_data)
    avg_silence = sum(t['silence_percentage'] for t in all_timing_data) / len(all_timing_data)
    
    output.append("\n## Overall Pacing Patterns\n\n")
    output.append(f"**Average Speaking Rate**: {avg_wpm:.1f} words per minute\n")
    output.append(f"**Average Phrase Length**: {avg_phrase:.2f} seconds\n")
    output.append(f"**Average Silence**: {avg_silence:.1f}% of total time\n\n")
    
    output.append("### Meditation Pacing Guidelines\n\n")
    output.append(f"- **Target speaking rate**: {avg_wpm-10:.0f}-{avg_wpm+10:.0f} WPM (meditation is slower than normal speech at ~150 WPM)\n")
    output.append(f"- **Phrase pacing**: {avg_phrase:.1f}s per phrase (allows processing time)\n")
    output.append(f"- **Silence is critical**: {avg_silence:.0f}% silence gives space for reflection\n")
    output.append(f"- **Breath cues**: Insert pauses every 15-20 seconds for breath awareness\n")
    
    # Write timing report
    timing_path = output_dir / 'meditation_timing_analysis.md'
    with open(timing_path, 'w', encoding='utf-8') as f:
        f.writelines(output)
    
    print(f"\n✓ Timing analysis complete!")
    print(f"✓ Output: {timing_path}")

if __name__ == '__main__':
    # Run both voice and timing analysis
    main()  # Original voice analysis
    main_with_timing()  # New timing analysis
