# Dan-As-Teacher Pipeline: Orchestration Guide

**How to run the pipeline to create meditation scripts that sound like Dan teaching.**

---

## Quick Start

```
1. Choose parameters: THEME / DURATION / GOAL
2. Select story from database (instant)
3. Check playbook cache (instant or run Agent 1B)
4. Run writing agents: 2 + 3 + 4 (parallel)
5. Run validation: Agent 5 (Quality Gate)
6. If PASS → log story usage → voice generation
7. If FAIL → revise → re-validate
```

**Per-script time:** ~45-60 minutes (after first script per theme)

---

## Pipeline Flow

```
Parameters (Theme/Duration/Goal)
         ↓
   ┌─────────────────────────┐
   │  STORY SELECTION        │  (instant - database query)
   └─────────────────────────┘
   Query data/stories.json → pick story under 7% cap
         ↓
   ┌─────────────────────────┐
   │  PLAYBOOK CHECK         │  (instant if cached)
   └─────────────────────────┘
   Check playbooks/{theme}.md → use cached OR run Agent 1B
         ↓
   ┌─────────────────────────┐
   │  WRITING PHASE          │  (parallel, ~30-45 min)
   └─────────────────────────┘
   [Agent 2: Opening]     ──→ ~45-90s opening (story frame)
   [Agent 3: Body Work]   ──→ main meditation content
   [Agent 4: Closing]     ──→ integration + close
         ↓
   ┌─────────────────────────┐
   │  VALIDATION             │  (~20-30 min)
   └─────────────────────────┘
   [Agent 5: Quality Gate] ──→ PASS/FAIL + feedback
         ↓
   ┌─────────────────────────┐
   │  POST-PIPELINE          │  (instant)
   └─────────────────────────┘
   Log story to data/story_usage_log.json
   Update usage_count in data/stories.json
   Assemble FINAL_SCRIPT.md
         ↓
   [If PASS] → Voice Generation (11 Labs)
   [If FAIL] → Revision (back to Agent 2/3/4)
```

---

## Step 1: Story Selection

### How to Select

Query `data/stories.json`:

1. Filter stories where theme matches (check `themes` and `best_for` arrays)
2. Filter OUT stories at or above 7% cap:
   - `max_allowed = floor(max(planned_total, meditations_produced) * 0.07)`
   - If `usage_count >= max_allowed`, story is unavailable
3. From available stories, prefer **lowest usage_count**
4. Consider `tier` -- Tier 1 stories are strongest but will hit cap fastest
5. Check `avoid_for` -- some stories don't fit certain themes

### Output to Agents

Pass to Agent 2:
```
Assigned Story:
- id: "2022-burnout-looking-up"
- name: "The 2022 Burnout Wake-Up Call"
- key_beat: "Looked up from desk, couldn't recognize the terrain"
- specific_details: ["beginning of 2022", "at my desk", "grandmother passed"]
- usage_count: 1 (max_allowed: 14)
```

Pass to Agent 5 (for validation):
```
Story assignment:
- story_id: "2022-burnout-looking-up"
- usage_count: 1
- max_allowed: 14
```

---

## Step 2: Playbook Check

### Check Cache

```
research/timing/pipeline/playbooks/
├── manifestation.md    ← exists? use it
├── sleep.md            ← exists? use it
└── gratitude.md        ← exists? use it
```

**If cached playbook exists:** Skip Agent 1B. Use the cached file.

**If no cache:** Run Agent 1B (`agents/01B_meditation_practice_prompt.md`).
- Agent 1B output saves to `playbooks/{theme}.md`
- This runs once per theme, then reused for all scripts in that theme

### When to Regenerate a Playbook

- New meditation research sources added
- Theme needs a fundamentally different approach
- Playbook is more than 6 months old and research has evolved

---

## Step 3: Writing Phase (Agents 2, 3, 4)

**Run all three in parallel.** They share inputs but work independently.

### All Three Agents Receive

1. **Theme + Duration + Goal**
2. **Meditation Practice Playbook** (from cache)
3. Agent 2 also receives: **Assigned Story** (from Step 1)

### Agent 2: Opening Teacher

**Prompt:** `agents/02_opening_teacher_prompt.md`

**Writes:** Quick opening that frames the meditation

| Duration | Opening Length | Story Sentences |
|----------|--------------|-----------------|
| 5 min | ~45s, ~100-120 words | 3-5 |
| 10 min | ~60s, ~130-160 words | 5-7 |
| 20 min | ~75s, ~160-190 words | 5-9 |
| 30+ min | ~90s, ~190-230 words | 5-9 |

**Key change from v1:** Opening is SHORT. Story frames, doesn't teach. No lesson wrapper.

### Agent 3: Meditation Guide

**Prompt:** `agents/03_meditation_guide_prompt.md`

**Writes:** Main meditation body work

| Duration | Body Length | Words (at 70 WPM) |
|----------|-----------|-------------------|
| 5 min | ~3:30 | ~170-220 |
| 10 min | ~8:00 | ~390-450 |
| 20 min | ~18:00 | ~800-900 |
| 30 min | ~28:00 | ~1200-1400 |

### Agent 4: Integration Teacher

**Prompt:** `agents/04_integration_teacher_prompt.md`

**Writes:** Closing with integration question and sign-off

| Duration | Closing Length | Words |
|----------|--------------|-------|
| 5 min | ~45s | ~100-140 |
| 10 min | ~60s | ~130-160 |
| 20 min | ~75s | ~160-190 |
| 30+ min | ~90s | ~190-230 |

---

