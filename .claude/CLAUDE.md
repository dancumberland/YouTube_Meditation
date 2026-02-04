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
├── scripts/           # Meditation scripts (source content)
├── audio/             # Generated audio files
│   ├── voice/         # Voice-synthesized meditation audio
│   └── background/    # Background music files
├── video/             # Generated video files
├── cover_images/      # Generated cover/thumbnail images
├── research/          # Market research and competitor analysis
│   ├── gaps/          # Content gap analysis
│   └── competitors/   # Competitor video analysis
├── src/               # Source code
│   ├── research/      # Research automation scripts
│   ├── content/       # Content generation scripts
│   ├── voice/         # Voice synthesis (11 Labs integration)
│   ├── video/         # Video assembly scripts
│   ├── youtube/       # YouTube API integration
│   └── optimization/  # Performance optimization scripts
├── .claude/           # Claude configuration
│   ├── CLAUDE.md      # This file
│   ├── INDEX.md       # Session index
│   └── sessions/      # Session logs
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
→ Create script based on target length, theme (manifestation/sleep/gratitude), and timing analysis

**"Create audio"**
→ Synthesize voice with 11 Labs, combine with background music, match timing patterns

**"Optimize video performance"**
→ Analyze click-through rates, update titles/thumbnails based on successful patterns

---

## Meditation Script Pipeline

### The Dan-As-Teacher System

This project uses a **streamlined pipeline** with story tracking to create meditation scripts that sound like Dan Cumberland teaching meditation (not generic AI meditation content).

**Location:** `research/timing/pipeline/`

**Key Innovation:** Dan-As-Student model - "What would Dan teach if he practiced meditation for 6 months as a fellow practitioner?"

**Key Data:** `data/stories.json` (story catalog + 7% usage cap) and `data/story_usage_log.json` (tracking)

### Core Mental Model

**Every agent asks:** "How would Dan teach this meditation?"

- Not: "How do meditation teachers sound?"
- But: "How does DAN sound when teaching?"

This is Dan as **vulnerable teacher sharing what he's learning**, not Dan as meditation guru.

### Dan's Voice Data Locations

Agents need to read Dan's actual voice patterns from:

```
ClientData/BrandVoice/
├── TMM_Podcast_Voice/
│   └── L3_Synthesis/
│       ├── 01_Core_Frameworks.md
│       ├── 02_Core_Stories.md
│       ├── 03_Core_Metaphors.md
│       └── 04_Key_Concepts.md
└── TMM_Voice/
    ├── L1_Samples/blog_posts/ (150+ samples)
    └── L3_Consolidated/
        ├── quotes.json (1,801 verified quotes)
        ├── stances.json (1,315 items)
        ├── stories.json (675 items)
        └── metaphors.json (684 items)
```

**Critical:** These are Dan's ACTUAL patterns, not meditation teacher patterns.

### The Pipeline

**Step 1: Story Selection (instant)**
- Query `data/stories.json` for theme-matching stories under 7% cap
- Prefer lowest usage count
- Assign story to Agent 2

**Step 2: Playbook Check (instant if cached)**
- Check `research/timing/pipeline/playbooks/{theme}.md`
- If cached → use it. If not → run Agent 1B (one-time per theme)

**Step 3: Writing Phase (parallel, ~30-45 min)**
- **Agent 2: Opening Teacher** — short story frame + into it
- **Agent 3: Meditation Guide** — body work (visualization, affirmations, settling)
- **Agent 4: Integration Teacher** — closing with integration question

**Step 4: Validation (~20-30 min)**
- **Agent 5: Quality Gate** — 3-tier check (timing + voice + effectiveness)
- Includes story cap validation

**Step 5: Post-Pipeline (instant)**
- Log story usage to `data/story_usage_log.json`
- Update `usage_count` in `data/stories.json`
- Assemble FINAL_SCRIPT.md

**Deprecated:** Agent 1A (voice research) — replaced by story database + codified voice guidelines in prompts.

