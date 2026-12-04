"""
The meditation script file format, in one place.

Both the voice generator and tools/check_script.py read scripts through these
two functions, so the checker measures exactly what the generator will speak.
This module has no third-party imports on purpose: the checker has to run on a
machine with no audio libraries installed.

Script layout:
    ## OPENING ...   <blank line>   spoken text and pause marks   ---
    ## BODY WORK ... <blank line>   spoken text and pause marks   ---
    ## CLOSING ...   <blank line>   spoken text and pause marks   --- (or end of file)

Pause marks:
    ...          0.7 s
    ~~           2 s
    ~~~          3 s
    (pause 8s)   as stated
"""

import re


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
