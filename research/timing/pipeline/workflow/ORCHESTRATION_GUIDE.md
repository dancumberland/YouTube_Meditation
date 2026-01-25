# Dan-As-Teacher Pipeline: Orchestration Guide

**How to run the 5-agent pipeline to create meditation scripts that sound like Dan teaching.**

---

## Quick Start

```bash
# 1. Choose your meditation parameters
THEME="Manifestation"
DURATION="10min"
GOAL="Abundance"

# 2. Run the 5-agent pipeline (in order)
# Agent 1A: Dan's Teaching Voice Research
# Agent 1B: Meditation Practice Research
# Agent 2: Opening Teacher
# Agent 3: Meditation Guide
# Agent 4: Integration Teacher
# Agent 5: Quality Gate

# 3. Get approved script ready for voice generation
```

**Total time:** 90-120 minutes for first script

---

## Prerequisites

### Files You Need

**Dan's voice data (already in place):**
```
ClientData/BrandVoice/
├── TMM_Podcast_Voice/
│   └── L3_Synthesis/
│       ├── 01_Core_Frameworks.md
│       ├── 02_Core_Stories.md
│       ├── 03_Core_Metaphors.md
│       └── 04_Key_Concepts.md
└── TMM_Voice/
    ├── L1_Samples/blog_posts/ (150+ posts)
    └── L3_Consolidated/
        ├── quotes.json
        ├── stances.json
        ├── stories.json
        └── metaphors.json
```

**Meditation research data:**
```
research/timing/
├── transcripts/ (4 extracted competitor meditations)
└── analysis/TIMING_REPORT.md (timing patterns)
```

