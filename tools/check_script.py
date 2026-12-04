#!/usr/bin/env python3
"""
Mechanical checks for a meditation script, run before the cold read.

    python3 tools/check_script.py scripts/drafts/<file>.md --length 5

It reads the script through the same parser the voice generator uses, so what
it measures is what will be spoken. It reports:

  1. Format      three sections present, nothing unspeakable inside them
  2. Timing      words, scripted silence, estimated running time
  3. Pause rules short phrases that would be merged or voiced on their own
  4. Anonymity   identifiers of the real person behind the narrator
  5. Patterns    banned phrases, and counts of machine-sounding habits
  6. Canon       the story entry exists, is usable and is under its cap
  7. Repetition  phrasing shared with other current scripts

Exit status is 1 if there is any ERROR, otherwise 0. Warnings are for a person
to judge. It cannot tell whether the script is good; that is the cold read's job.
"""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "voice"))
from script_format import parse_script, parse_segments  # noqa: E402

# Words per minute while speaking (pauses excluded), at the generator's
# section speed settings on eleven_multilingual_v2. Measured on the v3
# reference script rendered 2026-12-04: opening 125, body 116, closing 144,
# for a real length of 5:02. Other models run faster (v4 with a [slowly] tag:
# 135, 134, 155). Re-fit when a script of a new length or theme is rendered:
# the generator writes a <script>_timing.json with the numbers needed.
SPEAKING_WPM = {"opening": 125, "body": 115, "closing": 140}

# The generator merges phrases shorter than this into the previous one
# (MIN_PHRASE_WORDS in src/voice/generate_phrase_by_phrase.py).
MIN_PHRASE_WORDS = 4
# Longest pause the generator will turn into an inline break when it merges.
# Past this the short phrase is voiced on its own instead.
MAX_INLINE_BREAK_S = 3.0

# Acceptable running time as a fraction of the target length.
LENGTH_WINDOW = (0.92, 1.15)

BANNED = [
    (r"both things (are|can be) true", "the v2 catchphrase"),
    (r"both/and", "the v2 catchphrase"),
    (r"\bAND\b", "capitalized AND"),
    (r"doesn'?t know the difference", "overclaim (see CLAIMS.md)"),
    (r"neuroscien|neuroplastic|\brewir", "science vocabulary (see CLAIMS.md)"),
    (r"(studies|research|science) (show|shows|proves|says|has shown)", "cites science (see CLAIMS.md)"),
    (r"\bthe universe\b|\bvibration|\bfrequenc|\bchakra|\bquantum\b|higher self|source energy", "genre vocabulary"),
    (r"\bdear (one|ones|soul|souls|friend)\b|\bsacred\b|\bnamaste\b|\bbeloved\b", "guru register"),
    (r"\babundan|\bmagnet|\battract", "genre vocabulary"),
    (r"here'?s what i'?m learning", "the v2 lesson wrapper"),
    (r"that'?s not woo", "the v2 catchphrase"),
]

# name -> (regex applied per sentence or to full text, warn_at, explanation)
HEDGE = r"\b(if you can|if you'd like|if you want|if that feels|or not\b|that's (fine|okay|ok)( too)?|whenever (you're ready|that feels right)|when you're ready)"
ANNOUNCE = r"\bhere'?s (the thing|what)\b"


def words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", text.replace("’", "'"))


def spoken_text(section: str) -> str:
    """Section text with pause marks removed."""
    return " ".join(s["content"] for s in parse_segments(section) if s["type"] == "text")


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.?!])\s+", re.sub(r"\s+", " ", text).strip())
    return [p for p in parts if words(p)]


def fmt_time(seconds: float) -> str:
    return f"{int(seconds // 60)}:{int(round(seconds % 60)):02d}"


class Report:
    def __init__(self):
        self.lines, self.errors, self.warnings = [], 0, 0

    def head(self, title):
        self.lines.append(f"\n{title}")

    def ok(self, msg):
        self.lines.append(f"  ok     {msg}")

    def info(self, msg):
        self.lines.append(f"         {msg}")

    def warn(self, msg):
        self.warnings += 1
        self.lines.append(f"  WARN   {msg}")

    def error(self, msg):
        self.errors += 1
        self.lines.append(f"  ERROR  {msg}")


