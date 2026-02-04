"""
Generate meditation audio from a script using ElevenLabs TTS + Music API.

Pipeline:
  1. Parse script into sections (opening, body, closing)
  2. Generate TTS at 0.8x speed (short SSML breaks for prosody only)
  3. Transcribe each section with Whisper (word-level timestamps)
  4. Cut audio at pause points, insert exact intended silence durations
  5. Combine timing-adjusted sections with background music

Usage:
  python src/voice/generate_meditation.py <script_path> [--voice-id ID] [--music PATH]

Examples:
  python src/voice/generate_meditation.py scripts/drafts/260201_manifestation_5min_todays_win_v2.md --music audio/music/ambient_meditation_12min.mp3
"""

import os
import re
import sys
import json
import time
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

from elevenlabs.client import ElevenLabs

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_voice_id(override: str = None) -> str:
    """Load voice ID from config or override."""
    if override:
        return override

    config_path = PROJECT_ROOT / "src" / "voice" / "voice_config.json"
    if config_path.exists():
        with open(config_path) as f:
            config = json.load(f)
        if "meditation_voice_id" in config:
            return config["meditation_voice_id"]

    raise ValueError(
        "No voice ID found. Run save_voice.py first or pass --voice-id"
    )


def parse_script(script_path: str) -> dict:
    """Parse a meditation script into sections (opening, body, closing)."""
    with open(script_path) as f:
        content = f.read()

    sections = {"opening": "", "body": "", "closing": ""}

    # Find sections by headers
    opening_match = re.search(
        r"## OPENING.*?\n\n(.*?)(?=\n---|\n## BODY)", content, re.DOTALL
    )
    body_match = re.search(
        r"## BODY WORK.*?\n\n(.*?)(?=\n---|\n## CLOSING)", content, re.DOTALL
    )
    closing_match = re.search(
        r"## CLOSING.*?\n\n(.*?)(?=\n---|\n## PRODUCTION|\Z)", content, re.DOTALL
    )

    if opening_match:
        sections["opening"] = opening_match.group(1).strip()
    if body_match:
        sections["body"] = body_match.group(1).strip()
    if closing_match:
        sections["closing"] = closing_match.group(1).strip()

    for name, text in sections.items():
        if not text:
            print(f"WARNING: Could not parse '{name}' section from script")

    return sections


def convert_pauses_to_ssml(text: str) -> str:
    """Convert script pause notation to SSML <break> tags.

    Uses FULL intended durations so the TTS engine gets proper prosodic context
    (natural deceleration before long pauses). The timing_adjuster then replaces
    the TTS-generated silence with exact intended durations.

    Notation:
      ~~~        → <break time="3.0s" />
      ~~         → <break time="2.0s" />
      ...        → <break time="0.7s" />
      --         → (leave as em-dash for natural speech rhythm)
      (pause Xs) → <break time="3.0s" /> (capped at 3s, chained if longer)
    """
    # Handle explicit (pause Xs) notations
    def handle_explicit_pause(match):
        seconds = float(match.group(1))
        if seconds <= 3.0:
            return f' <break time="{seconds}s" /> '
        breaks = int(seconds / 3.0)
        remainder = seconds % 3.0
        result = ' <break time="3.0s" /> ' * breaks
        if remainder > 0.5:
            result += f' <break time="{remainder:.1f}s" /> '
        return result

    text = re.sub(r'\(pause\s+(\d+(?:\.\d+)?)s?\)', handle_explicit_pause, text)

    # Handle ~~~ BEFORE ~~ (order matters — greedy match)
    text = re.sub(r'~~~', ' <break time="3.0s" /> ', text)
    text = re.sub(r'~~', ' <break time="2.0s" /> ', text)

    # Handle ... (but not em-dashes --)
    text = re.sub(r'\.\.\.', ' <break time="0.7s" /> ', text)

    # Clean up multiple spaces
    text = re.sub(r'  +', ' ', text)

    # Remove markdown formatting artifacts
    text = re.sub(r'\*\*.*?\*\*', '', text)

    return text.strip()