### How to Run the Pipeline

**See:** `research/timing/pipeline/workflow/ORCHESTRATION_GUIDE.md`

**Quick start:**
1. Choose parameters (Theme, Duration, Goal)
2. Select story from `data/stories.json` (under 7% cap)
3. Check playbook cache (`playbooks/{theme}.md`)
4. Run Agents 2 + 3 + 4 (writing phase, parallel)
5. Run Agent 5 (validation)
6. If PASS → log story, assemble script, export to 11 Labs
7. If FAIL → revise specific sections and re-validate

**Expected time:** ~45-60 minutes per script (repeat themes)

### Voice Markers (Quality Standards)

Agent 5 scores these **8 objective markers** - script must hit 8/8 for PASS:

1. **Opening Story (3-9 sentences, frames not teaches)**
   - ✅ "Beginning of 2022, I'd been so focused on where I was going that I looked up from my desk and couldn't recognize where I was."
   - ❌ "I want to share something I've been learning... Here's what happened... And here's what I'm learning from that..."
   - Must have: specific details (time, place, numbers), no lesson wrapper

2. **Both/And Perspective**
   - ✅ "You can want more AND appreciate what you have. Both things can be true."
   - ❌ "Abundance is good. Gratitude is also good." (not integrated)

3. **Contractions Throughout (35+ total)**
   - ✅ "You're" "don't" "let's" "it's" "you've"
   - ❌ "You are" "do not" "let us" "it is" "you have"
   - Even in slow body work: "You don't have to force anything. ~~"

4. **Invitational Language (not commanding)**
   - ✅ "If you can... soften that tension. ~~"
   - ✅ "See if you notice... ~~"
   - ✅ "You might feel... or maybe you don't. ~~"
   - ❌ "Soften that tension." "Notice the feeling." "You will feel..."

5. **Sentence Variation (burstiness)**
   - Mix: 1-3 word fragments + 20+ word complex sentences
   - ✅ "And here's the thing. ~~~ When we're constantly focused on what's missing... when we're always looking at the gap... we actually block ourselves from seeing what's already trying to reach us."
   - ❌ All sentences 10-15 words (too uniform)
   - **TTS Note:** Short fragments (1-3 words) are great for rhythm but should NOT be isolated between pause markers. Keep them attached to surrounding text. "Just... arrive." → "Just arrive."

6. **Voice Markers Present**
   - Em-dashes: "I was checking email—again—and I caught myself..."
   - Sentence fragments: "Not as concepts. ~~ But as truth. ~~~"
   - And/But starters: "And here's what I'm learning: ~~~"

7. **Integration Question (meaning-making)**
   - ✅ "What shifted for you in that practice?"
   - ✅ "What are you noticing?"
   - ❌ "How do you feel?" (too generic)
   - ❌ "Did you visualize clearly?" (performance-based)

8. **Fellow Practitioner Tone (not guru)**
   - ✅ "I've been practicing this for a few months. Here's what I'm learning..."
   - ✅ "I was skeptical at first—too woo-woo, too much sitting still."
   - ❌ "I have mastered the ancient art of meditation"
   - ❌ "Welcome, dear ones, to this sacred journey"

### Filter Questions (Anti-Woo-Woo)

**Agent 1B applies these 5 questions to EVERY expert meditation technique:**

1. **Evidence-based or woo-woo?**
   - ✅ Keep: Visualization (neuroscience-backed), gratitude practice (proven benefits)
   - ❌ Filter: "Raise vibration to frequency of abundance", "5th dimension connection"

2. **Accessible or gatekept?**
   - ✅ Keep: "You can be skeptical AND find this helpful"
   - ❌ Filter: "You must practice daily", "Advanced practitioners experience deeper states"

3. **Does it have Both/And perspective?**
   - ✅ Keep: "You can want more AND appreciate what you have"
   - ❌ Filter: Single-perspective "just be grateful" toxic positivity

