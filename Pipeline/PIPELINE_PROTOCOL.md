# Pipeline Protocol
**The Single Source of Truth for Content Production**

---

## When to Use This Document

**When Dan says any of the following, execute this protocol:**
- "Write an article about X"
- "Create content for X"
- "Run the pipeline for X"
- "Produce an article on X"

**This document supersedes all other pipeline documentation.** If there's a conflict between this document and 00-FLOW.md, agent files, or PUBLICATION_PROTOCOL.md, **this document wins**.

---

## Content Queue

**All content production should draw from the Content Queue.**

### Location
`Pipeline/ContentQueue/CONTENT_QUEUE.tsv`

### Before Starting Any Article

1. Open CONTENT_QUEUE.tsv
2. Find a keyword with `PRODUCTION_STATUS = queued` (sorted by volume)
3. Verify with duplicate checker: `python Operations/Tools/duplicate_checker.py "Keyword" "slug" "keyword"`
4. Update `PRODUCTION_STATUS` to `in_progress` in the TSV
5. Proceed with pipeline

### After Publishing

1. Update `PRODUCTION_STATUS` to `published`
2. Add URL to `PUBLISHED_URL` column
3. Commit changes

### Queue Exhaustion Protocol

**When all `queued` items are published:**

1. Archive current queue: `mv CONTENT_QUEUE.tsv CONTENT_QUEUE_ARCHIVED_YYYYMMDD.tsv`
2. Run fresh keyword research using DataforSEO MCP
3. Run duplicate checker on all new keywords
4. Create new CONTENT_QUEUE.tsv with results
5. Update QUEUE_README.md with new summary

**Do not produce content without a queue.** Fresh keyword research ensures we target valuable, uncovered topics.

### Special: Enneagram Pillar

The enneagram topic cluster is marked `NEEDS_RESEARCH` in the queue. Before producing any enneagram content:
1. Run keyword research using DataforSEO MCP for enneagram topics
2. Run duplicate checker on results
3. Update queue entries with actual volume/difficulty data
4. Change status from `NEEDS_RESEARCH` to `OK` or `BLOCK`

See `Pipeline/ContentQueue/QUEUE_README.md` for full queue documentation.

---

## Requirement Levels

| Level | Symbol | Meaning | What Happens If Violated |
|-------|--------|---------|--------------------------|
| **BLOCKING** | ⛔ | Cannot proceed until resolved | Pipeline halts, escalate to Dan |
| **REQUIRED** | ✅ | Must be completed, no exceptions | Fix before moving forward |
| **RECOMMENDED** | 💡 | Best practice, skip with justification | Document why skipped |

---

## The Full Pipeline Sequence

```
PRE-FLIGHT → RESEARCH → DRAFT → VERIFY → APPROVE → IMAGE → VALIDATE → PUBLISH → TRACK
    ↓           ↓          ↓        ↓         ↓        ↓         ↓          ↓        ↓
 Inputs    Agents 1-2   Agent 3  Agents 4-7  HITL   Agent 9   Script    WordPress  Script
```

**Every article runs through ALL steps. No skipping. No merging agents.**

---

## Phase 1: Pre-Flight

**Purpose:** Gather all inputs before starting. Missing inputs = blocked pipeline.

### ⛔ BLOCKING: Duplicate Check (MUST RUN FIRST)

**Before creating ANY article, run the duplicate checker:**

```bash
python Operations/Tools/duplicate_checker.py "Article Title" "proposed-slug" "primary keyword"
```

| Result | Action |
|--------|--------|
| `BLOCK` | ⛔ DO NOT PROCEED - article already exists or is too similar |
| `WARN` | Review existing content - may need to UPDATE instead of CREATE |
| `OK` | Safe to proceed with new article |

**Why this matters:** Creating duplicate content cannibalizes existing SEO rankings. An existing article with 5,000 clicks will lose traffic if we publish a competing article on the same topic.

**If duplicate found:**
1. Check GSC for existing article traffic
2. Decide: UPDATE existing article OR abandon new article
3. Document decision in manifest.json

### ⛔ BLOCKING Inputs (Cannot Start Without)

| Input | Description | Where to Get It |
|-------|-------------|-----------------|
| Duplicate Check | Must return OK or WARN with approval | `duplicate_checker.py` |
| Primary Keyword | Main SEO target | Dan or keyword research |
| Target Audience | Career Transitioners, Purpose Seekers, etc. | Dan |
| Content Type | Thought Leadership, Guide, etc. | Dan |
| Topic Hub | Which hub this belongs to | Keyword strategy |