def generate_section_audio(
    client: ElevenLabs,
    voice_id: str,
    text: str,
    speed: float,
    stability: float,
    section_name: str,
    output_path: Path,
    previous_text: str = None,
    next_text: str = None,
) -> Path:
    """Generate TTS audio for a script section."""
    ssml_text = convert_pauses_to_ssml(text)

    print(f"\n  [{section_name}]")
    print(f"    Speed: {speed}x | Stability: {stability}")
    print(f"    Characters: {len(ssml_text)}")
    print(f"    First 100 chars: {ssml_text[:100]}...")

    kwargs = {
        "voice_id": voice_id,
        "text": ssml_text,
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

    if previous_text:
        kwargs["previous_text"] = previous_text[-200:]
    if next_text:
        kwargs["next_text"] = next_text[:200]

    audio_generator = client.text_to_speech.convert(**kwargs)

    # Write audio to file
    with open(output_path, "wb") as f:
        for chunk in audio_generator:
            f.write(chunk)

    file_size = output_path.stat().st_size
    print(f"    Saved: {output_path.name} ({file_size / 1024:.0f} KB)")
    return output_path


def generate_background_music(
    client: ElevenLabs,
    duration_ms: int,
    output_path: Path,
) -> Path:
    """Generate ambient meditation background music."""
    print("\nGenerating background music...")
    print(f"  Duration: {duration_ms / 1000:.0f} seconds")

    music_prompt = (
        "Calm ambient meditation background music. Soft piano with gentle "
        "pad synthesizers and subtle atmospheric textures. Very slow tempo, "
        "around 55-60 BPM. Peaceful, spacious, and minimal. Warm and "
        "contemplative. No vocals. No drums. No percussion. Suitable for "
        "guided meditation overlay -- stays in the background without "
        "competing with a speaking voice."
    )

    print(f"  Prompt: {music_prompt[:80]}...")

    audio_generator = client.music.compose(
        prompt=music_prompt,
        music_length_ms=duration_ms,
        force_instrumental=True,
    )

    with open(output_path, "wb") as f:
        for chunk in audio_generator:
            f.write(chunk)

    file_size = output_path.stat().st_size
    print(f"  Saved: {output_path.name} ({file_size / 1024:.0f} KB)")
    return output_path


def combine_audio(voice_files: list, music_file: Path, output_path: Path):
    """Combine voice sections + background music into final meditation audio."""
    try:
        from pydub import AudioSegment
    except ImportError:
        print("\nWARNING: pydub not available. Skipping audio combination.")
        print("Install with: pip install pydub")
        print("Also needs ffmpeg: apt install ffmpeg")
        return None

    print("\nCombining audio...")

    # Concatenate voice sections
    voice_combined = AudioSegment.empty()
    for vf in voice_files:
        segment = AudioSegment.from_mp3(str(vf))
        voice_combined += segment
        print(f"  + {vf.name}: {len(segment) / 1000:.1f}s")

    voice_duration = len(voice_combined)
    print(f"  Total voice: {voice_duration / 1000:.1f}s")

    # Load and adjust music
    music = AudioSegment.from_mp3(str(music_file))

    # Loop music if shorter than voice
    if len(music) < voice_duration + 5000:  # +5s for fade out
        repeats = (voice_duration + 10000) // len(music) + 1
        music = music * repeats

    # Trim music to voice length + 5s fade out
    music = music[: voice_duration + 5000]

    # Fade music in and out
    music = music.fade_in(3000).fade_out(5000)

    # Lower music volume (voice should dominate)
    music = music - 18  # -18 dB

    # Match sample rates
    if voice_combined.frame_rate != music.frame_rate:
        music = music.set_frame_rate(voice_combined.frame_rate)

    # Overlay
    final = voice_combined.overlay(music[: len(voice_combined)])

    # Add music tail (fade out after voice ends)
    if len(music) > len(voice_combined):
        tail = music[len(voice_combined) :]
        final = final + tail

    final.export(str(output_path), format="mp3", bitrate="192k")
    print(f"\nFinal meditation: {output_path}")
    print(f"  Duration: {len(final) / 1000:.1f}s ({len(final) / 60000:.1f}min)")
    return output_path


def generate_meditation(script_path: str, voice_id_override: str = None, music_path: str = None, ab_test: bool = False):
    """Full pipeline: parse script → TTS → timing adjust → music → combine."""
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not found in environment")

    voice_id = load_voice_id(voice_id_override)
    client = ElevenLabs(api_key=api_key)

    # Parse script
    print(f"Parsing script: {script_path}")
    sections = parse_script(script_path)

    # Set up output directory
    script_name = Path(script_path).stem
    if ab_test:
        output_dir = PROJECT_ROOT / "audio" / "ab_test" / "a1_whisper"
    else:
        output_dir = PROJECT_ROOT / "audio" / "voice" / script_name
    output_dir.mkdir(parents=True, exist_ok=True)

    # Generate each section at 0.8x speed, consistent stability
    # Full SSML breaks for prosodic context; timing_adjuster fixes exact durations
    section_configs = [
        ("opening", sections["opening"], 0.8, 0.65),
        ("body", sections["body"], 0.8, 0.65),
        ("closing", sections["closing"], 0.8, 0.65),
    ]

    # --- Phase 1: Generate TTS for each section ---
    print("\n=== Phase 1: TTS Generation (0.8x speed) ===")
    raw_files = []
    for name, text, speed, stability in section_configs:
        if not text:
            print(f"  Skipping empty section: {name}")
            continue

        output_path = output_dir / f"{name}_raw.mp3"
        previous = sections.get(
            {"body": "opening", "closing": "body"}.get(name, ""), ""
        )
        next_text = sections.get(
            {"opening": "body", "body": "closing"}.get(name, ""), ""
        )

        generate_section_audio(
            client=client,
            voice_id=voice_id,
            text=text,
            speed=speed,
            stability=stability,
            section_name=name,
            output_path=output_path,
            previous_text=previous or None,
            next_text=next_text or None,
        )
        raw_files.append((name, text, output_path))

    # --- Phase 2: Transcribe + adjust timing ---
    print("\n=== Phase 2: Timing Adjustment (transcribe → align → reassemble) ===")
    from timing_adjuster import adjust_section_timing

    voice_files = []
    for name, raw_text, raw_path in raw_files:
        timed_path = output_dir / f"{name}.mp3"
        print(f"\n  [{name}]")
        adjust_section_timing(
            audio_path=str(raw_path),
            raw_script_text=raw_text,
            output_path=str(timed_path),
        )
        voice_files.append(timed_path)

    # Background music — use existing file or generate new
    if music_path:
        music_file = Path(music_path)
        if not music_file.is_absolute():
            music_file = PROJECT_ROOT / music_file
        if not music_file.exists():
            raise FileNotFoundError(f"Music file not found: {music_file}")
        print(f"\nUsing existing music: {music_file}")
    else:
        music_file = output_dir / "background_music.mp3"
        generate_background_music(
            client=client,
            duration_ms=360000,  # 6 minutes
            output_path=music_file,
        )

    # Combine voice + music
    final_path = output_dir / f"{script_name}_final.mp3"
    combine_audio(voice_files, music_file, final_path)

    # Save generation metadata
    meta = {
        "script": script_path,
        "voice_id": voice_id,
        "sections": {
            name: {"speed": speed, "stability": stab, "chars": len(text)}
            for name, text, speed, stab in section_configs
        },
        "output_dir": str(output_dir),
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    with open(output_dir / "generation_metadata.json", "w") as f:
        json.dump(meta, f, indent=2)

    print("\nDone! Files in:", output_dir)
    return output_dir


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python src/voice/generate_meditation.py <script_path> [--voice-id ID] [--music PATH]")
        print("\nExamples:")
        print("  python src/voice/generate_meditation.py scripts/drafts/260201_manifestation_5min_todays_win_v2.md")
        print("  python src/voice/generate_meditation.py scripts/drafts/260201_manifestation_5min_todays_win_v2.md --music audio/music/ambient_meditation_12min.mp3")
        sys.exit(1)

    script = sys.argv[1]
    vid = None
    music = None
    if "--voice-id" in sys.argv:
        idx = sys.argv.index("--voice-id")
        vid = sys.argv[idx + 1]
    if "--music" in sys.argv:
        idx = sys.argv.index("--music")
        music = sys.argv[idx + 1]
    ab = "--ab-test" in sys.argv

    generate_meditation(script, vid, music, ab_test=ab)
