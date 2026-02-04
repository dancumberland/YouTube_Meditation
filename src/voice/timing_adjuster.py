"""
Post-process TTS audio to match intended pause durations from meditation scripts.

Pipeline:
1. Parse script text into alternating text/pause segments
2. Transcribe TTS audio with faster-whisper (word-level timestamps)
3. Align transcribed words to text segments (sequential matching)
4. Extract speech chunks from original audio using timestamps
5. Reassemble with exact intended silence durations

Usage:
    from timing_adjuster import adjust_section_timing

    adjusted = adjust_section_timing(
        audio_path="audio/voice/opening.mp3",
        raw_script_text="Hey. Welcome. ~~ Find a spot...",
        output_path="audio/voice/opening_timed.mp3",
    )
"""

import re
from pathlib import Path

from pydub import AudioSegment


# ---------------------------------------------------------------------------
# 1. Script parsing — split into text + pause segments
# ---------------------------------------------------------------------------

PAUSE_PATTERN = re.compile(
    r"(\(pause\s+\d+(?:\.\d+)?s?\))"  # (pause 5s)
    r"|(~~~)"                           # 3-second pause
    r"|(~~)"                            # 2-second pause
    r"|(\.\.\.)"                        # 0.7-second pause
)


def parse_segments(raw_text: str) -> list[dict]:
    """Parse script text into alternating text/pause segments.

    Returns:
        [
            {"type": "text", "content": "Hey. Welcome."},
            {"type": "pause", "duration_s": 2.0},
            {"type": "text", "content": "Find a spot where you can be still..."},
            ...
        ]
    """
    segments = []
    last_end = 0

    for match in PAUSE_PATTERN.finditer(raw_text):
        # Text before this pause marker
        text_before = raw_text[last_end : match.start()].strip()
        if text_before:
            # Clean markdown artifacts
            text_before = re.sub(r"\*\*.*?\*\*", "", text_before).strip()
            if text_before:
                segments.append({"type": "text", "content": text_before})

        # Determine pause duration
        if match.group(1):  # (pause Xs)
            secs = float(re.search(r"(\d+(?:\.\d+)?)", match.group(1)).group(1))
            segments.append({"type": "pause", "duration_s": secs})
        elif match.group(2):  # ~~~
            segments.append({"type": "pause", "duration_s": 3.0})
        elif match.group(3):  # ~~
            segments.append({"type": "pause", "duration_s": 2.0})
        elif match.group(4):  # ...
            segments.append({"type": "pause", "duration_s": 0.7})

        last_end = match.end()

    # Remaining text after last pause
    remaining = raw_text[last_end:].strip()
    if remaining:
        remaining = re.sub(r"\*\*.*?\*\*", "", remaining).strip()
        if remaining:
            segments.append({"type": "text", "content": remaining})

    # Merge consecutive pauses (e.g. "... ~~" → single pause of 2.7s)
    merged = []
    for seg in segments:
        if (
            seg["type"] == "pause"
            and merged
            and merged[-1]["type"] == "pause"
        ):
            merged[-1]["duration_s"] += seg["duration_s"]
        else:
            merged.append(seg)

    return merged


# ---------------------------------------------------------------------------
# 2. Transcription — word-level timestamps via faster-whisper
# ---------------------------------------------------------------------------

_whisper_model = None


def _get_whisper_model():
    """Lazy-load whisper model (reuse across calls)."""
    global _whisper_model
    if _whisper_model is None:
        from faster_whisper import WhisperModel

        _whisper_model = WhisperModel("base", device="cpu", compute_type="int8")
    return _whisper_model


def transcribe_audio(audio_path: str) -> list[dict]:
    """Transcribe audio and return word-level timestamps.

    Returns:
        [{"word": "Hey", "start": 0.12, "end": 0.38}, ...]
    """
    model = _get_whisper_model()
    segments_iter, _info = model.transcribe(
        audio_path,
        word_timestamps=True,
        language="en",
    )

    words = []
    for segment in segments_iter:
        if segment.words:
            for w in segment.words:
                words.append(
                    {
                        "word": w.word.strip(),
                        "start": w.start,
                        "end": w.end,
                    }
                )
    return words


# ---------------------------------------------------------------------------
# 3. Alignment — match script text segments to transcript words
# ---------------------------------------------------------------------------

def _normalize(word: str) -> str:
    """Normalize a word for fuzzy matching."""
    return re.sub(r"[^\w']", "", word.lower())


def _segment_words(text: str) -> list[str]:
    """Extract normalized words from a text segment."""
    # Split em-dashes into separate words
    text = text.replace("--", " ")
    text = text.replace("—", " ")
    return [_normalize(w) for w in text.split() if _normalize(w)]


def _fuzzy_match(script_word: str, transcript_word: str) -> bool:
    """Check if two normalized words match (with some fuzziness)."""
    if script_word == transcript_word:
        return True
    # One contains the other (handles partial matches like "woo" in "woowoo")
    if len(script_word) >= 3 and (
        script_word in transcript_word or transcript_word in script_word
    ):
        return True
    # Handle common TTS variations
    if script_word.replace("'", "") == transcript_word.replace("'", ""):
        return True
    return False