4. **Is it meaning-centered?**
   - ✅ Keep: Integration questions, "What shifted for you?"
   - ❌ Filter: Pure technique without meaning-making

5. **Does it sound like Dan?**
   - ✅ Keep: Vulnerable admission, specific stories, conversational
   - ❌ Filter: Guru authority, spiritual bypassing, commanding tone

### Transformation Examples

**What gets filtered OUT → What Dan would say:**

| Expert Meditation Voice | Dan's Voice |
|-------------------------|-------------|
| ❌ "Raise your vibration to the frequency of abundance" | ✅ "Notice how abundance FEELS in your body - that calm, open, trusting state" |
| ❌ "Connect with your higher self in the 5th dimension" | ✅ "Notice if you feel a sense of spaciousness opening up" |
| ❌ "You must release all tension. You will feel abundance." | ✅ "If you're holding tension... you can soften it. Or not. Just notice." |
| ❌ "Empty your mind completely." | ✅ "If your mind wanders, that's normal. Just notice and come back." |
| ❌ "Welcome, dear ones, to this sacred journey" | ✅ "I want to share something I've been practicing." |

### Timing Standards

**Opening (scales with duration, 150 WPM):**

| Duration | Opening | Words | Story Sentences |
|----------|---------|-------|-----------------|
| 5 min | ~45s | ~100-120 | 3-5 |
| 10 min | ~60s | ~130-160 | 5-7 |
| 20 min | ~75s | ~160-190 | 5-9 |
| 30+ min | ~90s | ~190-230 | 5-9 |

- Welcome: 10-15s (~25-35 words)
- Story Frame: 20-30s (~50-80 words, 3-9 sentences)
- Into It: 10-15s (~25-35 words)

**Body Work (6 min, ~420 words at 70 WPM):**
- Visualization/Practice: 3min (~210 words)
- Affirmations: 2min (~140 words) - 8-12 total, present tense
- Integration: 1min (~70 words)
- Silence: 25-30% of total time

**Closing (2 min, ~300 words at 150 WPM):**
- Return to Awareness: 60s (~150 words)
- Integration Question: 30s (~75 words)
- Call to Action + Close: 30s (~75 words)

**Pause Notation:**
- `...` = 0.5-1 second pause
- `~~` = 2 second pause
- `~~~` = 3 second pause
- `(pause 5s)` = explicit longer pause

**Breath Cues:**
- Every 15-20 seconds in body work
- "Breathe in... ~~ breathe out... ~~"
- "Take a breath. ~~"

### One Voice, Three Speeds

**Critical:** This is the SAME voice at different paces, not three different voices.

- **Opening (150 WPM):** Dan teaching, conversational energy
- **Body Work (70 WPM):** Dan guiding, slower pace BUT SAME VOICE MARKERS
- **Closing (150 WPM):** Dan integrating, return to conversational

**Maintain throughout:**
- Contractions (even slow: "you're" not "you are")
- Both/And in affirmations
- Invitational language (never commanding)
- Dan's specific patterns

### Expected Learning Curve

**First Script Per Theme (~60-90 min):**
- Agent 1B runs to create cached playbook
- Quality Gate may catch issues
- Expect 1 revision round

**Repeat Scripts (~45-60 min):**
- Playbook cached, story selected from database
- Most scripts pass Quality Gate first attempt
- Story selection automatic (lowest usage under 7% cap)

### Quick Reference

| I want to... | Go to / Read... |
|--------------|-----------------|
| Run the pipeline | `research/timing/pipeline/workflow/ORCHESTRATION_GUIDE.md` |
| See agent prompts | `research/timing/pipeline/agents/*.md` |
| Check story database | `data/stories.json` + `data/story_usage_log.json` |
| Check cached playbooks | `research/timing/pipeline/playbooks/*.md` |
| Check timing patterns | `research/timing/TIMING_REPORT.md` |
| Review competitor analysis | `research/timing/transcripts/*.md` |
| See Dan's voice data | `ClientData/BrandVoice/TMM_Voice/L3_Database/voice_database.md` |

