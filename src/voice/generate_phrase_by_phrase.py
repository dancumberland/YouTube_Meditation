"""
Generate meditation audio phrase-by-phrase with exact silence insertion.

Pipeline:
  1. Parse script into sections (opening, body, closing)
  2. Split each section into text/pause segments
  3. Generate TTS for each phrase with request stitching for continuity
  4. Assemble phrases with exact intended silence between them
  5. Combine with background music

Request Stitching Strategy:
  - First phrase of each section: use calming primer (previous_text)
  - Subsequent phrases: use previous_request_ids for prosodic continuity
  - This sets the calm tone on phrase 1, then carries it forward naturally

Usage:
  python src/voice/generate_phrase_by_phrase.py <script_path> [--voice-id ID] [--music PATH]
"""

import io
import os
import re
import sys
import json
import time
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

from elevenlabs.client import ElevenLabs
from pydub import AudioSegment

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Import shared utilities
sys.path.insert(0, str(Path(__file__).parent))
from generate_meditation import load_voice_id, parse_script, combine_audio
from timing_adjuster import parse_segments

# Minimum words for a standalone phrase — shorter ones get merged with neighbors
MIN_PHRASE_WORDS = 4

# Calming primer — sets contemplative tone via previous_text on first phrase
CALMING_PRIMER = (
    "...and in this stillness, there's room for everything. The noise of the "
    "day fading. The chatter in your mind settling like dust on still water. "
    "Just quiet now. Just presence. Just this moment..."
)

# Section-specific voice settings
SECTION_SETTINGS = {
    "opening": {
        "speed": 0.8,
        "stability": 0.65,
        "use_primer": True,  # Primer on first phrase, then request stitching
    },
    "body": {
        "speed": 0.7,      # Slower for meditation body
        "stability": 0.75,  # More consistent, less energy variation
        "use_primer": True,  # Also prime the body for calm tone
    },
    "closing": {
        "speed": 0.8,
        "stability": 0.70,  # Middle ground
        "use_primer": False,  # Natural return energy
    },
}


def merge_short_phrases(segments: list[dict]) -> list[dict]:
    """Merge short text segments with neighbors to avoid unnatural TTS inflection.

    Short phrases (< MIN_PHRASE_WORDS) get weird prosody when generated as
    standalone TTS calls. This merges them with the previous text segment,
    converting the pause between them to an internal SSML break.

    Example:
        ["Just", pause 0.7s, "arrive.", pause 3.0s]
        → ["Just <break time=\"0.7s\"/> arrive.", pause 3.0s]
    """
    if not segments:
        return segments

    merged = []
    i = 0

    while i < len(segments):
        seg = segments[i]

        if seg["type"] == "text":
            word_count = len(seg["content"].split())

            # Check if this is a short phrase that should merge with previous
            if word_count < MIN_PHRASE_WORDS and merged:
                # Look back for the previous text segment and any pause between
                prev_pause = None
                prev_text_idx = None

                for j in range(len(merged) - 1, -1, -1):
                    if merged[j]["type"] == "pause" and prev_pause is None:
                        prev_pause = merged[j]
                    elif merged[j]["type"] == "text":
                        prev_text_idx = j
                        break

                if prev_text_idx is not None:
                    # Merge: append this text to previous, with SSML break if there was a pause
                    prev_text = merged[prev_text_idx]["content"]

                    if prev_pause:
                        # Convert pause to SSML break
                        ssml_break = f' <break time="{prev_pause["duration_s"]}s"/>'
                        merged[prev_text_idx]["content"] = prev_text + ssml_break + " " + seg["content"]
                        # Remove the pause we just converted
                        merged = [m for m in merged if m is not prev_pause]
                    else:
                        # No pause between, just concatenate
                        merged[prev_text_idx]["content"] = prev_text + " " + seg["content"]

                    i += 1
                    continue

            # Not merging — add as-is
            merged.append(seg)
        else:
            # Pause segment — add as-is
            merged.append(seg)

        i += 1

    return merged


