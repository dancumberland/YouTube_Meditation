"""
Generate meditation audio phrase-by-phrase with exact silence insertion.

Pipeline:
  1. Parse script into sections (opening, body, closing)
  2. Split each section into text/pause segments
  3. Generate TTS for each phrase with request stitching for continuity
  4. Assemble phrases with exact intended silence between them
  5. Save the voice-only track and a timing manifest
  6. Combine with background music, if a music file is given

Request Stitching Strategy:
  - First phrase of each section: use calming primer (previous_text)
  - Subsequent phrases: use previous_request_ids for prosodic continuity
  - This sets the calm tone on phrase 1, then carries it forward naturally

Usage:
  python src/voice/generate_phrase_by_phrase.py <script_path> [--voice-id ID]
      [--music PATH] [--model MODEL_ID] [--out DIR] [--delivery-tag "[slowly]"]

Without --music the run stops after the voice-only track, which is enough for
a listen-through.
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

# Longest pause that may be turned into an inline <break> tag when a short
# phrase is merged into the one before it. Multilingual v2 was measured on
# 2026-12-04 to render a 2.0 s tag as 2.2 s and a 5.0 s tag as 3.2 s, so any
# longer pause has to stay as real silence or it is cut short.
MAX_INLINE_BREAK_S = 3.0

DEFAULT_MODEL = "eleven_multilingual_v2"

# What each model honors, measured against the API on 2026-12-04:
#   speed    the voice_settings "speed" value changes the pace
#   breaks   inline <break time="Ns"/> tags produce silence
#   context  previous_text / next_text are accepted
#   tags     delivery is steered with bracketed audio tags such as [slowly]
# The v3 and v4 models accept a speed value and break tags without error and
# ignore both, so sending them only looks like it works.
MODEL_CAPS = {
    "eleven_multilingual_v2": {"speed": True, "breaks": True, "context": True, "tags": False},
    "eleven_v4": {"speed": False, "breaks": False, "context": True, "tags": True},
    "eleven_v4_turbo": {"speed": False, "breaks": False, "context": True, "tags": True},
    "eleven_v3": {"speed": False, "breaks": False, "context": False, "tags": True},
}
# A model not listed above is treated as honoring nothing special.
UNKNOWN_MODEL_CAPS = {"speed": False, "breaks": False, "context": False, "tags": False}

# Tag placed before every phrase on models that take audio tags. On v4 it
# slowed a test sentence from about 194 to about 164 words a minute.
DEFAULT_DELIVERY_TAG = "[slowly]"


def model_caps(model_id: str) -> dict:
    return MODEL_CAPS.get(model_id, UNKNOWN_MODEL_CAPS)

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


def merge_short_phrases(segments: list[dict], allow_breaks: bool = True) -> list[dict]:
    """Merge short text segments with neighbors to avoid unnatural TTS inflection.

    Short phrases (< MIN_PHRASE_WORDS) get weird prosody when generated as
    standalone TTS calls. This merges them with the previous text segment,
    converting the pause between them to an internal SSML break.

    The merge is skipped, and the short phrase is voiced on its own, when the
    pause before it is longer than MAX_INLINE_BREAK_S or the model ignores
    break tags (allow_breaks=False). Either way the scripted silence is kept
    exactly. tools/check_script.py reports such phrases so the script can be
    fixed instead.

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

                pause_too_long = (
                    prev_pause is not None
                    and (not allow_breaks or prev_pause["duration_s"] > MAX_INLINE_BREAK_S)
                )

                if prev_text_idx is not None and not pause_too_long:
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
    model_id: str = DEFAULT_MODEL,
    delivery_tag: str = None,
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

    caps = model_caps(model_id)

    if caps["tags"] and delivery_tag:
        clean = f"{delivery_tag} {clean}"

    voice_settings = {"stability": stability, "similarity_boost": 0.75}
    if caps["speed"]:
        voice_settings.update({"style": 0.0, "speed": speed, "use_speaker_boost": True})

    kwargs = {
        "voice_id": voice_id,
        "text": clean,
        "model_id": model_id,
        "output_format": "mp3_44100_128",
        "voice_settings": voice_settings,
    }

    if caps["context"]:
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
    model_id: str = DEFAULT_MODEL,
    delivery_tag: str = None,
) -> tuple[Path, list[dict], int]:
    """Generate a full section phrase-by-phrase and save assembled audio.

    Returns the section file, a timeline of what was voiced and when (times
    are relative to the start of the section), and the section length in ms.

    Request Stitching Strategy:
        - First phrase: use CALMING_PRIMER as previous_text to set calm tone
        - Subsequent phrases: use previous_request_ids for prosodic continuity
        - This anchors the section in calm energy, then maintains it naturally
    """

    segments = parse_segments(section_text)

    # Merge short phrases to avoid unnatural TTS inflection on isolated words
    segments = merge_short_phrases(segments, allow_breaks=model_caps(model_id)["breaks"])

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
    timeline = []

    for seg in segments:
        if seg["type"] == "pause":
            timeline.append({
                "type": "pause",
                "section": section_name,
                "start_s": round(len(result) / 1000, 2),
                "duration_s": seg["duration_s"],
            })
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
                model_id=model_id,
                delivery_tag=delivery_tag,
            )

            if req_id:
                request_ids.append(req_id)

            # Pad with silence then fade over the padding only — preserves
            # final consonants (sibilants like "s" get clipped by direct fade)
            pad = AudioSegment.silent(duration=100)
            phrase_audio = phrase_audio + pad
            phrase_audio = phrase_audio.fade_in(10).fade_out(80)

            timeline.append({
                "type": "text",
                "section": section_name,
                "start_s": round(len(result) / 1000, 2),
                "duration_s": round(len(phrase_audio) / 1000, 2),
                "words": len(re.sub(r"<break[^>]*>", " ", seg["content"]).split()),
                "text": seg["content"],
            })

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

    return output_path, timeline, len(result)