### Troubleshooting Common Problems

**Problem: Opening feels like a lesson**
- **Fix:** Remove "here's what I'm learning" wrapper. Story frames, doesn't teach.
- **Rule:** 3-9 sentences for the story, then "let's try this." Done.
- **Agent:** Agent 2 needs to revise opening

**Problem: Opening story too long (10+ sentences)**
- **Fix:** Cut to single beat. One moment. One image.
- **Example:** Not full backstory - just "I looked up from my desk and couldn't recognize where I was"
- **Agent:** Agent 2 needs to revise opening

**Problem: Body work feels rushed**
- **Fix:** Add more `~~~` (3-second pauses), reduce word count to ~400
- **Rule:** More silence = better meditation
- **Agent:** Agent 3 needs to add pauses

**Problem: Doesn't sound like Dan (Quality Gate fails Tier 2)**
- **Fix:** Check contractions (need 35+), add Both/And, include vulnerable admission
- **Check:** Review agent prompts for Dan's documented patterns
- **Agent:** Agent 2/3/4 depending on which section

**Problem: Story over 7% cap**
- **Fix:** Check `data/stories.json` for available stories
- **Option:** Add new stories from Dan's content or use observation openings
- **Cap recalculates:** `floor(max(planned_total, meditations_produced) * 0.07)`

**Problem: Affirmations sound woo-woo**
- **Fix:** Apply filter questions more rigorously
- **Example:** "Raise vibration" → "Notice how abundance FEELS"
- **Agent:** Agent 1B needs to filter better, Agent 3 needs to revise

**Problem: Too commanding tone**
- **Fix:** Change to invitational - "If you can... soften" not "Soften."
- **Add:** Permission language - "Or not. Both are fine."
- **Agent:** Agent 3 needs to revise body work

**Problem: Generic meditation voice (could be anyone)**
- **Fix:** This is CRITICAL failure - reread Teaching Voice Reference
- **Check:** Specific story details? Contractions? Both/And? Vulnerable admission?
- **Agent:** Multiple agents - Quality Gate provides specific feedback

**Problem: Isolated short words get weird TTS inflection**
- **Cause:** When a 1-3 word phrase is between two pause markers (e.g., "Just... arrive." or "Now ~~"), TTS generates it as a standalone utterance with forced sentence-level prosody
- **Fix:** Never isolate words shorter than 4 words between pause markers. Keep short words attached to the phrase before them.
- **Bad:** `"You don't have to fix anything. Just... arrive. ~~~"` (splits into "Just" then "arrive.")
- **Good:** `"You don't have to fix anything. Just arrive. ~~~"` (one phrase, one natural pause)
- **Bad:** `"Now... ~~ What's the one thing..."` (isolated "Now")
- **Good:** `"Now, what's the one thing..."` (keep "Now" attached)
- **Rule:** If you need a breath after a short word, use a comma instead of `...` or `~~`. Let punctuation create the micro-pause, not an explicit pause marker.
- **Agent:** Agent 3 needs to revise body work

### Success Metrics

**Pipeline is working when:**
- ✅ Quality Gate passes first attempt
- ✅ Scripts sound unmistakably like Dan (not "any meditation teacher")
- ✅ Meditation content follows proven patterns and feels effective
- ✅ Production time is ~45-60 minutes per script
- ✅ Revisions are minor tweaks, not rewrites
- ✅ Dan would actually say these words
- ✅ No story exceeds 7% usage across the library

### Voice Generation (Post-Pipeline)

**After Quality Gate PASS:**
1. Export FINAL_SCRIPT.md as plain text
2. Remove pause markers for audio: delete `...`, `~~`, `~~~`
3. Keep punctuation (creates natural pauses)
4. Upload to 11 Labs with Dan's cloned voice
5. Generate audio:
   - Opening/Closing: Normal speed
   - Body work: 70% speed (slower)
6. Add background music (optional)
7. Normalize audio levels
8. Export for video creation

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
