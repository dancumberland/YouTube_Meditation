# Project Instructions

## Project: YouTube Meditation

An AI-driven YouTube content creation system for producing high-quality guided meditations focused on manifestation, sleep, and gratitude. This project automates the entire pipeline from market research and content gap analysis, through script generation and voice synthesis, to video creation and YouTube publishing with ongoing performance optimization.

---

## Session Management

### Crash Recovery (For User)

After a crash, context clear, or new session, say any of:
- "Where were we?"
- "Catch up"
- "Continue"

Claude will read `ACTIVE_WORK.md` and get oriented. If you remember what was happening, add: "We were working on X" to help.

### Session Start Protocol

**At the start of EVERY session, YOU MUST:**

1. Read `ACTIVE_WORK.md` to understand current tasks and state
2. If "In Progress" has items → that's what was happening (possibly interrupted)
3. Review recent session logs in `.claude/sessions/` if more context needed

### Active Work Tracking

The file `ACTIVE_WORK.md` is the **crash-recovery and handoff system**. It survives context clears and session restarts.

**CRITICAL: Update "In Progress" IMMEDIATELY when starting ANY task - BEFORE doing the work.** This ensures crashes mid-task still show what was being attempted.

**Update timing:**
| Event | Action |
|-------|--------|
| Starting a task | Add to "In Progress" IMMEDIATELY (before doing work) |
| Completing a task | Move from "In Progress" → "Completed Today" |
| Hitting a blocker | Note in "Context" section |
| Before `/clear` | Ensure "In Progress" reflects current state |
| Long task checkpoint | Update "Current step" in "In Progress" |

### ACTIVE_WORK.md Structure

```markdown
# Active Work

Last updated: [date]

## In Progress
<!-- IMMEDIATELY updated when starting ANY task -->
Working on: [description]
Key files: [relevant files]
Current step: [where I am in the task]

## Completed Today
- [finished task 1]
- [finished task 2]

## Context
<!-- Only info needed for current work -->
- [relevant decisions]
- [blockers]
- [dependencies]

## Next Up
- [queued task 1]
- [queued task 2]
```

### Bloat Prevention

| Section | Max Size | Rule |
|---------|----------|------|
| In Progress | 1-3 items | Current focus only |
| Completed Today | ~10 items | Clear at new session start |
| Context | As needed | Only current work info |
| Next Up | 5-7 items | Queue, not backlog |

**Target:** 50-80 lines. **Max:** 100 lines. Detailed history belongs in `.claude/sessions/` logs, not ACTIVE_WORK.md.

### Context Management

| Context Level | Action |
|---------------|--------|
| 0-50% | Working normally |
| 50-70% | Consider wrapping up current phase |
| 70%+ | Update ACTIVE_WORK.md, then `/clear` |
| 80%+ | Quality degrades - clear immediately |

**Before clearing context:**
1. Run `/context-reset` (syncs state, then instructs you to /clear)
2. After /clear, run `/context-reload` to restore state

**Or simply use `/compact`** - it handles context management automatically in one command.

### Session Logging

**At the end of significant sessions, document in `.claude/sessions/`:**

File format: `YYMMDD.HHMM-brief-description.md`

Template:
```markdown
# Session: Brief Description

**Date**: YYYY-MM-DD
**Duration**: ~X hours
**Type**: feature | bugfix | infrastructure | documentation

## Summary
What was accomplished in 2-3 sentences.

## Changes Made
- List of significant changes
- Files modified

## Decisions Made
- Key decisions and rationale

## Next Steps
- Immediate next actions
- Blockers if any
```

Update `.claude/INDEX.md` with session entry.

---

## Global Resources

**ALWAYS check both project AND global locations for skills, commands, and configuration:**

| Resource | Project Location | Global Location |
|----------|------------------|-----------------|
| Skills | `.claude/skills/` | `~/.claude/skills/` |
| Commands | `.claude/commands/` | `~/.claude/commands/` |
| Settings | `.claude/settings.local.json` | `~/.claude/settings.json` |

When searching for or updating skills/commands, **search both locations**:
```bash
# Project skills
.claude/skills/**/*

# Global skills (ALWAYS CHECK THIS TOO)
~/.claude/skills/**/*
```

---

## Task Delegation