### ✅ REQUIRED Inputs (Gather Before Agent 2)

| Input | Description |
|-------|-------------|
| Secondary Keywords | 2-5 supporting keywords |
| Word Count Target | Based on content type |
| Internal Link Targets | 4+ existing pages to link to |
| Reference URLs | 2-5 examples of good content to emulate |

### Pre-Flight Checklist

Before starting Agent 1, verify:
- [ ] **Duplicate check passed** (OK or approved WARN)
- [ ] Primary keyword confirmed
- [ ] Target audience defined
- [ ] Article folder created: `Pipeline/ContentQueue/IN_PROGRESS/{slug}/`
- [ ] manifest.json created from template

---

## Phase 2: Content Creation (Agents 1-3)

### Agent 1: Research
**Output:** `01_research_{slug}.md`

✅ REQUIRED deliverables:
- Entity map (tools, concepts, actors)
- 3+ verified sources with URLs
- Question inventory

### Agent 2: Brief
**Output:** `02_brief_{slug}.md`

✅ REQUIRED deliverables:
- Article structure (H1/H2/H3)
- Answer-first opening spec
- Internal link placement plan (4+ links)

### Agent 3: Draft
**Output:** `03_draft_{slug}.md`

✅ REQUIRED deliverables:
- Complete article text
- All citations in correct format (see Citation Format below)
- Internal links placed
- FAQ section included

---

## ⛔ Citation Format (BLOCKING)

**Every external claim MUST be hyperlinked. No exceptions.**

### Correct Formats

**Statistics:**
```markdown
[70%](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) of people report...
```

**Organization claims:**
```markdown
According to [Gallup's 2024 Survey](https://www.gallup.com/workplace/specific-report), employees...
```

**Research findings:**
```markdown
[Research from Harvard](https://hbr.org/2024/05/specific-article) shows that...
```

### Forbidden Patterns (⛔ BLOCKING)

These patterns will FAIL validation and block publication:

| Pattern | Problem | Fix |
|---------|---------|-----|
| `70% of people...` | Statistic without link | Add hyperlink to source |
| `According to Gallup...` | Org name without link | Add hyperlink to specific report |
| `[Gallup](https://gallup.com)` | Homepage-only URL | Find specific report URL |
| `[Source](https://www.hbr.org)` | Homepage-only URL | Find specific article URL |

### Homepage URL Blocklist

These domains MUST have a path beyond the homepage:

```
gallup.com → needs /workplace/... or /analytics/...
hbr.org → needs /YYYY/MM/...
psychologytoday.com → needs /blog/... or /articles/...
apa.org → needs /topics/... or /pubs/...
who.int → needs /news/... or /publications/...
nih.gov → needs specific article path
```

---

## Phase 3: Verification (Agents 4-8)

### Agent 4: Factual Verification
**Output:** `04_verification_{slug}.md`

⛔ BLOCKING checks:
- [ ] All external links are accessible (not 404)
- [ ] All statistics have hyperlinked sources
- [ ] All "According to X" have hyperlinked sources
- [ ] No homepage-only URLs (see blocklist above)

### Agent 5: Technical Review
**Output:** `05_technical_{slug}.md`

✅ REQUIRED: HITL approval checkpoint
- Dan must approve before Agents 6-7

### Agents 6-7: Brand Voice & Engagement
**Output:** `06_brandvoice_{slug}.md`, `07_engagement_{slug}.md`

Run in parallel after Agent 5 approval.

### Agent 8: Finalization
**Output:** `08_final_{slug}.md`

✅ REQUIRED deliverables:
- Meta description (150-160 chars)
- SEO title (≤60 chars)
- AIO score ≥18/30
- All merge conflicts resolved

---

## Phase 4: Image Generation (Agent 9)

**⛔ BLOCKING: No article publishes without a featured image.**

### When to Generate

Generate the image AFTER Agent 8 is complete, BEFORE publication.

### How to Generate

Use the Ideogram API via Agent 9 or the batch generation script:
```bash
cd Operations/Tools
python batch_generate_images.py "Article Title Here"
```

### ⛔ BLOCKING Checks

Before proceeding to publication:
- [ ] Image file exists (PNG)
- [ ] manifest.json updated with image path
- [ ] Image follows Harriet Drewe paper cutout style

### If Image Generation Fails

1. Retry with different prompt phrasing
2. If still failing after 3 retries: STOP and escalate to Dan
3. **NEVER publish without image** - no exceptions

