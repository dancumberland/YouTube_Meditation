# Active Work

**Last Updated**: 2026-12-04
**Session**: Pipeline v3 rebuild (persona narrator)

---

## In Progress

Working on: Nothing mid-flight. Pipeline v3, the reference script and its voice-only audio are done.
Key files: `scripts/drafts/261204_manifestation_5min_todays_win_v3.md`, `research/audio/TTS_MODEL_TEST_261204.md`
Current step: Waiting on Dan to listen to the two renders and the short-phrase samples sent to him on 2026-12-04

## Completed Today

- Narrator defined as an anonymized persona derived from Dan's content (`research/timing/pipeline/NARRATOR.md`)
- Story database rebuilt as a canon: 16 entries, each with Dan's verbatim source passage, an anonymized version, and what was removed (`data/stories.json`)
- Three writers replaced by one (`agents/WRITER.md`); marker quotas dropped; invented examples gone
- Claims ledger written (`research/timing/pipeline/CLAIMS.md`); new manifestation playbook built on it
- Gate replaced: `tools/check_script.py` (timing, pause rules, anonymity, patterns, canon cap, overlap) plus `agents/COLD_READ.md`
- "Today's Win" re-cut as the v3 reference script, then revised after an independent cold read (checker: 0 errors, 0 warnings)
- v3 rendered voice-only on `eleven_multilingual_v2` (5:02) and `eleven_v4` (4:43); both transcribed back and match the script 344 of 344 words
- Voice models tested: only Multilingual v2 honors the speed setting and break tags (`research/audio/TTS_MODEL_TEST_261204.md`)
- Generator fixed: long pauses stay real silence; `--model`, `--out`, optional `--music`, timing manifest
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
- Nobody has listened to the v3 audio. Words and timing are verified; how it sounds is not.
- No music mix. Generated audio is gitignored, so the approved music bed is not in the repo.
- The four-word phrase rule was kept on the strength of a crude pitch estimate. Dan's ear on the sample files settles it.
- References in `CLAIMS.md` were written from memory. Fine for scripts, which never cite them. Check before naming one publicly.
- Title choices rest on judgment, not search data.

Cloud sessions: the `youtube-meditation` environment holds the ElevenLabs key. Run the generator there with `ELEVENLABS_API_KEY=proxy-injected`.

## Next Up

- Dan listens to the v3 render and marks any line he would not publish; picks Multilingual v2 or v4
- Mix the chosen render with the approved music bed (on the machine that has it, or add the file)
- Second and third manifestation scripts with different angles, to prove the scripts do not converge
- Sleep and gratitude playbooks (each needs its own claims rows first)
- Check the two YouTube policy questions in `research/packaging/POSITIONING.md`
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
| `research/audio/TTS_MODEL_TEST_261204.md` | What each voice model honors, measured |
| `.claude/sessions/261204.0018-copy-writing-audit.md` | Why v2 was retired |
| `.claude/sessions/261204.0300-pipeline-v3-persona-rebuild.md` | What this rebuild changed and why |