Use the built-in Task tool for heavy lifting. This keeps the main conversation focused while subagents handle research and exploration.

### When to Delegate

| Task Type | Subagent Type | Why |
|-----------|---------------|-----|
| File searches | `Explore` | Multiple search attempts don't pollute context |
| Codebase exploration | `Explore` | Keeps exploration out of main context |
| Research tasks | `general-purpose` | Extensive reading without filling context |
| Planning | `Plan` | Architecture decisions with full exploration |
| Parallel operations | Multiple `Task` calls | Run simultaneously, consolidate results |

### When to Stay in Main Thread

- Final decision-making and synthesis
- User interaction and clarification
- Small, quick operations
- Tasks requiring full conversation context

### How to Delegate

```
# Single exploration
Task tool with subagent_type=Explore: "Find all API endpoints"

# Research
Task tool with subagent_type=general-purpose: "Research authentication patterns"

# Parallel operations
Launch multiple Task calls simultaneously for independent work
```

---

## Tool Optimization

### Context-Efficient Patterns

**Use `@file` references instead of Read tool:**
```
# DON'T: Read /src/utils/auth.js and explain it
# DO: Explain the logic in @src/utils/auth.js
```

**Use Glob for structure, not Read:**
```
# DON'T: Read all files to list components
# DO: Use glob to find all *.tsx in src/components
```

**Use Grep for searches:**
```
# DON'T: Read files to find handleClick functions
# DO: Use grep to find handleClick across the codebase
```

**Limit bash output:**
```
# DON'T: npm test (floods context)
# DO: npm test 2>&1 | tail -20
```

---

## Project Structure

```
YouTube_Meditation/
├── scripts/
│   ├── drafts/        # Scripts being written and reviewed
│   ├── final/         # Scripts that passed review and were logged
│   ├── packaging/     # Title, description and thumbnail text per script
│   └── archive/       # Retired v1 and v2 scripts
├── data/
│   ├── stories.json           # Narrator canon, with sources and usage counts
│   └── story_usage_log.json   # Which script used which entry
├── tools/
│   └── check_script.py        # Timing, pause rules, anonymity, patterns, overlap
├── research/
│   ├── timing/pipeline/       # NARRATOR.md, CLAIMS.md, agents/, playbooks/, workflow/
│   ├── packaging/             # POSITIONING.md
│   ├── manifestation/         # Keyword and title research
│   ├── timing/                # Competitor timing analysis and transcripts
│   └── audio/, automation/, youtube/   # Earlier research
├── src/
│   ├── voice/         # ElevenLabs generation and the script parser
│   └── audio/         # Music generation
├── ClientData/BrandVoice/     # Dan's corpus: the source for the canon
├── audio/, video/, cover_images/   # Generated media (audio files, video and images are gitignored)
├── .claude/           # CLAUDE.md, INDEX.md, sessions/
├── ACTIVE_WORK.md     # Current task tracking
└── PROJECT_STATUS.md  # Project status and metrics
```

---

## Common Tasks

**"What's the current status?"**
→ Read `ACTIVE_WORK.md` for current tasks and blockers, and `PROJECT_STATUS.md` for metrics

**"Continue where we left off"**
→ Run `/context-reload` to reload state from ACTIVE_WORK.md

**"I need to clear context"**
→ Use `/compact` (recommended) or `/context-reset` then `/clear` then `/context-reload`

**"Research content gaps"**
→ Analyze YouTube search trends, competitor performance, and meditation topic gaps

**"Generate meditation script"**
→ Follow `research/timing/pipeline/workflow/ORCHESTRATION_GUIDE.md` from step 1. Do not write a script from memory of the genre.

**"Create audio"**
→ `python3 src/voice/generate_phrase_by_phrase.py <script> --music <music file>` (see "Voice generation" below)

**"Optimize video performance"**
→ Analyze click-through rates, update titles/thumbnails based on successful patterns

---

## Meditation Script Pipeline

This is pipeline v3, built 2026-12-04. The earlier "Dan-As-Teacher" pipeline (three writers, eight voice markers, a scoring gate) is retired and lives in `research/timing/pipeline/archive_v2/`. Do not follow anything in that folder for new scripts.

Full instructions: `research/timing/pipeline/workflow/ORCHESTRATION_GUIDE.md`

