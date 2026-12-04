# Active Work

**Last Updated**: 2026-12-04
**Session**: Copy and writing audit complete, awaiting decisions

---

## In Progress

Nothing in progress. Copy audit is finished and waiting on three decisions from Dan (see Context).

## Completed Today

- Deep audit of script copy and the writing pipeline (no scripts or prompts changed)
- Findings logged in `.claude/sessions/261204.0018-copy-writing-audit.md`

## Context

Verdict: not ready to ship. The problem is mostly upstream of the prose.

Waiting on Dan:
1. Narrator: Dan's own voice (clone or recorded), or a persona voice with no Dan autobiography? Production voice today is a library blend, not Dan (`src/voice/voice_config.json`).
2. Which stories in `data/stories.json` are still true? "Kids seven, four, and two" and the 800 sq ft home are frozen from old interviews.
3. Is the morning meditation practice he described on Serve Conscious (Muse headband, reading, journaling) still true and usable?

Key findings:
- "Both things are true" and "here's what I'm learning" have 0 hits in ~113k words of Dan's speech; the 8 voice markers are a caricature
- Invented anecdotes ("11pm last Tuesday") are taught as gold examples, against CORE.md's no-fabrication rule
- "Your brain doesn't know the difference... That's neuroscience" is an overclaim; v1's honest line was cut
- Marker quotas produce staccato AI cadence (v2 body averages 5.2 words a sentence)
- Agent 3 and gate prompts contradict the playbook
- No titles, descriptions or positioning copy exist

## Next Up

- Rebuild `data/stories.json` with verbatim, dated passages and a `still_true` flag
- Replace Agents 2/3/4 with one single-pass writer; drop marker quotas
- Replace the gate with computed timing, a fact check, a cold read, and Dan's read-aloud
- Re-cut "Today's Win" as the reference script and regenerate audio
- Write positioning line, titles and descriptions
- Then: sleep and gratitude playbooks, video assembly

---

## Key Files

| File | Purpose |
|------|---------|
| `src/voice/generate_phrase_by_phrase.py` | Main generator with section settings |
| `src/audio/generate_music.py` | ElevenLabs Music API wrapper |
| `audio/ab_test/a2_phrase/260201_manifestation_5min_todays_win_v2_final.mp3` | Latest meditation |
| `audio/music/ambient_hopeful_pads_only.mp3` | Approved background music |
| `.claude/sessions/261204.0018-copy-writing-audit.md` | Copy audit findings with file and line evidence |