def generate_meditation_phrases(
    script_path: str,
    voice_id_override: str = None,
    music_path: str = None,
    model_id: str = DEFAULT_MODEL,
    output_dir: str = None,
    delivery_tag: str = DEFAULT_DELIVERY_TAG,
):
    """Full phrase-by-phrase pipeline with section-specific settings.

    Always writes <script>_voice.mp3 and <script>_timing.json. Also writes
    <script>_final.mp3 when a music file is given.
    """
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not found in environment")

    voice_id = load_voice_id(voice_id_override)
    client = ElevenLabs(api_key=api_key)
    caps = model_caps(model_id)

    # Fail early on a missing music file, before any audio is paid for
    music_file = None
    if music_path:
        music_file = Path(music_path)
        if not music_file.is_absolute():
            music_file = PROJECT_ROOT / music_file
        if not music_file.exists():
            raise FileNotFoundError(f"Music file not found: {music_file}")

    # Parse script
    print(f"Parsing script: {script_path}")
    sections = parse_script(script_path)

    # Output directory
    script_name = Path(script_path).stem
    if output_dir:
        out = Path(output_dir)
        if not out.is_absolute():
            out = PROJECT_ROOT / out
    else:
        out = PROJECT_ROOT / "audio" / "ab_test" / "a2_phrase"
    out.mkdir(parents=True, exist_ok=True)

    # Generate each section with section-specific settings
    print("\n=== Phrase-by-Phrase Generation with Section Settings ===")
    print(f"  Model: {model_id}")
    if model_id not in MODEL_CAPS:
        print("  This model has not been measured. Sending plain text with no speed, tags or context.")
    elif not caps["speed"]:
        print(f"  This model ignores the speed setting. Pace is steered with the tag {delivery_tag!r}.")

    section_order = ["opening", "body", "closing"]

    voice_files = []
    timeline = []
    offset_ms = 0
    for name in section_order:
        text = sections.get(name)
        if not text:
            print(f"  Skipping empty section: {name}")
            continue

        settings = SECTION_SETTINGS[name]

        path, section_timeline, section_ms = generate_section_phrases(
            client=client,
            voice_id=voice_id,
            section_text=text,
            section_name=name,
            output_dir=out,
            speed=settings["speed"],
            stability=settings["stability"],
            use_primer=settings["use_primer"],
            model_id=model_id,
            delivery_tag=delivery_tag,
        )
        voice_files.append(path)
        for item in section_timeline:
            item["start_s"] = round(item["start_s"] + offset_ms / 1000, 2)
        timeline.extend(section_timeline)
        offset_ms += section_ms

    # Voice-only track and timing manifest
    voice_only = AudioSegment.empty()
    for vf in voice_files:
        voice_only += AudioSegment.from_mp3(str(vf))
    voice_path = out / f"{script_name}_voice.mp3"
    voice_only.export(str(voice_path), format="mp3", bitrate="192k")

    timing_path = out / f"{script_name}_timing.json"
    with open(timing_path, "w") as f:
        json.dump(
            {
                "script": str(script_path),
                "model_id": model_id,
                "voice_id": voice_id,
                "duration_s": round(len(voice_only) / 1000, 2),
                "timeline": timeline,
            },
            f,
            indent=2,
        )
    print(f"\nVoice only: {voice_path} ({len(voice_only) / 1000:.1f}s)")
    print(f"Timing:     {timing_path}")

    if not music_file:
        print("No --music given, so no mix was made.")
        return voice_path

    print(f"\nUsing existing music: {music_file}")
    final_path = out / f"{script_name}_final.mp3"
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
    parser.add_argument("--music", help="Path to background music file. Omit for a voice-only track.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"ElevenLabs model ID (default {DEFAULT_MODEL})")
    parser.add_argument("--out", help="Output directory (default audio/ab_test/a2_phrase)")
    parser.add_argument("--delivery-tag", default=DEFAULT_DELIVERY_TAG,
                        help="Audio tag placed before each phrase on models that take tags")

    args = parser.parse_args()

    final_path = generate_meditation_phrases(
        script_path=args.script,
        voice_id_override=args.voice_id,
        music_path=args.music,
        model_id=args.model,
        output_dir=args.out,
        delivery_tag=args.delivery_tag,
    )

    print(f"\n=== Complete ===")
    print(f"Output: {final_path}")
