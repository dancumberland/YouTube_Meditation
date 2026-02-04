"""
Generate ambient meditation music using ElevenLabs Music API.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

from elevenlabs.client import ElevenLabs

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def generate_ambient_track(
    prompt: str,
    duration_ms: int = 600000,  # 10 min default
    output_path: str = None,
) -> Path:
    """Generate an ambient meditation track.

    Args:
        prompt: Text description of the music
        duration_ms: Duration in milliseconds (max 600000 = 10 min)
        output_path: Where to save the file

    Returns:
        Path to the generated audio file
    """
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not found")

    client = ElevenLabs(api_key=api_key)

    print(f"Generating music...")
    print(f"  Prompt: {prompt}")
    print(f"  Duration: {duration_ms / 1000 / 60:.1f} minutes")

    # Generate the music
    audio_generator = client.music.compose(
        prompt=prompt,
        music_length_ms=duration_ms,
        force_instrumental=True,
        output_format="mp3_44100_128",
    )

    # Collect all audio chunks
    audio_data = b"".join(audio_generator)

    # Save to file
    if output_path is None:
        output_dir = PROJECT_ROOT / "audio" / "music"
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "ambient_meditation.mp3"
    else:
        output_path = Path(output_path)

    with open(output_path, "wb") as f:
        f.write(audio_data)

    print(f"  Saved: {output_path}")
    print(f"  Size: {len(audio_data) / 1024:.1f} KB")

    return output_path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Generate ambient meditation music")
    parser.add_argument("--prompt", type=str, required=True, help="Music description")
    parser.add_argument("--duration", type=int, default=600, help="Duration in seconds (default 600 = 10 min)")
    parser.add_argument("--output", type=str, help="Output file path")

    args = parser.parse_args()

    generate_ambient_track(
        prompt=args.prompt,
        duration_ms=args.duration * 1000,
        output_path=args.output,
    )