### Who is speaking

The narrator is a **persona derived from Dan's content and anonymized**. Dan wanted his perspective on the channel without the scripts being autobiography (his decision, 2026-12-04). The voice is synthetic, not a clone of his.

- `research/timing/pipeline/NARRATOR.md` defines the persona: how they talk, what they believe, what they never say.
- `data/stories.json` is the canon: every personal thing the narrator may say. Each entry holds what Dan actually said (`source.excerpt`), the anonymized version (`persona_passage`), and what was removed.

Two rules follow from this, and they matter more than any style note:

1. **Nothing personal outside the canon.** No new anecdotes, jobs, family details, or "last week I..." If a script needs something the canon lacks, mine Dan's corpus in `ClientData/BrandVoice/` and add an entry with its source first.
2. **Nothing that identifies Dan.** No names, places, ages, dates, counts, or specific jobs. The checker enforces the list in `data/stories.json` under `identifiers`.

### The flow

1. Set the assignment: theme, length, and a one-sentence angle.
2. Choose the way in: a canon entry under the usage cap, or no personal material.
3. Make sure the theme has a playbook in `research/timing/pipeline/playbooks/`. Only manifestation exists so far.
4. One writer drafts the whole script from `research/timing/pipeline/agents/WRITER.md`.
5. Run `python3 tools/check_script.py scripts/drafts/<file>.md --length <minutes>` and fix every ERROR.
6. A fresh reader does a cold read from `research/timing/pipeline/agents/COLD_READ.md`. It must not see the writer prompt.
7. Dan listens to the first ten scripts and to the first of any new theme or length.
8. Log usage in `data/stories.json` and `data/story_usage_log.json`, move the script to `scripts/final/`.
9. Generate the voice.
10. Write title and description from `research/packaging/POSITIONING.md`.

### What goes wrong, and the rule that prevents it

| Failure seen in v2 | Rule now |
|--------------------|----------|
| Invented or stale facts about Dan's life | Canon only, with a source for every entry |
| "Your brain doesn't know the difference between imagining and doing" | Science lines come only from the "can say" column of `research/timing/pipeline/CLAIMS.md`. Default is to make no claim. |
| Scripts that met quotas and sounded like a checklist | No quotas. `WRITER.md` lists patterns to leave out and the checker counts them. |
| A gate that passed everything 8/8 | The checker measures, the cold read reacts, and a person listens. Nobody scores. |
| Three sections that did not know about each other | One writer, one pass |
| Breath pauses lost in the audio | Pause rules below |

### Script format and pause rules

The voice generator parses the file mechanically (`src/voice/script_format.py`), so the format is fixed: `## OPENING`, `## BODY WORK`, `## CLOSING`, each followed by a blank line and separated by `---`. Everything under those headings is spoken.

| Mark | Silence |
|------|---------|
| `...` | 0.7 s |
| `~~` | 2 s |
| `~~~` | 3 s |
| `(pause 8s)` | as stated |

Each stretch of text between pause marks is voiced as a separate request, and a stretch of one to three words voiced alone can get strange intonation. The generator merges a short stretch into the one before it when the pause between them is three seconds or less. After a longer pause it is voiced alone. So keep every stretch at four words or more, and never put a pause longer than three seconds directly before a short one. The checker reports both. Measurements behind this rule: `research/audio/TTS_MODEL_TEST_261204.md`.

### Length

Do not budget by words per minute from memory. Run the checker: it estimates running time from word count and scripted silence using rates fitted to generated audio (`SPEAKING_WPM` in `tools/check_script.py`). Refit those rates whenever new audio is generated.

### Voice generation

```bash
python3 src/voice/generate_phrase_by_phrase.py scripts/final/<file>.md [--music <music file>] [--out <dir>] [--model <model id>]
```