def check_format(sections, raw, r):
    r.head("1. Format")
    missing = [k for k, v in sections.items() if not v]
    if missing:
        r.error(f"could not find section(s): {', '.join(missing)}. Headings must be '## OPENING', '## BODY WORK', '## CLOSING', each followed by a blank line.")
        return False
    r.ok("opening, body and closing found")
    for name, text in sections.items():
        speech = spoken_text(text)
        if re.search(r"^\s*#", text, re.M):
            r.error(f"{name}: a heading inside the section would be read aloud")
        if "*" in speech or "_" in speech:
            r.error(f"{name}: markdown emphasis in spoken text")
        if re.search(r"[()\[\]]", speech):
            r.error(f"{name}: brackets in spoken text (only '(pause 8s)' is allowed)")
        if "--" in speech or "—" in speech or "–" in speech:
            r.error(f"{name}: dash in spoken text; the voice cannot perform it, use a comma or a period")
        if re.search(r"\b\d+\b", speech):
            r.warn(f"{name}: digits in spoken text; spell numbers out")
    if not re.search(r"^\*\*Canon entry:\*\*", raw, re.M):
        r.warn("no '**Canon entry:**' line in the header")
    return True


def check_timing(sections, length_min, r):
    r.head("2. Timing")
    total_speech = total_pause = total_words = 0
    longest = (0.0, "")
    for name, text in sections.items():
        segs = parse_segments(text)
        n = len(words(spoken_text(text)))
        pause = sum(s["duration_s"] for s in segs if s["type"] == "pause")
        speech = n / SPEAKING_WPM[name] * 60
        total_words += n
        total_speech += speech
        total_pause += pause
        r.info(f"{name:8} {n:4d} words  ~{speech:5.0f}s speaking  {pause:5.1f}s silence  = {fmt_time(speech + pause)}")
        prev_text = ""
        for s in segs:
            if s["type"] == "text":
                prev_text = s["content"]
            elif s["duration_s"] > longest[0]:
                longest = (s["duration_s"], prev_text)
    total = total_speech + total_pause
    share = total_pause / total if total else 0
    r.info(f"{'total':8} {total_words:4d} words  ~{total_speech:5.0f}s speaking  {total_pause:5.1f}s silence  = {fmt_time(total)}  ({share:.0%} silence, {total_words / (total / 60):.0f} words/min overall)")
    tail = " ".join(longest[1].split())[-70:]
    r.info(f"longest silence: {longest[0]:.0f}s, after \"...{tail}\"")
    r.info("         (it should follow the most important thing the listener is asked to do)")
    if length_min:
        lo, hi = (length_min * 60 * f for f in LENGTH_WINDOW)
        if lo <= total <= hi:
            r.ok(f"estimated {fmt_time(total)} is inside the {length_min}-minute window ({fmt_time(lo)} to {fmt_time(hi)})")
        else:
            r.error(f"estimated {fmt_time(total)} is outside the {length_min}-minute window ({fmt_time(lo)} to {fmt_time(hi)})")
    else:
        r.info("no --length given, so running time was not judged")


def check_pauses(sections, r):
    r.head("3. Pause rules")
    found = False
    for name, text in sections.items():
        segs = parse_segments(text)
        seen_text = False
        prev_pause = 0.0
        for s in segs:
            if s["type"] == "pause":
                prev_pause = s["duration_s"]
                continue
            n = len(s["content"].split())
            if n < MIN_PHRASE_WORDS and not seen_text:
                found = True
                phrase = " ".join(s["content"].split())
                r.warn(f"{name}: \"{phrase}\" opens the section and is under {MIN_PHRASE_WORDS} words, so it is voiced on its own. Join it to the next sentence.")
            if n < MIN_PHRASE_WORDS and seen_text:
                found = True
                phrase = " ".join(s["content"].split())
                if prev_pause > MAX_INLINE_BREAK_S:
                    r.error(f"{name}: \"{phrase}\" is under {MIN_PHRASE_WORDS} words and follows a {prev_pause:.0f}s pause, which is too long to merge across, so it is voiced on its own. Lengthen the phrase or join it to the next sentence.")
                else:
                    r.warn(f"{name}: \"{phrase}\" is under {MIN_PHRASE_WORDS} words and will be merged into the phrase before it")
            seen_text = True
            prev_pause = 0.0
    if not found:
        r.ok("every phrase is long enough to be voiced on its own")