**Pipeline files (you're here):**
```
research/timing/pipeline/
├── DAN_TEACHER_PIPELINE.md
├── agents/ (6 prompt files)
├── examples/ (reference outputs)
└── workflow/ (this guide)
```

---

## The Pipeline Flow

```
Parameters (Theme/Duration/Goal)
         ↓
   ┌─────────────────────┐
   │  RESEARCH PHASE     │
   └─────────────────────┘
         ↓
   [Agent 1A: Dan Voice] ──→ Teaching Voice Reference
   [Agent 1B: Practice]  ──→ Meditation Practice Playbook
         ↓
         ↓
   ┌─────────────────────┐
   │  WRITING PHASE      │
   └─────────────────────┘
         ↓
   [Agent 2: Opening]    ──→ 2min opening (uses both references)
   [Agent 3: Body Work]  ──→ 6min meditation (uses both references)
   [Agent 4: Closing]    ──→ 2min integration (uses both references)
         ↓
         ↓
   ┌─────────────────────┐
   │  VALIDATION PHASE   │
   └─────────────────────┘
         ↓
   [Agent 5: Quality Gate] ──→ PASS/FAIL + feedback
         ↓
         ↓
   [If PASS] → Voice Generation (11 Labs)
   [If FAIL] → Revision (back to Agent 2/3/4)
```

---

## Phase 1: Research (Agents 1A + 1B)

### Agent 1A: Dan's Teaching Voice Researcher

**Input:**
- Theme: Manifestation / Sleep / Gratitude
- Duration: 5min / 10min / 20min / 30min
- Goal: Specific outcome (e.g., "Abundance", "Deep Sleep")

**Prompt location:** `agents/01_researcher_prompt.md`

**What it does:**
1. Reads Dan's podcast transcripts (`TMM_Podcast_Voice/L3_Synthesis/`)
2. Reads Dan's blog posts (samples from `TMM_Voice/L1_Samples/blog_posts/`)
3. Extracts Dan's voice consolidation data (`L3_Consolidated/*.json`)
4. Identifies:
   - Opening patterns
   - Story structure (30-45 second stories with specific details)
   - Transition phrases
   - Voice markers (contractions, em-dashes, Both/And, fragments)
   - Integration question patterns

**Output:**
- File: `teaching_voice_reference_[theme]_[duration].md`
- Contains: Dan's actual patterns with real examples to guide other agents

**Time estimate:** 30-45 minutes

**How to run:**
- Copy `agents/01_researcher_prompt.md`
- Provide theme/duration/goal
- Have agent read Dan's content files
- Agent outputs Teaching Voice Reference document

---

### Agent 1B: Meditation Practice Researcher

**Input:**
- Theme: Manifestation / Sleep / Gratitude
- Duration: 5min / 10min / 20min / 30min
- Goal: Specific outcome

**Prompt location:** `agents/01B_meditation_practice_prompt.md`

**What it does:**
1. Analyzes meditation expert content (Dispenza, Stephenson, etc.)
2. Extracts proven meditation techniques:
   - Visualization structures
   - Affirmation patterns
   - Body scan progressions
   - Breath work techniques
   - Theme-specific imagery
3. **Filters through Dan's values:**
   - Evidence-based → keep
   - Woo-woo without grounding → filter out
   - Accessible → keep
   - Gatekeeping → filter out
   - Both/And perspective → integrate
   - Meaning-centered → emphasize
4. Reframes expert content in "Dan-as-practitioner" voice

**Output:**
- File: `meditation_practice_playbook_[theme]_[duration].md`
- Contains: What Dan would teach if he practiced this meditation type

**Time estimate:** 45-60 minutes

**How to run:**
- Copy `agents/01B_meditation_practice_prompt.md`
- Provide theme/duration/goal
- Agent analyzes our extracted transcripts OR researches expert content
- Agent filters through "What would Dan actually teach?"
- Agent outputs Meditation Practice Playbook

---

## Phase 2: Writing (Agents 2, 3, 4)

**All three agents receive:**
1. Teaching Voice Reference (from Agent 1A)
2. Meditation Practice Playbook (from Agent 1B)
3. Theme/Duration/Goal parameters

### Agent 2: Opening Teacher

**Prompt location:** `agents/02_opening_teacher_prompt.md`

**What it writes:** 2-minute opening (120 seconds, ~300 words at 150 WPM)

**Structure:**
1. Welcome + Settle (30s, ~75 words)
2. Story or Observation (60s, ~150 words)
3. Transition to Practice (30s, ~75 words)

**Key requirements:**
- Story is 30-45 seconds with specific details
- Both/And perspective present
- Vulnerable admission ("here's what I'm learning")
- Contractions throughout
- Invitational language ("let's practice together")

**Output:**
- Opening section of meditation script
- Includes pause markers (`...`, `~~`, `~~~`)

**Time estimate:** 20-30 minutes

---

### Agent 3: Meditation Guide

**Prompt location:** `agents/03_meditation_guide_prompt.md`

**What it writes:** 6-minute body work (360 seconds, ~420 words at 70 WPM)

**Structure:**
1. Visualization/Primary Practice (3 min, ~210 words)
2. Affirmations/Deepening (2 min, ~140 words)
3. Integration/Settling (1 min, ~70 words)

**Key requirements:**
- Uses proven meditation structure (from Playbook)
- Maintains Dan's voice at slower pace (contractions, Both/And, invitational)
- Breath cues every 15-20 seconds
- 8-12 affirmations in present tense
- 25-30% silence (pause markers)
- No woo-woo language
- No commanding tone

**Output:**
- Body work section of meditation script
- Heavily marked with `~~` and `~~~` pauses

**Time estimate:** 30-45 minutes

---

### Agent 4: Integration Teacher

**Prompt location:** `agents/04_integration_teacher_prompt.md`

**What it writes:** 2-minute closing (120 seconds, ~300 words at 150 WPM)

**Structure:**
1. Return to Awareness (60s, ~150 words)
2. Integration Question (30s, ~75 words)
3. Call to Action + Close (30s, ~75 words)

**Key requirements:**
- Pacing returns to conversational (~150 WPM)
- Meaning-making integration question
- Both/And framing (can keep OR discard)
- Permission-based
- Gentle CTA (subscribe if helpful)
- Dan's signature sign-off

**Output:**
- Closing section of meditation script
- References what they experienced in body work

**Time estimate:** 15-20 minutes

---

## Phase 3: Validation (Agent 5)

### Agent 5: Quality Gate

**Prompt location:** `agents/05_quality_gate_prompt.md`

**Input:** Complete script (Opening + Body Work + Closing)

**What it validates:**

**Tier 1: Timing (Objective)**
- Total duration within ±60 seconds
- Section WPM targets hit
- Adequate silence percentage
- Breath cues and affirmations counted

**Tier 2: Dan's Voice (Pattern-Based)**
- Opening story specific (30-45s with details)
- Both/And perspective present
- Contractions throughout (35+ total)
- Invitational language (not commanding)
- Sentence variation (burstiness)
- Voice markers (em-dashes, fragments, And/But starters)
- Integration question (meaning-making)
- Fellow practitioner tone (not guru)

**Tier 3: Meditation Effectiveness**
- Theme-appropriate structure
- Affirmations in present tense
- Body awareness throughout
- Grounded language (no woo-woo)
- Accessible (no gatekeeping)
- Integrates to meaning

**Output:**

**If PASS:**
```
APPROVED FOR VOICE GENERATION ✅
Complete script ready for 11 Labs
```

**If FAIL:**
```
REQUIRES REVISION ❌
Specific feedback:
- Agent 2 revisions needed: [details]
- Agent 3 revisions needed: [details]
- Agent 4 revisions needed: [details]
```

**Time estimate:** 20-30 minutes

---

## Iteration Loop

### If Quality Gate Returns FAIL

1. **Read feedback carefully** - Agent 5 provides specific problems and fixes
2. **Route to appropriate agent:**
   - Opening issues → Agent 2
   - Body work issues → Agent 3
   - Closing issues → Agent 4
3. **Provide original references** - Agents still use same Voice Reference and Playbook
4. **Add specific feedback** - "Fix these issues: [from Quality Gate]"
5. **Re-run Quality Gate** - Validate again after revisions

**Expect 1-2 revision rounds for first few scripts**

Once agents learn the patterns, most scripts should pass on first attempt.

---

## Output Files

### After Complete Pipeline Run

```
research/timing/pipeline/output/YYMMDD_[theme]_[duration]_[goal]/
├── 01A_teaching_voice_reference.md (from Agent 1A)
├── 01B_meditation_practice_playbook.md (from Agent 1B)
├── 02_opening_draft.md (from Agent 2)
├── 03_body_work_draft.md (from Agent 3)
├── 04_closing_draft.md (from Agent 4)
├── 05_quality_gate_report.md (from Agent 5)
└── FINAL_SCRIPT.md (complete approved script)
```

### Final Script Format

```markdown
# [Theme] Meditation for [Goal] ([Duration])

**Duration:** ~[X] minutes
**Theme:** [Manifestation/Sleep/Gratitude]
**Goal:** [Specific outcome]
**Voice:** Dan Cumberland (fellow practitioner)

---

## OPENING (2 min, ~300 words)

[Content from Agent 2]

---

## BODY WORK (6 min, ~420 words)

[Content from Agent 3]

---

## CLOSING (2 min, ~300 words)

[Content from Agent 4]

---

## Metrics (from Quality Gate)

- Total duration: [X]m [X]s
- Total words: [X]
- Opening WPM: [X]
- Body work WPM: [X]
- Closing WPM: [X]
- Silence: ~[X]%
- Contractions: [X]
- Both/And moments: [X]
- Voice markers: [counts]
- Quality tiers: PASS/PASS/PASS ✓

**Status:** Approved for voice generation
```

---

## Voice Generation (Post-Pipeline)

### After Quality Gate PASS

**Platform:** 11 Labs
**Voice:** [Dan's cloned voice - to be configured]

**Process:**
1. Export `FINAL_SCRIPT.md` as plain text
2. Remove pause markers for audio:
   - Delete all `...`, `~~`, `~~~`
   - Keep punctuation (periods, commas create natural pauses)
3. Upload to 11 Labs
4. Generate audio at speaking rate:
   - Opening/Closing: Normal speed
   - Body work: 70% speed (slower)
5. Post-production:
   - Add background music (optional)
   - Normalize audio levels
   - Add intro/outro (channel branding)

**Output:** 10-minute meditation audio file ready for YouTube

---

## Tips for Running Pipeline

### First Script (Expect 2-3 Hours)

**Agents are learning:**
- Agent 1A: Learning Dan's patterns
- Agent 1B: Learning meditation filtering
- Agent 2-4: Learning voice + content integration
- Agent 5: Calibrating quality standards

**Iteration is normal:**
- First pass might fail Quality Gate
- Revisions help agents learn
- Document patterns for future scripts

### Tenth Script (Expect 30-45 Minutes)

**Agents have learned:**
- Recognize Dan's voice immediately
- Know meditation patterns
- Understand quality standards
- Most scripts pass first attempt

**Muscle memory builds:**
- Story length calibrated
- Affirmation pacing automatic
- Voice markers intuitive
- Integration questions natural

---

## Troubleshooting

### Problem: Opening Story Too Long

**Symptom:** Story is 90+ seconds (should be 30-45s)

**Fix:**
- Agent 2: Cut to single scene
- Focus on ONE specific moment
- Example: "I was checking email at 11pm Tuesday—again" (not full backstory)

---

### Problem: Body Work Feels Rushed

**Symptom:** 6 minutes feels too fast, not enough pauses

**Fix:**
- Agent 3: Add more `~~~` (3-second pauses)
- Reduce word count (aim for 400 words, not 450)
- More silence = better meditation

---

### Problem: Doesn't Sound Like Dan

**Symptom:** Quality Gate flags generic meditation voice

**Fix:**
- Check contractions (should have 35+ total)
- Add Both/And perspective
- Include vulnerable admission ("I'm learning...")
- Use specific details in story (numbers, places, times)
- Review Teaching Voice Reference for Dan's actual patterns

---

### Problem: Affirmations Sound Woo-Woo

**Symptom:** "Raise your vibration to frequency of abundance"

**Fix:**
- Agent 1B: Filter more rigorously
- Reframe in grounded language: "Notice how abundance FEELS - that calm, open state"
- Use Meditation Practice Playbook filter questions

---

### Problem: Too Commanding

**Symptom:** "You must release. You will feel."

**Fix:**
- Change to invitational: "If you can... soften. You might notice..."
- Add permission: "Or not. Both are fine."
- Use Dan's invitational patterns from Voice Reference

---

## Success Metrics

### You Know It's Working When:

**Tier 1 (Timing):**
- Scripts hit duration targets within 30 seconds
- WPM targets hit without conscious effort
- Silence percentage feels natural

**Tier 2 (Voice):**
- Reader thinks "This sounds like Dan"
- Opening stories are specific and personal
- Both/And perspective flows naturally
- Integration questions invite meaning-making

**Tier 3 (Content):**
- Meditation feels effective (would work if guided)
- Structure follows proven patterns
- Grounded, accessible, permission-based
- Theme-appropriate imagery and techniques

**Overall:**
- Quality Gate passes on first attempt
- Revisions are minor tweaks, not rewrites
- Scripts feel authentic, not formulaic
- Dan would actually say these words

---

## Next Steps

1. **Choose first meditation parameters**
   - Theme: Manifestation
   - Duration: 10 minutes
   - Goal: Abundance

2. **Run Phase 1: Research**
   - Agent 1A: Extract Dan's teaching voice
   - Agent 1B: Create meditation playbook

3. **Run Phase 2: Writing**
   - Agent 2: Write opening
   - Agent 3: Write body work
   - Agent 4: Write closing

4. **Run Phase 3: Validation**
   - Agent 5: Quality Gate
   - Iterate if needed

5. **Generate voice**
   - Export to 11 Labs
   - Publish to YouTube

---

## Questions?

**See also:**
- `DAN_TEACHER_PIPELINE.md` - Architecture overview
- `agents/*.md` - Individual agent prompts
- `examples/` - Reference outputs
- `../SCRIPT_WRITING_GUIDE.md` - Manual writing process (for comparison)

**The goal:** Create meditation scripts that sound like Dan teaching, not generic AI meditation content.

**The method:** 5 specialized agents, each focused on one concern, unified by "How would Dan teach this meditation?"

**The result:** Authentic, effective meditation content at scale.
