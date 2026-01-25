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