- Without `--music` it writes a voice-only track, which is enough for a listen-through. It always writes a `_timing.json` with real phrase start times.
- Needs `ELEVENLABS_API_KEY`. Locally that is in `.env`. In the `youtube-meditation` cloud environment the key is injected by the network proxy, so set the variable to the placeholder `proxy-injected` for the command.
- The voice is the synthetic "Meditation Guide" voice in `src/voice/voice_config.json`. It is not Dan's cloned voice, and it should not become one without his say-so, because the narrator is a persona.
- Stay on `eleven_multilingual_v2` unless Dan chooses otherwise. It is the only model that honors the slow speed setting. The v3 and v4 models accept a speed value and break tags and ignore both (`research/audio/TTS_MODEL_TEST_261204.md`).
- Generated `.mp3` and `.wav` files under `audio/` are gitignored, so audio and music beds are not in the repo. Ask Dan where the music file lives if it is missing.
- After rendering, confirm the audio says what the script says, and replace the estimated chapter times in the packaging file with the times from `_timing.json`.

### Quick reference

| I want to... | Read |
|--------------|------|
| Run the pipeline | `research/timing/pipeline/workflow/ORCHESTRATION_GUIDE.md` |
| Know who the narrator is | `research/timing/pipeline/NARRATOR.md` |
| See what the narrator may say about their life | `data/stories.json` |
| See what the narrator may claim about why it works | `research/timing/pipeline/CLAIMS.md` |
| Write a script | `research/timing/pipeline/agents/WRITER.md` |
| Review a script | `research/timing/pipeline/agents/COLD_READ.md` |
| Check a script | `tools/check_script.py` |
| See the reference script | `scripts/drafts/261204_manifestation_5min_todays_win_v3.md` |
| Write a title or description | `research/packaging/POSITIONING.md` |
| Find Dan's original words | `ClientData/BrandVoice/TMM_Podcast_Voice/L1_DanSpeech/` |
| See why v2 was retired | `.claude/sessions/261204.0018-copy-writing-audit.md` |

### The pipeline is working when

- Dan listens to a script and would put it on his channel without changing a line.
- A listener who plays three videos does not hear the same script three times.
- Nothing in any script could be traced to a real person, and nothing in it is made up.
- A note Dan gives once does not need giving again, because it went into `NARRATOR.md`, `WRITER.md` or the checker.

---

## PM System Integration

This project is connected to the central Project Management system. Use these commands for client work tracking:

| Command | When to Use | What It Does |
|---------|-------------|--------------|
| `/project-update [client]` | **BEFORE** working | Pulls status from Gmail, TLDV, PROJECT.md |
| `/log-session [client]` | **AFTER** working | Documents what you accomplished |
| `/project-sync` | Periodically | Syncs all PROJECT.md files to central DB |
| `/done [task or client]` | When finished | Marks task complete or ends session |

**Typical workflow:**
1. `/project-update ClientName` - get current status
2. Do the work
3. `/log-session ClientName - completed X, Y, Z`

---

## Project-Specific Rules

### Content Pipeline Phases

1. **Research Phase**
   - Competitor analysis: Download, transcribe with timestamps, analyze timing patterns
   - Gap analysis: Identify underserved meditation topics, lengths, and keywords
   - Performance patterns: Extract successful title/thumbnail/content patterns

2. **Content Creation Phase**
   - Script generation: Use existing content + enhancement system
   - Voice synthesis: 11 Labs integration for natural meditation voice
   - Timing optimization: Match timing patterns from successful competitors
   - Background music: Integration (Suno or similar)
   - Cover images: Generate with Image Gen using existing process

3. **Publishing Phase**
   - Bulk content creation: Multiple lengths (5min, 10min, 20min, 30min, 60min)
   - YouTube API: Automated publishing with optimized metadata
   - Initial optimization: Best-practice titles and thumbnails

4. **Optimization Phase**
   - Performance monitoring: Track views, CTR, watch time
   - A/B testing: Title and thumbnail variants
   - Continuous improvement: Update based on performance data

### Key Focus Areas

- **Meditation Themes**: Manifestation, Sleep, Gratitude (primary)
- **Length Variety**: Critical for discoverability - multiple duration options
- **Timing Precision**: Match successful competitor pacing patterns
- **Quality Standards**: High-quality voice, professional background music
- **Market Research**: Data-driven content decisions based on gaps and performance

### Integration Points

- 11 Labs API for voice synthesis
- YouTube API for publishing and analytics
- Image generation for cover images
- Transcription service for competitor analysis
- Music generation/library for backgrounds

### Success Metrics

- Content gap coverage
- Publication velocity (bulk creation capability)
- Click-through rate optimization
- Watch time/completion rate
- Organic growth rate
