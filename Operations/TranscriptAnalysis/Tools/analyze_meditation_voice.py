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