def check_anonymity(sections, db, r):
    r.head("4. Anonymity")
    ids = db.get("identifiers", {})
    clean = True
    for name, text in sections.items():
        speech = spoken_text(text)
        for pat in ids.get("block", []):
            # Capital-sensitive patterns (a name) stay case-sensitive.
            flags = 0 if pat in (r"\bDan\b", r"\bMuse\b", r"\bRaj\b", r"\bGod\b") else re.I
            for m in re.finditer(pat, speech, flags):
                clean = False
                r.error(f"{name}: \"{m.group(0)}\" could identify the source")
        for pat in ids.get("warn", []):
            for m in re.finditer(pat, speech, re.I):
                clean = False
                r.warn(f"{name}: \"{m.group(0)}\" is a dated or invented-sounding detail")
    if clean:
        r.ok("no identifiers found")


def check_patterns(sections, r):
    r.head("5. Patterns")
    all_speech = " ".join(spoken_text(t) for t in sections.values())

    hit = False
    for pat, why in BANNED:
        flags = 0 if pat == r"\bAND\b" else re.I
        for m in re.finditer(pat, all_speech, flags):
            hit = True
            r.error(f"\"{m.group(0)}\": {why}")
    if re.search(r"\bmanifest", spoken_text(sections["body"]), re.I):
        hit = True
        r.error("'manifest' in the guided section; it belongs in titles and, at most once, the opening or closing")
    if not hit:
        r.ok("no banned phrases")

    sents = sentences(all_speech)

    # Set up to knock down: "Not X. Just Y." / "It's not X, it's Y" / "don't have to X. Just Y."
    knock = []
    for i, s in enumerate(sents):
        nxt = sents[i + 1] if i + 1 < len(sents) else ""
        if re.match(r"(Not|No)\b", s) and re.match(r"(Just|But|Only)\b", nxt):
            knock.append(f"{s} {nxt}")
        elif re.search(r"\b(isn't|is not|it's not|not about)\b.*\b(it's|it is|about)\b", s, re.I) and "," in s:
            knock.append(s)
        elif re.search(r"\bdon't have to\b", s, re.I) and re.match(r"Just\b", nxt):
            knock.append(f"{s} {nxt}")
    (r.warn if knock else r.ok)(f"set up to knock down: {len(knock)}" + "".join(f"\n           \"{k}\"" for k in knock))

    maybes = [s for s in sents if re.match(r"(Or )?maybe\b", s, re.I)]
    (r.warn if len(maybes) >= 3 else r.ok)(f"sentences opening with 'Maybe': {len(maybes)}")

    ann = re.findall(ANNOUNCE, all_speech, re.I)
    (r.warn if ann else r.ok)(f"announcing a sentence ('here's the thing', 'here's what...'): {len(ann)}")

    stamps = [s for s in sents if len(words(s)) <= 3 and re.match(r"That('s| is)?\b", s) and s.endswith(".")]
    (r.warn if len(stamps) >= 2 else r.ok)(f"two-word stamps ('That counts.'): {len(stamps)}" + ("  " + " ".join(stamps) if stamps else ""))

    hedges = re.findall(HEDGE, all_speech, re.I)
    (r.warn if len(hedges) >= 4 else r.ok)(f"permission and hedging phrases: {len(hedges)}")

    for name, text in sections.items():
        ss = sentences(spoken_text(text))
        ls = [len(words(s)) for s in ss]
        short = [n <= 4 for n in ls]
        share = sum(short) / len(ls) if ls else 0
        run = best = 0
        run_at = 0
        for i, is_short in enumerate(short):
            run = run + 1 if is_short else 0
            if run > best:
                best, run_at = run, i
        msg = f"{name:8} {len(ls):3d} sentences, mean {sum(ls) / len(ls):.1f} words, longest {max(ls)}, {share:.0%} are four words or fewer"
        limit = 0.40 if name == "body" else 0.30
        if share > limit:
            r.warn(msg + f" (over {limit:.0%}: reads as staccato)")
        else:
            r.ok(msg)
        if best >= 3:
            quoted = " ".join(ss[run_at - best + 1 : run_at + 1])
            r.warn(f"{name}: {best} short sentences in a row: \"{quoted}\"")