def generate_phrase_with_stitching(
    client: ElevenLabs,
    voice_id: str,
    text: str,
    speed: float = 0.8,
    stability: float = 0.65,
    previous_text: str = None,
    previous_request_ids: list[str] = None,
    next_text: str = None,
) -> tuple[AudioSegment, str]:
    """Generate TTS for a single phrase with request stitching support.

    Returns:
        (audio: AudioSegment, request_id: str) - the audio and the request ID for chaining
    """

    # Clean text for TTS — remove markdown, em-dashes become pauses
    clean = re.sub(r"\*\*.*?\*\*", "", text).strip()

    # Ensure phrase ends with punctuation for natural prosody
    if clean and clean[-1] not in ".!?,:;":
        clean += "."

    kwargs = {
        "voice_id": voice_id,
        "text": clean,
        "model_id": "eleven_multilingual_v2",
        "output_format": "mp3_44100_128",
        "voice_settings": {
            "stability": stability,
            "similarity_boost": 0.75,
            "style": 0.0,
            "speed": speed,
            "use_speaker_boost": True,
        },
    }

    # Request stitching: previous_request_ids takes priority over previous_text
    # So we use previous_text only when we DON'T have request IDs (first phrase)
    if previous_request_ids:
        # Use request IDs for prosodic continuity (max 3)
        kwargs["previous_request_ids"] = previous_request_ids[-3:]
    elif previous_text:
        # Use text context (primer) for first phrase only
        kwargs["previous_text"] = previous_text[-500:]

    if next_text:
        kwargs["next_text"] = next_text[:500]

    # Make the API call
    response = client.text_to_speech.convert_with_timestamps(**kwargs)

    # Extract request ID from response for chaining
    request_id = response.request_id if hasattr(response, 'request_id') else None

    # Get audio bytes
    audio_bytes = response.audio_base64
    if audio_bytes:
        import base64
        audio_bytes = base64.b64decode(audio_bytes)
    else:
        # Fallback to regular convert if timestamps version doesn't work
        audio_generator = client.text_to_speech.convert(**kwargs)
        audio_bytes = b""
        for chunk in audio_generator:
            audio_bytes += chunk
        request_id = None  # Can't get request ID from generator

    # Convert to AudioSegment
    audio = AudioSegment.from_mp3(io.BytesIO(audio_bytes))

    return audio, request_id


def generate_phrase_simple(
    client: ElevenLabs,
    voice_id: str,
    text: str,
    speed: float = 0.8,
    stability: float = 0.65,
    previous_text: str = None,
    previous_request_ids: list[str] = None,
    next_text: str = None,
) -> tuple[AudioSegment, str]:
    """Generate TTS for a single phrase - simplified version using regular convert.

    Returns:
        (audio: AudioSegment, request_id: str or None)
    """

    # Clean text for TTS — remove markdown
    clean = re.sub(r"\*\*.*?\*\*", "", text).strip()

    # Ensure phrase ends with punctuation for natural prosody
    if clean and clean[-1] not in ".!?,:;":
        clean += "."

    kwargs = {
        "voice_id": voice_id,
        "text": clean,
        "model_id": "eleven_multilingual_v2",
        "output_format": "mp3_44100_128",
        "voice_settings": {
            "stability": stability,
            "similarity_boost": 0.75,
            "style": 0.0,
            "speed": speed,
            "use_speaker_boost": True,
        },
    }

    # Request stitching: previous_request_ids takes priority over previous_text
    if previous_request_ids:
        kwargs["previous_request_ids"] = previous_request_ids[-3:]
    elif previous_text:
        kwargs["previous_text"] = previous_text[-500:]

    if next_text:
        kwargs["next_text"] = next_text[:500]

    # Make the API call and collect audio
    audio_generator = client.text_to_speech.convert(**kwargs)

    audio_bytes = b""
    for chunk in audio_generator:
        audio_bytes += chunk

    # Convert to AudioSegment
    audio = AudioSegment.from_mp3(io.BytesIO(audio_bytes))

    # Note: Can't get request_id from the generator-based API
    # For now, return None - request stitching will rely on previous_text
    return audio, None


