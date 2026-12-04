# Active Work

**Last Updated**: 2026-12-04
**Session**: Pipeline v3 rebuild (persona narrator)

---

## In Progress

Working on: Generating audio for the v3 reference script
Key files: `scripts/drafts/261204_manifestation_5min_todays_win_v3.md`, `src/voice/generate_phrase_by_phrase.py`
Current step: Needs an ElevenLabs key in the cloud environment and a music bed (`audio/` is gitignored, so the approved one is not in the repo)

## Completed Today

- Narrator defined as an anonymized persona derived from Dan's content (`research/timing/pipeline/NARRATOR.md`)
- Story database rebuilt as a canon: 16 entries, each with Dan's verbatim source passage, an anonymized version, and what was removed (`data/stories.json`)
- Three writers replaced by one (`agents/WRITER.md`); marker quotas dropped; invented examples gone
- Claims ledger written (`research/timing/pipeline/CLAIMS.md`); new manifestation playbook built on it
- Gate replaced: `tools/check_script.py` (timing, pause rules, anonymity, patterns, canon cap, overlap) plus `agents/COLD_READ.md`
- "Today's Win" re-cut as the v3 reference script, then revised after an independent cold read: checker reports 0 errors, 0 warnings, 5:17 estimated
- Positioning and packaging copy written (`research/packaging/POSITIONING.md`, `scripts/packaging/`)
- v2 prompts and scripts moved to `archive_v2/` and `scripts/archive/`; stale guides marked superseded
- `.claude/CLAUDE.md` pipeline section rewritten for v3; new `ORCHESTRATION_GUIDE.md`

## Context

Decisions made in this session that Dan can veto:
- "Anonymized persona" is read as: the narrator still tells first-person stories taken from Dan's content, with names, places, ages, dates, counts and jobs removed. Nothing is invented.
- The practice now includes meeting the likely obstacle and choosing a response. That is where the evidence is, and the genre leaves it out.
- Affirmations are three "words to try on," offered, not asserted.
- The dentists story is marked unusable (no source found). The janitor story is relabeled as one Dan heard, not a client of his.
- `POSITIONING.md` recommends a short note that the voice is synthetic and the narrator is a persona. Dan's call.

Known gaps:
- No audio exists for v3. `audio/` is gitignored, so the approved music bed is not in the repo either.
- The v2 audio probably lost its 4 to 5 second breath pauses: short phrases were merged with inline breaks that ElevenLabs caps near 3 seconds. The checker now flags this in scripts; the generator itself is unchanged.
- References in `CLAIMS.md` were written from memory. Fine for scripts, which never cite them. Check before naming one publicly.
- Title choices rest on judgment, not search data.
- `SPEAKING_WPM` in the checker is fitted to a single audio file.

## Next Up

- Dan listens to the v3 reference script (or reads it aloud) and marks any line he would not publish
- Generate v3 audio; refit `SPEAKING_WPM`; replace estimated chapter times in the packaging file
- Retest the four-word phrase rule on a current ElevenLabs model
- Fix the generator so long pauses before short phrases are real silence, not capped inline breaks
- Second and third manifestation scripts with different angles, to prove the scripts do not converge
- Sleep and gratitude playbooks (each needs its own claims rows first)
- Video assembly

---

## Key Files

| File | Purpose |
|------|---------|
| `research/timing/pipeline/workflow/ORCHESTRATION_GUIDE.md` | How to run pipeline v3 |
| `research/timing/pipeline/NARRATOR.md` | Who is speaking |
| `data/stories.json` | Narrator canon with sources and usage counts |
| `tools/check_script.py` | Mechanical checks before any review |
| `scripts/drafts/261204_manifestation_5min_todays_win_v3.md` | Reference script |
| `src/voice/generate_phrase_by_phrase.py` | Voice generator |
| `.claude/sessions/261204.0018-copy-writing-audit.md` | Why v2 was retired |
| `.claude/sessions/261204.0300-pipeline-v3-persona-rebuild.md` | What this rebuild changed and why |