def align_segments(
    segments: list[dict], transcript: list[dict]
) -> list[dict]:
    """Align parsed script segments to transcript words.

    Returns list of actions:
        [
            {"type": "audio", "start_s": 0.10, "end_s": 1.15},
            {"type": "silence", "duration_ms": 2000},
            {"type": "audio", "start_s": 1.42, "end_s": 2.20},
            ...
        ]
    """
    actions = []
    t_idx = 0  # current position in transcript

    for seg in segments:
        if seg["type"] == "pause":
            actions.append(
                {"type": "silence", "duration_ms": int(seg["duration_s"] * 1000)}
            )
            continue

        # Text segment — find corresponding words in transcript
        script_words = _segment_words(seg["content"])
        if not script_words:
            continue

        first_start = None
        last_end = None
        matched_any = False

        for sw in script_words:
            # Search forward in transcript (allow skipping up to 15 words
            # to handle minor misalignments)
            search_limit = min(t_idx + 20, len(transcript))
            found = False

            for j in range(t_idx, search_limit):
                tw = _normalize(transcript[j]["word"])
                if _fuzzy_match(sw, tw):
                    if first_start is None:
                        first_start = transcript[j]["start"]
                    last_end = transcript[j]["end"]
                    t_idx = j + 1
                    found = True
                    matched_any = True
                    break

            if not found and matched_any:
                # Word not found but we already matched some — skip it
                # (might be a filler word Whisper didn't catch)
                pass

        if first_start is not None and last_end is not None:
            actions.append(
                {"type": "audio", "start_s": first_start, "end_s": last_end}
            )

    return actions


# ---------------------------------------------------------------------------
# 4. Audio reassembly — extract chunks + insert silence
# ---------------------------------------------------------------------------

# Buffers around word boundaries to preserve natural sound
PRE_BUFFER_MS = 30   # before first word (catch onset/attack)
POST_BUFFER_MS = 80  # after last word (catch natural decay)


def build_adjusted_audio(
    audio: AudioSegment,
    actions: list[dict],
) -> AudioSegment:
    """Build timing-adjusted audio from alignment actions.

    Extracts speech chunks from original audio and inserts exact silence.
    """
    result = AudioSegment.empty()
    audio_len = len(audio)
    prev_end_ms = 0  # track where we last extracted to (avoid overlap)

    for action in actions:
        if action["type"] == "silence":
            result += AudioSegment.silent(duration=action["duration_ms"])

        elif action["type"] == "audio":
            start_ms = max(0, int(action["start_s"] * 1000) - PRE_BUFFER_MS)
            end_ms = min(audio_len, int(action["end_s"] * 1000) + POST_BUFFER_MS)

            # Don't overlap with previous extraction
            start_ms = max(start_ms, prev_end_ms)

            if end_ms > start_ms:
                chunk = audio[start_ms:end_ms]
                # Short crossfade to avoid clicks at boundaries
                if len(chunk) > 30:
                    chunk = chunk.fade_in(8).fade_out(8)
                result += chunk
                prev_end_ms = end_ms

    return result


# ---------------------------------------------------------------------------
# 5. Main entry point
# ---------------------------------------------------------------------------

def adjust_section_timing(
    audio_path: str,
    raw_script_text: str,
    output_path: str = None,
    debug: bool = False,
) -> AudioSegment:
    """Adjust pause timing in a TTS-generated audio section.

    Args:
        audio_path: Path to the TTS-generated audio file
        raw_script_text: Original script text with pause markers (~~, ~~~, ...)
        output_path: Where to save the adjusted audio (default: {name}_timed.mp3)
        debug: If True, print alignment details

    Returns:
        The timing-adjusted AudioSegment
    """
    if output_path is None:
        p = Path(audio_path)
        output_path = str(p.parent / f"{p.stem}_timed{p.suffix}")

    # 1. Parse script into text/pause segments
    segments = parse_segments(raw_script_text)

    text_segments = [s for s in segments if s["type"] == "text"]
    pause_segments = [s for s in segments if s["type"] == "pause"]
    total_intended_silence = sum(p["duration_s"] for p in pause_segments)

    print(f"    Parsed: {len(text_segments)} text segments, "
          f"{len(pause_segments)} pauses ({total_intended_silence:.1f}s intended silence)")

    # 2. Transcribe
    print(f"    Transcribing...")
    transcript = transcribe_audio(audio_path)
    print(f"    Transcript: {len(transcript)} words")

    if debug:
        for i, w in enumerate(transcript):
            print(f"      [{i:3d}] {w['start']:.2f}-{w['end']:.2f} \"{w['word']}\"")

    # 3. Align
    actions = align_segments(segments, transcript)

    audio_actions = [a for a in actions if a["type"] == "audio"]
    silence_actions = [a for a in actions if a["type"] == "silence"]
    total_silence_ms = sum(a["duration_ms"] for a in silence_actions)
    total_speech_s = sum(a["end_s"] - a["start_s"] for a in audio_actions)

    print(f"    Aligned: {len(audio_actions)} speech chunks ({total_speech_s:.1f}s), "
          f"{len(silence_actions)} pauses ({total_silence_ms / 1000:.1f}s)")

    # 4. Build adjusted audio
    audio = AudioSegment.from_mp3(audio_path)
    adjusted = build_adjusted_audio(audio, actions)

    # 5. Export
    adjusted.export(output_path, format="mp3", bitrate="192k")

    original_duration = len(audio) / 1000
    adjusted_duration = len(adjusted) / 1000
    print(f"    Timing: {original_duration:.1f}s → {adjusted_duration:.1f}s "
          f"(Δ {adjusted_duration - original_duration:+.1f}s)")

    return adjusted