## Step 4: Validation (Agent 5)

**Prompt:** `agents/05_quality_gate_prompt.md`

**Input:** Complete script + story assignment + playbook

**Validates 3 tiers:**

| Tier | What | Pass Criteria |
|------|------|--------------|
| Tier 1: Timing | Duration, WPM, silence %, story cap | All metrics in range, story under 7% cap |
| Tier 2: Voice | 8 Dan voice markers | 8/8 PASS (or 6-7 CONDITIONAL) |
| Tier 3: Effectiveness | Theme-specific meditation structure | All requirements met |

**New in v2:** Tier 1 includes story cap validation and adjusted opening timing targets.

### If FAIL

1. Read Agent 5's specific feedback
2. Route to appropriate agent (2, 3, or 4)
3. Provide the feedback as revision instructions
4. Re-run Quality Gate after revisions

### If PASS

Proceed to Step 5.

---

## Step 5: Post-Pipeline

### Log Story Usage

After Quality Gate PASS, update the story tracking:

**1. Add entry to `data/story_usage_log.json`:**
```json
{
  "script_id": "YYMMDD_theme_duration_goal",
  "date": "YYYY-MM-DD",
  "theme": "manifestation",
  "duration": "5min",
  "goal": "today's win",
  "story_id": "2022-burnout-looking-up",
  "story_sentences": 4,
  "quality_gate": "PASS"
}
```

**2. Increment `usage_count` in `data/stories.json`** for the used story.

**3. Increment `meditations_produced`** in `data/story_usage_log.json`.

### Assemble Final Script

Combine Agent 2 + 3 + 4 outputs into `FINAL_SCRIPT.md`.

Save to:
- `research/timing/pipeline/output/YYMMDD_theme_duration_goal/FINAL_SCRIPT.md`
- `scripts/drafts/YYMMDD_theme_duration_goal.md`

---

## Output Files

### After Complete Pipeline Run

```
research/timing/pipeline/output/YYMMDD_[theme]_[duration]_[goal]/
├── 02_opening_draft.md          (from Agent 2)
├── 03_body_work_draft.md        (from Agent 3)
├── 04_closing_draft.md          (from Agent 4)
├── 05_quality_gate_report.md    (from Agent 5)
└── FINAL_SCRIPT.md              (assembled)
```

Note: No 01A output (Agent 1A deprecated). 01B output lives in `playbooks/{theme}.md` (cached).

---

## What Changed from v1

| Aspect | v1 (Old) | v2 (Current) |
|--------|----------|-------------|
| Agent 1A | 30-45 min voice research per script | Deprecated -- replaced by story database |
| Agent 1B | 45-60 min research per script | Cached per theme -- run once, reuse |
| Story selection | Agent 1A recommends, Agent 2 picks | Orchestrator queries database, assigns story |
| Story tracking | None | `data/stories.json` + `data/story_usage_log.json` |
| Story cap | None | 7% max (dynamic with library growth) |
| Opening length | 2 minutes (~300 words) | 45-90s (~100-230 words, scales with duration) |
| Opening tone | Lesson -- "here's what I'm learning" | Frame -- quick story, then into it |
| Per-script time | 2-3 hours | ~45-60 minutes (repeat themes) |
| Token usage | High (research every time) | Low (cached playbooks, no voice research) |

---

## Troubleshooting

### Problem: No Stories Available for Theme

All stories matching the theme are at 7% cap.

**Fix:** Either:
1. Increase `planned_total` in `data/stories.json` config (if you plan to make more)
2. Add new stories to the database (from Dan's content or new podcast episodes)
3. Create "observation" openings that don't use a cataloged story

### Problem: Opening Still Feels Like a Lesson

Agent 2 wraps the story in "here's what I'm learning."

**Fix:** Rerun Agent 2 with explicit instruction: "Story frames. No lesson wrapper. 3-9 sentences for the story, then 'let's try this.'"

### Problem: Body Work Doesn't Match Theme

Agent 3 wrote generic meditation instead of theme-specific.

**Fix:** Check that the Playbook was provided. If using cached playbook, verify it covers the specific goal.

### Problem: Quality Gate Too Strict/Lenient

**Fix:** Adjust Tier 1 metrics in `agents/05_quality_gate_prompt.md`. The timing targets are guidelines, not laws -- ±15 seconds on opening is fine.

---

## Voice Generation (Post-Pipeline)

After Quality Gate PASS:

1. Export `FINAL_SCRIPT.md` as plain text
2. Remove pause markers: delete `...`, `~~`, `~~~`
3. Keep punctuation (creates natural pauses)
4. Upload to 11 Labs
5. Generate audio:
   - Opening/Closing: Normal speed
   - Body work: ~70% speed (slower)
6. Add background music (optional)
7. Normalize audio levels
8. Export for video creation

---

## Files Reference

| File | Purpose |
|------|---------|
| `data/stories.json` | Story catalog + 7% cap config |
| `data/story_usage_log.json` | Which stories used in which scripts |
| `research/timing/pipeline/playbooks/*.md` | Cached practice playbooks per theme |
| `agents/02_opening_teacher_prompt.md` | Opening writer (short frame) |
| `agents/03_meditation_guide_prompt.md` | Body work writer |
| `agents/04_integration_teacher_prompt.md` | Closing writer |
| `agents/05_quality_gate_prompt.md` | 3-tier validation |
| `agents/01_researcher_prompt.md` | DEPRECATED -- replaced by story database |
| `agents/01B_meditation_practice_prompt.md` | Playbook generator (run once per theme) |
