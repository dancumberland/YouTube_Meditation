# Orchestration Guide (pipeline v3)

How one meditation script goes from an idea to a voiced file. This replaces the v2 guide in `archive_v2/`.

## What changed from v2, and why

| v2 | v3 | Reason |
|----|----|--------|
| First-person "Dan," with his family details | An anonymized persona derived from his content (`NARRATOR.md`) | Dan's decision, 2026-12-04: he wanted the perspective, not autobiography |
| Story database of one-line summaries | Canon: what Dan said, plus an anonymized passage (`data/stories.json`) | Writers were paraphrasing summaries, and the paraphrases were flatter than the originals |
| Three writers in parallel | One writer, one pass (`agents/WRITER.md`) | Parallel writers could not hear each other: the close repeated the body and nothing called back |
| Eight voice markers with quotas | A short list of patterns to leave out | The quotas were met by count and produced the cadence people associate with AI |
| Quality gate that scored 8/8 | Checker, cold read, then a person listening | The gate approved everything, miscounted words and praised an overclaim |
| Science lines written freely | `CLAIMS.md` | "Your brain doesn't know the difference" shipped in v2 |

## The steps

### 1. Set the assignment

Theme, length, and the angle for this script in one sentence ("the night before a hard conversation," "a midday reset when the morning went badly"). The angle is what makes this script different from the last one. Check `playbooks/<theme>.md`, "Ways scripts should differ," against the current scripts in `scripts/`.

### 2. Choose the way in

Either a canon entry or no personal material.

For a canon entry, pick from `data/stories.json` an entry that suits the angle, is not marked `"usable": false`, and has the lowest `usage_count` under the cap (`floor(max(planned_total, meditations_produced) * 0.07)`). Do not use a story in every script. A narrator who tells a personal story every single time wears thin, so aim for roughly two scripts in three.

### 3. Make sure the theme has a playbook

`playbooks/manifestation.md` exists. Sleep and gratitude do not yet. A playbook needs the same sections as the manifestation one: what the theme means on this channel, what the listener has done by the end, building blocks, where the silence goes, length budgets, ways scripts should differ, and words that are out. Any new statement about why a practice works goes into `CLAIMS.md` first, with a source someone has read.

### 4. Write

Give a writer `agents/WRITER.md` and the inputs it lists. One writer drafts the whole script. Save it to `scripts/drafts/YYMMDD_<theme>_<length>_<slug>.md`.

### 5. Check

```bash
python3 tools/check_script.py scripts/drafts/<file>.md --length 5
```

Fix every ERROR. Read every WARN and decide. The checker measures; it has no opinion on whether the script is good.

### 6. Cold read

Give a fresh reader `agents/COLD_READ.md`, the script, `NARRATOR.md`, `CLAIMS.md` and the canon entry. Do not give it `WRITER.md` or the playbook: it should react as a listener would. Apply what it marks "must change," weigh the rest, and run the checker again.

### 7. Listen

Generate the audio (step 9) and have Dan listen once with his eyes closed. This applies to the first ten scripts and to the first script of any new theme or length. He notes any line he would not put on his channel.

When a note would apply to future scripts too, change `NARRATOR.md` or the pattern list in `WRITER.md`, and add a regex to `tools/check_script.py` if it can be counted. A note that only fixes one script will come back in the next one.

### 8. Log

- Increase `usage_count` for the canon entry in `data/stories.json`.
- Add the script to `data/story_usage_log.json` and increase `meditations_produced`.
- Move the script to `scripts/final/`.

### 9. Voice

```bash
python3 src/voice/generate_phrase_by_phrase.py scripts/final/<file>.md --music <path to music file> --out audio/<script name>
```

Leave out `--music` for a voice-only track, which is all the listen-through in step 7 needs. Every run also writes `<script>_timing.json` with the real start time of each phrase.

- The key: `ELEVENLABS_API_KEY` in `.env` on a local machine. In the `youtube-meditation` cloud environment the proxy supplies the key, so run the command with `ELEVENLABS_API_KEY=proxy-injected`.
- The model: `eleven_multilingual_v2`, the default. It is the only one that honors the slow speed setting. See `research/audio/TTS_MODEL_TEST_261204.md` before changing it.
- The music: audio files are gitignored, so the bed used for earlier versions (`audio/music/ambient_hopeful_pads_only.mp3`) exists only on the machine that made it.

After rendering:

1. Check the audio against the script. Transcribing it and comparing the words catches a dropped or garbled phrase without anyone listening for five minutes.
2. Put the real chapter times from `_timing.json` into the packaging file.
3. If the real length is more than a few seconds off the checker's estimate, refit `SPEAKING_WPM` in `tools/check_script.py` from the same file.

### 10. Package

Title, description and thumbnail text, following `research/packaging/POSITIONING.md`. Save to `scripts/packaging/`.

## Where things are

| What | Where |
|------|-------|
| Who is speaking | `research/timing/pipeline/NARRATOR.md` |
| The narrator's life, with sources | `data/stories.json` |
| What may be claimed | `research/timing/pipeline/CLAIMS.md` |
| Theme playbooks | `research/timing/pipeline/playbooks/` |
| Writer and cold-read prompts | `research/timing/pipeline/agents/` |
| Checker | `tools/check_script.py` |
| Script file format | `src/voice/script_format.py` |
| Reference script | `scripts/drafts/261204_manifestation_5min_todays_win_v3.md` |
| Packaging rules | `research/packaging/POSITIONING.md` |
| Retired v2 material | `research/timing/pipeline/archive_v2/`, `scripts/archive/` |