---

## Phase 5: Pre-Publish Validation

**Run the validator script before ANY publication attempt.**

```bash
python Operations/Tools/pre_publish_validator.py Pipeline/ContentQueue/IN_PROGRESS/{slug}/
```

### ⛔ BLOCKING - Validator Must Pass

The script checks:
1. **Image exists** - featured image file is present and accessible
2. **Citations valid** - all external links have specific URLs (not homepage)
3. **No broken patterns** - no unlinked "According to X" or bare statistics
4. **Required metadata** - meta description, SEO title all present

### Validator Output

```
✅ PASS - Ready to publish
   Image: Pipeline/ContentQueue/IN_PROGRESS/slug/09_image_slug.png
   Citations: 12 verified, 0 blocked patterns

⛔ FAIL - Cannot publish
   Missing: Featured image
   Blocked: 3 homepage-only URLs found
```

**If validator fails: FIX the issues, then re-run validator.**

---

## Phase 6: Publication

Only proceed after validator returns ✅ PASS.

### Publication Steps

1. **Convert Markdown to HTML**
   ```bash
   CONTENT=$(sed -n '13,$p' 03_draft_*.md | pandoc -f markdown -t html)
   ```

2. **Upload Image**
   - Upload PNG to WordPress Media Library
   - Capture media_id

3. **Create Post**
   - Include: title, HTML content, featured_media, category
   - Status: publish
   - **SAVE THE RETURNED POST ID** - you need it for step 6

4. **Set SEO Fields**
   - RankMath: title, description, focus keyword

5. **Inject Schema**
   - Article schema (always)
   - FAQ schema (if FAQ section exists)
   - BreadcrumbList schema

6. **⛔ BLOCKING: Record Publication**
   ```bash
   python Operations/Tools/record_publication.py <slug> <wordpress_post_id>
   ```

   This script:
   - Updates manifest.json with publication details
   - Moves folder from IN_PROGRESS to COMPLETED
   - Logs publication timestamp

   **⛔ This step is BLOCKING. If you skip it, tracking becomes out of sync.**

---

## Quick Reference: Checkpoints

| Phase | Checkpoint | Type | Pass Criteria |
|-------|------------|------|---------------|
| Pre-Flight | **Duplicate check** | ⛔ BLOCKING | `duplicate_checker.py` returns OK or approved WARN |
| Pre-Flight | Inputs gathered | ⛔ BLOCKING | All required inputs present |
| Agent 3 | Citation format | ⛔ BLOCKING | All claims hyperlinked with specific URLs |
| Agent 4 | Citation validation | ⛔ BLOCKING | No homepage URLs, no bare statistics |
| Agent 5 | HITL approval | ⛔ BLOCKING | Dan approves technical accuracy |
| Agent 8 | AIO score | ✅ REQUIRED | Score ≥18/30 |
| Agent 9 | Image generation | ⛔ BLOCKING | Image exists |
| Pre-Publish | Validation script | ⛔ BLOCKING | pre_publish_validator.py returns PASS |
| Post-Publish | Record publication | ⛔ BLOCKING | record_publication.py run with post_id |

---

## Agent Execution Rules

⛔ BLOCKING: Agents run ONE AT A TIME, IN SEQUENCE.

DO NOT:
- ❌ Merge multiple agents into one step
- ❌ Skip agents because content "seems ready"
- ❌ Run agents in parallel (except Agents 6 & 7 which are designed for parallel)
- ❌ Abbreviate agent outputs to save time

DO:
- ✅ Run each agent fully before the next
- ✅ Produce complete output for each agent
- ✅ Wait for HITL checkpoints where specified
- ✅ Document handoffs between agents

---

## Troubleshooting

### "I can't find a specific URL for this statistic"

1. Search for the original research report (not news articles citing it)
2. Check Wayback Machine if original is gone
3. If truly unfindable: **remove the claim** - don't use it without a source
4. Never use homepage URL as fallback

### "Image generation keeps failing"

1. Check the error message from the image generation tool
2. Retry with different prompt phrasing
3. If 3 retries fail: escalate to Dan
4. **Never skip image** - wait for resolution

### "Agent returned low AIO score"

1. Check which elements scored low
2. Return to Agent 3 for revisions
3. Common fixes: add more quotable statements, improve answer-first structure
4. Re-run Agents 4-8 after revisions

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-01-10 | Initial unified protocol with hard blockers |
| 1.1 | 2026-01-10 | Added Content Queue section, queue exhaustion protocol, enneagram pillar |