def generate_section_phrases(
    client: ElevenLabs,
    voice_id: str,
    section_text: str,
    section_name: str,
    output_dir: Path,
    speed: float = 0.8,
    stability: float = 0.65,
    use_primer: bool = False,
) -> Path:
    """Generate a full section phrase-by-phrase and save assembled audio.

    Request Stitching Strategy:
        - First phrase: use CALMING_PRIMER as previous_text to set calm tone
        - Subsequent phrases: use previous_request_ids for prosodic continuity
        - This anchors the section in calm energy, then maintains it naturally
    """

    segments = parse_segments(section_text)

    # Merge short phrases to avoid unnatural TTS inflection on isolated words
    segments = merge_short_phrases(segments)

    text_segments = [s for s in segments if s["type"] == "text"]
    pause_segments = [s for s in segments if s["type"] == "pause"]
    total_silence = sum(p["duration_s"] for p in pause_segments)

    print(f"\n  [{section_name}] speed={speed}, stability={stability}")
    print(f"    {len(text_segments)} phrases, {len(pause_segments)} pauses "
          f"({total_silence:.1f}s intended silence)")
    if use_primer:
        print(f"    Using primer on phrase 1, then natural continuity")

    # Collect all text content for next_text context
    all_texts = [s["content"] for s in segments if s["type"] == "text"]

    # Generate each phrase
    result = AudioSegment.empty()
    phrase_idx = 0
    total_speech_ms = 0
    total_silence_ms = 0
    request_ids = []  # For request stitching

    for seg in segments:
        if seg["type"] == "pause":
            silence = AudioSegment.silent(duration=int(seg["duration_s"] * 1000))
            result += silence
            total_silence_ms += int(seg["duration_s"] * 1000)

        elif seg["type"] == "text":
            # Determine previous context based on phrase position
            if phrase_idx == 0 and use_primer:
                # First phrase: use calming primer to set tone
                prev_text = CALMING_PRIMER
                prev_ids = None
                context_type = "P"  # Primed
            else:
                # Subsequent phrases: use script context (request IDs not available
                # from the generator API, so we fall back to previous_text)
                prev_text = " ".join(all_texts[:phrase_idx]) if phrase_idx > 0 else None
                prev_ids = None  # Would use request_ids if available
                context_type = " "

            # Next text context
            next_texts = " ".join(all_texts[phrase_idx + 1:]) if phrase_idx < len(all_texts) - 1 else None

            phrase_audio, req_id = generate_phrase_simple(
                client=client,
                voice_id=voice_id,
                text=seg["content"],
                speed=speed,
                stability=stability,
                previous_text=prev_text,
                previous_request_ids=prev_ids,
                next_text=next_texts,
            )

            if req_id:
                request_ids.append(req_id)

            # Pad with silence then fade over the padding only — preserves
            # final consonants (sibilants like "s" get clipped by direct fade)
            pad = AudioSegment.silent(duration=100)
            phrase_audio = phrase_audio + pad
            phrase_audio = phrase_audio.fade_in(10).fade_out(80)

            result += phrase_audio
            total_speech_ms += len(phrase_audio)
            phrase_idx += 1

            # Progress indicator
            print(f"    [{context_type}][{phrase_idx}/{len(text_segments)}] "
                  f"\"{seg['content'][:50]}{'...' if len(seg['content']) > 50 else ''}\" "
                  f"→ {len(phrase_audio) / 1000:.1f}s")

    # Save section audio
    output_path = output_dir / f"{section_name}.mp3"
    result.export(str(output_path), format="mp3", bitrate="192k")

    print(f"    Speech: {total_speech_ms / 1000:.1f}s | "
          f"Silence: {total_silence_ms / 1000:.1f}s | "
          f"Total: {len(result) / 1000:.1f}s")
    print(f"    Saved: {output_path.name}")

    return output_path


def generate_meditation_phrases(
    script_path: str,
    voice_id_override: str = None,
    music_path: str = None,
):
    """Full phrase-by-phrase pipeline with section-specific settings."""
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not found in environment")

    voice_id = load_voice_id(voice_id_override)
    client = ElevenLabs(api_key=api_key)

    # Parse script
    print(f"Parsing script: {script_path}")
    sections = parse_script(script_path)

    # Output directory
    script_name = Path(script_path).stem
    output_dir = PROJECT_ROOT / "audio" / "ab_test" / "a2_phrase"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Generate each section with section-specific settings
    print("\n=== Phrase-by-Phrase Generation with Section Settings ===")

    section_order = ["opening", "body", "closing"]

    voice_files = []
    for name in section_order:
        text = sections.get(name)
        if not text:
            print(f"  Skipping empty section: {name}")
            continue

        settings = SECTION_SETTINGS[name]

        path = generate_section_phrases(
            client=client,
            voice_id=voice_id,
            section_text=text,
            section_name=name,
            output_dir=output_dir,
            speed=settings["speed"],
            stability=settings["stability"],
            use_primer=settings["use_primer"],
        )
        voice_files.append(path)

    # Background music
    if music_path:
        music_file = Path(music_path)
        if not music_file.is_absolute():
            music_file = PROJECT_ROOT / music_file
        if not music_file.exists():
            raise FileNotFoundError(f"Music file not found: {music_file}")
        print(f"\nUsing existing music: {music_file}")
    else:
        raise ValueError("--music required for A/B test (reuse existing track)")

    # Combine
    final_path = output_dir / f"{script_name}_final.mp3"
    combine_audio(
        voice_files=voice_files,
        music_file=music_file,
        output_path=final_path,
    )

    return final_path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Generate meditation audio phrase-by-phrase")
    parser.add_argument("script", help="Path to meditation script (.md)")
    parser.add_argument("--voice-id", help="Override voice ID from config")
    parser.add_argument("--music", required=True, help="Path to background music file")

    args = parser.parse_args()

    final_path = generate_meditation_phrases(
        script_path=args.script,
        voice_id_override=args.voice_id,
        music_path=args.music,
    )

    print(f"\n=== Complete ===")
    print(f"Final meditation: {final_path}")