def check_canon(raw, db, r):
    r.head("6. Canon")
    m = re.search(r"^\*\*Canon entry:\*\*\s*`?([\w-]+)`?", raw, re.M)
    if not m:
        r.info("no canon entry named in the header")
        return None
    sid = m.group(1)
    if sid.lower() == "none":
        r.ok("no personal material used")
        return None
    entry = next((s for s in db["stories"] if s["id"] == sid), None)
    if not entry:
        r.error(f"canon entry '{sid}' is not in data/stories.json")
        return None
    if entry.get("usable") is False:
        r.error(f"canon entry '{sid}' is retired")
        return entry
    cfg = db["config"]
    try:
        produced = json.loads((ROOT / "data" / "story_usage_log.json").read_text()).get("meditations_produced", 0)
    except FileNotFoundError:
        produced = 0
    cap = max(1, int(max(cfg["planned_total"], produced) * cfg["max_usage_pct"] / 100))
    used = entry.get("usage_count", 0)
    (r.error if used > cap else r.ok)(f"'{sid}' used {used} of {cap} allowed")
    return entry


def ngrams(tokens, n):
    return {" ".join(tokens[i : i + n]) for i in range(len(tokens) - n + 1)}


def check_repetition(path, sections, entry, r, n=5):
    r.head("7. Repetition against other current scripts")
    mine = [w.lower() for w in words(" ".join(spoken_text(t) for t in sections.values()))]
    allowed = set()
    if entry and entry.get("persona_passage"):
        allowed = ngrams([w.lower() for w in words(entry["persona_passage"])], n)
    my_grams = ngrams(mine, n) - allowed
    others = [p for d in ("drafts", "final") for p in sorted((ROOT / "scripts" / d).glob("*.md")) if p.resolve() != path.resolve()]
    if not others:
        r.info("no other current scripts to compare with")
        return
    for other in others:
        try:
            osec = parse_script(str(other))
        except Exception:
            continue
        if not all(osec.values()):
            continue
        theirs = [w.lower() for w in words(" ".join(spoken_text(t) for t in osec.values()))]
        shared = my_grams & ngrams(theirs, n)
        if not shared:
            r.ok(f"{other.name}: no shared {n}-word phrases")
            continue
        # Stitch overlapping n-grams back into the longest shared runs.
        runs, i = [], 0
        while i <= len(mine) - n:
            if " ".join(mine[i : i + n]) in shared:
                j = i + n
                while j < len(mine) and " ".join(mine[j - n + 1 : j + 1]) in shared:
                    j += 1
                runs.append(" ".join(mine[i:j]))
                i = j
            else:
                i += 1
        runs = sorted(set(runs), key=len, reverse=True)
        longest = max(len(x.split()) for x in runs)
        msg = f"{other.name}: {len(runs)} shared phrase(s), longest {longest} words" + "".join(f"\n           \"{x}\"" for x in runs[:6])
        (r.warn if len(runs) >= 4 or longest >= 8 else r.info)(msg)


def main():
    ap = argparse.ArgumentParser(description="Mechanical checks for a meditation script.")
    ap.add_argument("script", help="path to the script (.md)")
    ap.add_argument("--length", type=float, help="target length in minutes, e.g. 5")
    args = ap.parse_args()

    path = Path(args.script)
    raw = path.read_text()
    db = json.loads((ROOT / "data" / "stories.json").read_text())
    sections = parse_script(str(path))

    r = Report()
    if check_format(sections, raw, r):
        check_timing(sections, args.length, r)
        check_pauses(sections, r)
        check_anonymity(sections, db, r)
        check_patterns(sections, r)
        entry = check_canon(raw, db, r)
        check_repetition(path, sections, entry, r)

    print(f"check_script: {path}")
    print("\n".join(r.lines))
    print(f"\n{r.errors} error(s), {r.warnings} warning(s)")
    sys.exit(1 if r.errors else 0)


if __name__ == "__main__":
    main()
