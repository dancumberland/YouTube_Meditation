# AI Content Production Flow
**Version 4.6 - January 2026**

---

## Overview

This document defines the 9-agent pipeline for producing high-quality content at scale, with an optional **Phase 0: Deep Research** for articles making contestable claims. The process is designed to maintain technical accuracy and brand voice consistency while enabling batch production.

**Dual Optimization Strategy:**
- **Traditional SEO**: Keyword optimization for search engine rankings
- **AI Search Optimization (AIO)**: Entity-based optimization for AI-powered search (Perplexity, Google AI Overviews, ChatGPT with search)

**Critical Research Insights (December 2025):**
Based on synthesis of 200+ sources across 6 deep research reports:
- **70% of AI citations come from third-party sources** (Reddit, YouTube, Wikipedia)—not brand websites
- **Brand mentions correlate 3x stronger** (0.664 vs 0.218) with AI visibility than backlinks
- **Answer-first architecture is critical**: AI prefers upfront answers in first 2-3 sentences
- **32% of AI citations are listicles/comparisons**—a format we must include
- **Schema markup increases citation probability by 36%**
- **Content freshness matters**: 3.5x more citations for recently updated content
- **Only 11% overlap** between AI citations and Google top 10 rankings

**Core Methodology:**
Based on deep research principles: SCOPE → PLAN → RETRIEVE → TRIANGULATE → CRITIQUE → SYNTHESIZE → PACKAGE

**Phased Rollout:**
1. **Proof Phase**: Run 5 articles through the full pipeline to validate the process
2. **Scale Phase**: Once validated, run batches of 10-20 articles

---

## INPUTS

Each article requires the following inputs before entering the pipeline:

| Input | Description | Required |
|-------|-------------|----------|
| **Primary Keyword** | Main SEO target keyword | Yes |
| **Secondary Keywords** | Supporting keywords (2-5) | Yes |
| **Target Audience** | One of: [Define per client - e.g., Segment A, Segment B, Segment C] | Yes |
| **Content Type** | One of: Thought Leadership, Practical Guide, Case Study, Definition/Explainer, News Commentary | Yes |
| **Content Format** | One of: Pillar Guide, Comparison/Listicle, Step-by-Step, Definition + Context, FAQ Resource, Video + Transcript | Yes |
| **WordPress Category** | One of: [Define per client - map to WordPress category IDs] | Yes |
| **Word Count Target** | Range based on content type (see Brand Voice Guide) | Yes |
| **Brand Voice Reference** | Link to Brand_Voice_Quick_Reference.md | Yes |
| **Voice Enrichment CORE** | Path to client's essential voice elements (if using Voice Enrichment) | Optional |
| **Reference URLs** | Examples of good content to emulate (2-5) | Yes |
| **Competitor URLs** | Competitor content on same topic for analysis | Optional |
| **Internal Linking Targets** | Existing site content/service pages to link to (3-5) | Yes |
| **SEO Data** | Search volume, difficulty, related queries | Yes |

**Content Format Selection Guide** (based on research showing 32% of AI citations are listicles/comparisons):
- **Pillar Guide**: Comprehensive topic coverage with answer-first opening
- **Comparison/Listicle**: "X vs Y" or "Top N" format—high AI citation potential
- **Step-by-Step**: Numbered procedural content for instructional topics
- **Definition + Context**: Educational "What is X" format with clear definitions
- **FAQ Resource**: Natural Q&A format matching AI extraction patterns
- **Video + Transcript**: YouTube content with full transcript for AI indexing

**WordPress Category Guide:**

Configure per client. Example structure:

| Category | WordPress ID | Use For |
|----------|--------------|---------|
| **[Category 1]** | [ID] | [Description] |
| **[Category 2]** | [ID] | [Description] |
| **[Category 3]** | [ID] | [Description] |
| **[Category 4]** | [ID] | [Description] |

---

## FILE NAMING CONVENTION

All pipeline output files MUST include the article slug for easy identification:

| Agent | Output File Format | Example |
|-------|-------------------|---------|
| Phase 0 | `00_deep_research_{slug}.md` | `00_deep_research_topic-name.md` |
| Agent 1 | `01_research_{slug}.md` | `01_research_topic-name.md` |
| Agent 2 | `02_brief_{slug}.md` | `02_brief_topic-name.md` |
| Agent 3 | `03_draft_{slug}.md` | `03_draft_topic-name.md` |
| Agent 4 | `04_verification_{slug}.md` | `04_verification_topic-name.md` |
| Agent 5 | `05_technical_{slug}.md` | `05_technical_topic-name.md` |
| Agent 6 | `06_brandvoice_{slug}.md` | `06_brandvoice_topic-name.md` |
| Agent 7 | `07_engagement_{slug}.md` | `07_engagement_topic-name.md` |
| Agent 8 | `08_final_{slug}.md` | `08_final_topic-name.md` |
| Agent 9 | `09_image_{slug}.png` | `09_image_topic-name.png` |

**Article Slug Rules:**
- Lowercase letters only
- Hyphens between words (no spaces or underscores)
- Derived from primary keyword or working title
- Matches the article folder name

**Directory Structure:**
```
Pipeline/ContentQueue/IN_PROGRESS/{slug}/
├── 00_deep_research_{slug}.md  ← (Optional: only when Phase 0 triggered)
├── 01_research_{slug}.md
├── 02_brief_{slug}.md
├── 03_draft_{slug}.md
├── 04_verification_{slug}.md
├── 05_technical_{slug}.md
├── 06_brandvoice_{slug}.md
├── 07_engagement_{slug}.md
├── 08_final_{slug}.md
├── 09_image_{slug}.png
└── manifest.json
```

---

## PROCESS

### Phase 0: Deep Research (Optional Pre-Pipeline Step)

**Purpose:** Hypothesis-driven investigation for articles making contestable claims. Uses the `deep-research-v2` skill to test competing hypotheses rather than just collecting facts.

**When This Phase Triggers:**

Deep research is required when the content makes claims that could be challenged. The Pre-Flight Checklist includes five trigger questions:

| Trigger Question | If Yes → Implication |
|------------------|----------------------|
| Does the article make a **quantitative claim**? (e.g., "70% of workers are disengaged") | Claim needs verification with primary sources |
| Does the article assert a **best practice** as fact? (e.g., "The right way to find your calling is X") | Need to map competing approaches |
| Are there **multiple valid frameworks** with no clear winner? (e.g., passion vs skill debate) | Need to evaluate alternatives systematically |
| Will we cite **research or statistics** from secondary sources? | Need to trace to primary sources |
| Does the angle **contradict conventional wisdom**? (e.g., "Don't follow your passion") | Need to gather counter-evidence |

**Decision Matrix:**

| Triggers Flagged | Decision |
|------------------|----------|
| **0** | Proceed directly to Agent 1 |
| **1-2** | Note specific claims for Agent 4 (Factcheck) to scrutinize heavily |
| **3+** | **Run Phase 0 before Agent 1** |

**Phase 0 Methodology:**

When triggered, invoke the `deep-research-v2` skill which follows:

```
SCOPE → HYPOTHESIZE → SEARCH → VERIFY → ANALYZE → DELIVER
```

Key differences from standard research:
- **Hypothesis-driven**: Generate 3-5 competing hypotheses about the contested claim
- **Seeks disconfirmation**: Prioritizes evidence that would REFUTE hypotheses
- **Source independence**: Verifies sources aren't citing each other (echo chamber detection)
- **Confidence assessment**: Explicit confidence levels on conclusions

**Tasks:**
1. Define the contested claim or framework question precisely
2. Generate 3-5 competing hypotheses about the answer
3. Deploy parallel searches testing each hypothesis
4. Apply Five Pillars of Verification (Provenance, Source, Date, Location, Motivation)
5. Build evidence matrix comparing hypotheses
6. Eliminate hypotheses with contradicting evidence
7. Document confidence levels and remaining uncertainties

**Output:** `00_deep_research_{slug}.md` containing:
- Executive summary with confidence level
- Hypotheses tested and their verdicts (Supported/Refuted/Inconclusive)
- Evidence matrix showing what supports/refutes each hypothesis
- Verified claims with confidence levels (High/Medium/Low)
- Assumptions that were challenged or changed
- Remaining uncertainties
- Source bibliography with credibility assessments

**Handoff to Agent 1:**

When Phase 0 completes, Agent 1 receives:
- Verified claims to use as foundational facts
- Confidence levels to inform citation density
- Remaining uncertainties to flag for HITL review
- Source bibliography (pre-verified, ready for use)

Agent 1 should NOT re-research claims that Phase 0 has already verified. Instead, Agent 1 focuses on:
- Topic expansion (entities, related questions, fan-out)
- Competitor analysis
- Third-party source landscape
- AIO optimization elements

---

### Agent 1: Research & Source Discovery

**Purpose:** Deep research following 7-phase methodology to gather verified, citable information and establish entity foundations for AI search optimization.

**Methodology:** SCOPE → PLAN → RETRIEVE → TRIANGULATE → CRITIQUE → SYNTHESIZE → PACKAGE

**Query Fan-Out Awareness:** AI systems generate dozens of sub-queries from a single user question (23 words avg vs 4-5 human). Research must address topic clusters, not just single keywords.

**Tasks:**
- **Scope Definition**: Define topic boundaries, identify target entities, map question inventory
- **Entity Mapping**: Identify relevant entities for the client's industry/domain
- **Question Inventory**: Compile primary questions (searcher intent), secondary questions (depth), expert questions (differentiation)
- **Query Fan-Out Analysis**: Identify related sub-queries AI might generate
- **Multi-Pass Retrieval**: Gather sources with confidence scoring (High/Medium/Low/Uncertain)
- **Source Triangulation**: Cross-verify facts across multiple authoritative sources
- **Third-Party Source Mapping**: Identify where topic is discussed on Reddit, YouTube, Wikipedia, Quora (70% of AI citations come from third-party sources)
- **Competitor Analysis**: Analyze gaps and opportunities in existing content
- **Gap Identification**: Document areas needing SME review

**Output:** Research brief containing:
- Topic scope and boundaries
- Entity map (relevant entity categories for domain)
- Question inventory with search intent mapping
- Query fan-out sub-topics list
- Third-party source landscape (Reddit threads, YouTube videos, Wikipedia pages)
- Verified sources with confidence scores
- Industry documentation and references
- Competitor analysis summary
- Recommended unique angle/hook
- Research gaps and flags

---

### Agent 2: Content Strategy & Brief

**Purpose:** Create a detailed writing blueprint integrating SEO, AIO, brand voice, structure, and proprietary content suggestions.

**Answer-First Architecture:** AI prefers upfront answers in first 2-3 sentences. Every section must lead with its core answer before elaboration.

**Proprietary Content Matching:** Agent 2 scans the topic against the Proprietary Content Index to suggest relevant case studies, stories, frameworks, and testimonials. Suggestions are rated STRONG FIT, MODERATE FIT, or SKIP.

**Voice Enrichment Query (if configured):** Agent 2 loads voice enrichment data for topic-relevant stances, stories, frameworks, and metaphors. This ensures content reflects authentic perspective.

**Tasks:**
- Select article structure based on content format (Pillar Guide, Comparison/Listicle, Step-by-Step, etc.)
- Plan SEO keyword integration (H1, H2s, first paragraph, body)
- **Match topic against Proprietary Content Index** for humanization opportunities
- **Plan Answer-First Structure:**
  - Opening paragraph: Direct answer to primary question in sentences 1-2
  - Each H2 section: Lead with answer, then support
  - No throat-clearing or introductory fluff
- **Plan AIO elements:**
  - Entity integration plan (where entities appear, how they're defined)
  - Question-answer structure (map questions to sections)
  - FAQ section planning (3-5 extractable Q&As)
  - Citation density targets by section
  - Quotable statements plan (concise, citable phrases per section)
- **Plan Content Structure for AI Extraction:**
  - Paragraph length limits (<150 words each)
  - Visual breaks (no walls of text >3 consecutive paragraphs)
  - Bulleted/numbered lists placement
  - Comparison tables where applicable
- Define audience-specific language and tone
- Plan internal linking placement
- Outline section-by-section content plan

**Output:** Writing brief containing:
- Article structure with H1/H2/H3 hierarchy
- Answer-first opening specification (exact structure for first 2-3 sentences)
- SEO keyword placement map
- **AIO plan:**
  - Entity integration table
  - Question-answer mapping
  - Quotable statements targets (1-2 per section)
  - FAQ section specifications
  - Citation density targets
  - Schema markup plan
- **Proprietary Content Suggestions:**
  - Recommendation level (STRONG FIT / MODERATE FIT / SKIP)
  - Suggested stories, quotes, or frameworks with placement recommendations
  - Agent 3 decides whether to use—not every article needs proprietary content
- **Voice Enrichment Elements (if configured):**
  - Core voice elements relevant to topic
  - Topic-specific stances, stories, metaphors
  - Voice integration notes for Agent 3
- Paragraph structure requirements (max 3-4 sentences, 100-150 words)
- Section-by-section outline with key points
- Source assignments per section
- Internal link placement plan
- Tone/voice notes for target audience

---

### Agent 3: Draft Creation

**Purpose:** Write the full article following the brief, brand voice guidelines, AIO structure, and proprietary content decisions.

**Structural Requirements for AI Extraction:**
- Paragraphs: Max 3-4 sentences (100-150 words each)
- No walls of text: Visual break every 3 paragraphs maximum
- Lists: Use bullets for unordered, numbers for sequential steps
- Tables: Include comparison tables for "vs" content

**Proprietary Content Decision:** Agent 3 receives suggestions from Agent 2 and decides whether to use them. Natural fit is the priority—one well-placed story beats multiple forced references. SKIP is a valid outcome.

**Voice Enrichment Integration (if configured):** Agent 3 uses Voice Enrichment Elements from Agent 2's brief to write authentically—reflecting stances, using metaphors, incorporating signature phrases where natural.

**Tasks:**
- Write complete draft following the brief structure
- Apply brand voice characteristics (see Brand Voice Guide)
- **Integrate Voice Enrichment elements** (if using voice enrichment system)
- **Decide on proprietary content usage** (use, partially use, or skip based on natural fit)
- **Implement Answer-First Architecture:**
  - Opening: Direct answer in sentences 1-2, context in sentences 3-4
  - Each H2: Lead with core answer before elaboration
  - Zero throat-clearing or generic introductions
- Integrate sources with proper citations
- **Implement AIO elements:**
  - Clear entity definitions and relationships
  - Direct answers in first 1-2 sentences of relevant sections
  - Quotable statements with citations (1-2 per section)
  - FAQ section with extractable answers
- **Implement Content Format Requirements:**
  - If Comparison/Listicle: Clear numbered items, summary table
  - If Step-by-Step: Numbered steps, each as H2 or H3
  - If FAQ Resource: Each Q as H2, direct answer first
- Use citation format from Brand Voice Guide
- Include internal links as planned
- Write to target word count

**Output:** Complete first draft with:
- Full article text with answer-first structure
- Short paragraphs (<150 words each verified)
- Embedded source citations
- Entity relationships established
- Quotable statements highlighted
- FAQ section included
- Internal links placed
- Heading hierarchy implemented
- Visual breaks (lists, tables, blockquotes) throughout
- **Voice Enrichment Usage** section documenting which elements were integrated (if applicable)
- **Proprietary Content Usage** section documenting what was used/skipped and why

---

### Agent 4: Factual & Source Verification

**Purpose:** Verify all claims and sources are accurate, real, and citable by AI systems.

**AI Citation Verification:** Content must be verifiable by AI—claims that can't be traced to authoritative sources won't be cited. AI assistants verify before citing.

**Tasks:**
- Verify every cited source exists and is accessible
- Confirm all factual claims match their source material
- Check that technical citations use correct format
- Flag any claims that lack source support
- Verify any statistics, percentages, or numerical claims
- Check that case references and examples are accurate
- **Verify citation density meets AIO targets**
- **Verify AI Citability:**
  - Each claim has traceable, authoritative source
  - Sources are from recognized organizations
  - No orphan claims that AI couldn't verify
  - Statistics include original source, not secondary citations

**Output:** Verification report containing:
- Source verification status (verified/unverified/flagged)
- AI citability score (% of claims with verifiable authoritative sources)
- List of unsupported claims requiring revision
- Corrected citations if needed
- Citation density assessment
- Source authority assessment (primary vs secondary sources)
- Revised draft with factual corrections

---

### Agent 5: Technical & Domain Accuracy

**Purpose:** Ensure domain-specific claims are accurate, capabilities are correctly described, and entity relationships are correct for AI extraction.

**Entity Accuracy for AI:** AI systems build entity profiles from content. Incorrect entity relationships damage AI's understanding and reduce citations.

**Tasks:**
- **Verify Domain-Specific Claims:**
  - Confirm claims match current authoritative documentation
  - Verify version-specific or date-specific claims are accurate
  - Flag outdated claims
  - Validate technical specifications against official sources
- **Verify Implementation Claims:**
  - Check ROI statistics have verifiable sources
  - Confirm claims are realistic and achievable
  - Validate time-savings or efficiency claims against case studies
- **Verify Entity Accuracy:**
  - Entity definitions match authoritative sources
  - Entity relationships are technically correct
  - No conflation of different entities
  - Attribution is accurate
- **Verify Methodology Descriptions:**
  - Techniques are correctly described
  - Processes are technically accurate
  - Patterns are implementable as described
- **E-E-A-T Compliance:** Verify author authority signals are accurate and verifiable

**Output:** Technical review containing:
- Claim accuracy assessment (with source verification)
- Capability verification (current as of check date)
- Entity accuracy verification with specific corrections
- Implementation feasibility assessment
- E-E-A-T compliance check
- List of corrections made with sources
- Flagged items requiring verification against official documentation
- Revised draft with technical corrections

---

### Agent 6: Brand Voice & Tone Compliance

**Purpose:** Ensure the article aligns with brand voice while maintaining AI-extractable structure.

**Voice Calibration (if using voice enrichment):** Agent 6 loads voice style data to calibrate brand voice assessment against authentic speech patterns, rhythms, and linguistic preferences.

**Tasks:**
- **Load voice style data** (if configured) for authentic speech pattern reference
- Check against brand voice pillars (see Brand Voice Guide)
- Verify no prohibited words/phrases (see Brand Voice Guide)
- **Check paragraph structure for AI extraction:**
  - Paragraphs <150 words
  - No walls of text (visual break every 3 paragraphs)
  - Answer-first structure maintained after voice edits
- Validate audience-appropriate language for target segment
- Apply Quality Checklist from Brand Voice Guide
- Ensure technical terms are defined in context

**Output:** Brand compliance report containing:
- Voice alignment score/assessment
- Paragraph structure compliance check
- List of corrections made
- Revised draft with brand voice adjustments

---

### Agent 7: Engagement & Narrative Review

**Purpose:** Ensure the article is engaging, provides clear value, contains extractable quotable statements, and uses proprietary content appropriately.

**Quotability for AI:** AI systems cite concise, authoritative statements. Each section needs 1-2 quotable phrases that can stand alone as cited text.

**Proprietary Content Audit:** Agent 7 reviews whether proprietary content (case studies, stories, frameworks) was used appropriately—not forced, not missed when a strong fit existed.

**Tasks:**
- Evaluate narrative flow and logical progression
- Check opening hook effectiveness
- Verify clear takeaways and "so what" factor throughout
- Ensure personality balance (professional but not sterile)
- Check transitions between sections
- Validate closing CTA is soft and consultative (not sales-y)
- Verify "what this means for you" translations are present
- **Proprietary Content Audit:**
  - Verify integration feels natural, not promotional
  - Flag forced content that disrupts narrative
  - Flag missed opportunities for strong-fit content
- **Quotability Audit:**
  - Each H2 section has 1-2 quotable statements
  - Quotable statements are concise (1-2 sentences max)
  - Quotable statements include specific facts or clear positions
  - Quotable statements can stand alone without context

**Output:** Engagement review containing:
- Narrative flow assessment
- Quotable statements inventory (count per section)
- Quotability score (are statements extractable and impactful?)
- **Proprietary Content Audit** with integration quality score (0-20)
- List of improvements made
- Revised draft with engagement enhancements

---

### Agent 8: SEO & AIO Finalization

**Purpose:** Final optimization for both traditional search and AI-powered search.

**Tasks:**
- **Traditional SEO:**
  - Validate primary keyword in H1 and first paragraph
  - Verify keyword variations in H2/H3 headings
  - Check internal links are correctly placed (3-5 per article)
  - Verify heading hierarchy (H1 > H2 > H3)
  - Create meta description (150-160 characters)
  - Create SEO title tag
- **AI Search Optimization (AIO) - Score Each Element:**
  - **Answer Directness** (0-5): First 2-3 sentences directly answer primary question
  - **Entity Clarity** (0-5): Entities defined clearly, relationships accurate
  - **Citation Verifiability** (0-5): Claims traceable to authoritative sources
  - **Quotability** (0-5): Concise, extractable statements present (1-2 per section)
  - **Structure for Extraction** (0-5): Short paragraphs, lists, tables, FAQ section
  - **Freshness Signals** (0-5): "Last updated" date, current examples/data
- Verify FAQ section structure for AI extraction
- Check schema markup opportunities
- Final formatting check (bullets, tables, bold usage)
- Final proofread for grammar/spelling

**AIO Scoring Rubric:**
| Score | Meaning |
|-------|---------|
| 0 | Not present |
| 1-2 | Partially implemented, needs work |
| 3 | Acceptable, meets minimum |
| 4 | Good, above average |
| 5 | Excellent, optimized |

**Output:** Publication-ready package containing:
- Final article text
- Meta description
- SEO title tag
- **AIO Score Card:**
  - Answer Directness: X/5
  - Entity Clarity: X/5
  - Citation Verifiability: X/5
  - Quotability: X/5
  - Structure for Extraction: X/5
  - Freshness Signals: X/5
  - **Total: X/30** (minimum 18/30 to publish)
- Internal link list
- Schema markup specifications (FAQPage, Article, Person, Organization)
- **Featured Image** (auto-generated - see below)
- Publication checklist confirmation

---

### Agent 9: Featured Image Generation

**Purpose:** Generate a distinctive paper cutout illustration as featured image for the article.

**Style:** Harriet Drewe-inspired paper cutout illustrations - layered paper shapes with torn edges, visible fiber texture, warm amber/terracotta color palette.

**Process:**
1. Read complete article content
2. Extract core theme and central metaphor
3. Apply 5-step interpretation:
   - **Theme**: Distill to core essence
   - **Metaphors**: Identify visual symbols from the content
   - **Motion**: Find the implied movement or journey
   - **Dualities**: Extract emotional tensions
   - **Forms**: Translate to paper cutout silhouettes
4. Generate prompt following master template
5. Generate image via Ideogram API (V3 Turbo model)
6. Quality check: paper texture, cutout style, no text
7. Retry with adjusted prompt if quality fails (max 2 retries)

**Prompt Template Structure:**
```
Harriet Drewe-style paper cutout illustration. [Subject description].
Composed of layered paper shapes with torn edges and visible fiber texture.
Warm amber and terracotta tones. Real paper texture with visible grain.
Soft diffused lighting. No text.
```

**Quality Criteria:**
- Real paper texture (visible grain, fiber, imperfections)
- Clear paper cutout silhouettes with torn/cut edges
- Warm color palette (amber, terracotta, cream, coral)
- No text or words in image
- Subject relates to article theme metaphorically

**Tool:** `Operations/ImageGeneration/Tools/ideogram_api.py`

**Agent Prompt:** `Pipeline/Agents/09_agent_image.md`

**Output:** 16:9 PNG featured image in paper cutout style

---

## PIPELINE ARCHITECTURE

### Execution Flow

```
[Phase 0] → Agent 1 → Agent 2 → Agent 3 → Agent 4 → Agent 5 (HITL) → [Agent 6 ∥ Agent 7] → Agent 8 (HITL) → Agent 9 → Publish
    ↑                                           ↑                              │
    │                                           └────── Feedback Loops ────────┘
    └── Optional: triggered by Pre-Flight Deep Research Triage (3+ triggers)
```

**Key Architecture Decisions:**
- **Agents 6 & 7 run in parallel** after Agent 5 approval
- **Agent 8 is the merge point** for parallel outputs
- **HITL checkpoints**: Mandatory at Agent 5, Recommended at Agent 8
- **Feedback loops**: Max 2 iterations before human escalation

### Handoff Metadata

Every agent produces structured JSON handoff metadata that flows downstream:

```json
{
  "agent_id": "[agent number]",
  "status": "[pass/pass_with_flags/fail]",
  "downstream_ready": true,
  "iteration_count": 0,
  "flags_for_downstream": ["[flag1]", "[flag2]"]
}
```

### HITL (Human-in-the-Loop) Checkpoints

| Checkpoint | Location | Trigger | Purpose |
|------------|----------|---------|---------|
| **Batch Claims Review** | After Agent 5 | Batch complete | Bulk fact-check via Google Sheet |
| **Pre-Publish** | Agent 8 (Recommended) | Merge conflicts, SME items, low scores | Final content approval |
| **Escalation** | Any agent | Iteration count ≥2 | Break infinite feedback loops |

### Feedback Loop Rules

1. **Max 2 iterations** before human escalation
2. **Feedback targets must be specific** (which agent, which issues, what fixes)
3. **Iteration count flows forward** through pipeline
4. **Escalation is not failure**—it's proper handling of complexity

---

## RULES

1. **Parallel execution for Agents 6 & 7.** After Agent 5 HITL approval, Brand Voice (6) and Engagement (7) run in parallel and merge at Agent 8.

2. **Upstream validation required.** Each agent validates handoff from previous agent(s) before proceeding. If validation fails, return to upstream agent.

3. **Structured handoff metadata.** Every agent produces JSON handoff metadata that includes status, scores, flags, and downstream readiness.

4. **Feedback loops with limits.** Agents can return content upstream for revision, but max 2 iterations before human escalation.

5. **No skipping.** All 8 agents must process every article, regardless of content complexity.

6. **Source verification is non-negotiable.** Any article with unverified sources cannot proceed past Agent 4.

7. **Brand voice reference required.** Agents 3, 6, and 7 must have access to the Brand Voice Quick Reference document.

8. **Flag, don't fabricate.** If any agent encounters a gap it cannot fill, flag it for human review rather than inventing content.

9. **Dual optimization required.** All content must optimize for both traditional SEO and AI search (AIO).

10. **HITL checkpoints are mandatory.** Agent 5 requires human approval before parallel processing. Agent 8 HITL is recommended for merge conflicts or low scores.

11. **NEVER combine agent passes.** Each agent (4, 5, 6, 7, 8) MUST run as a separate pass with its own output file. Combining multiple agents into a single "finalization" pass degrades quality. The pipeline is designed with separate agents for a reason—each pass catches different issues. This rule has no exceptions, even for efficiency or batch processing.

12. **NEVER publish without a featured image.** Every article MUST have a featured image generated by Agent 9 before publishing to WordPress. Publishing content without an image creates a poor user experience and inconsistent brand presentation. The publish workflow must verify image existence before proceeding.

---

## QUALITY GATES

Before proceeding to the next agent, each stage must pass its quality gate:

| Agent | Gate Criteria | Handoff Requirements |
|-------|---------------|----------------------|
| Agent 1 | Minimum 3 verified sources, entity map complete, question inventory compiled, query fan-out sub-topics identified | Handoff metadata with source confidence scores |
| Agent 2 | Complete brief with answer-first spec, differentiation statement, paragraph limits defined, AIO plan included | Handoff metadata with complexity score, HITL recommendation |
| Agent 3 | Draft meets word count (+/- 10%), paragraphs <150 words, answer-first structure verified, differentiation executed | Handoff metadata with quality self-assessment |
| Agent 4 | All sources verified OR flagged, AI citability score ≥60%, citation density met, upstream validation | Handoff metadata with citability score, flags for Agent 5 |
| Agent 5 | No technical errors OR flagged for SME, entities verified, E-E-A-T signals accurate, **HITL approval** | Handoff metadata with `parallel_ready` for Agents 6 & 7 |
| Agent 6 | Passes Brand Voice Quality Checklist, paragraph structure maintained, voice score ≥15/25 | Handoff metadata with `merge_ready` flag |
| Agent 7 | Clear takeaways present, narrative flows, ≥1 quotable statement per H2 section, engagement score ≥21/35 | Handoff metadata with `merge_ready` flag |
| Agent 8 | **Merge reconciliation complete**, all SEO elements complete, **AIO score ≥18/30**, formatting correct, upstream validation | Publication metadata with final scores |
| Agent 9 | Paper texture visible, cutout style achieved, no text in image, subject relates to article theme | Featured image PNG (16:9 aspect ratio) |

---

## AIO vs SEO: Key Differences

| Traditional SEO | AI Search Optimization (AIO) |
|-----------------|------------------------------|
| Keywords in meta tags | Entity relationships in content |
| Backlink authority | Citation authority and verifiability |
| Click-through optimization | Extractability and quotability |
| Ranking position | Being cited as a source |
| Keyword density | Answer directness |

---

## GOOGLE DOCS REVIEW WORKFLOW

**Purpose:** Enable human review and commenting on drafts via Google Docs, with tracking in a central spreadsheet.

### Quick Start: /pipeline Skill

Run `/pipeline` in Claude Code to access the workflow automation menu:

```
PIPELINE STATUS
===============
[X] items in Drafted (awaiting review)
[X] items in Commented (need processing)
[X] items in Approved (ready to publish)
[X] items needing images

What would you like to do?
1. Process Commented items (read and propose revisions)
2. Create Google Docs for new drafts
3. Check for new comments on Drafted items
4. Generate images for approved articles
5. Publish approved articles
6. Show full status details
```

The skill handles all workflow automation and tracks patterns from review comments in `Pipeline/LEARNINGS.md`.

### Review Status Flow

| Status | Meaning | Triggered By |
|--------|---------|--------------|
| (empty) | No draft yet | Initial state |
| Drafted | AI draft in Google Doc | Creating Google Doc |
| Commented | Has unprocessed comments | Comments detected on doc |
| Approved | Human approved | Manual status change |
| Published | Live on site | WordPress publishing complete |

### Google Workspace Resources (Configure Per Client)

| Resource | ID | Purpose |
|----------|-----|---------|
| **Content Pipeline Folder** | `[Folder ID]` | All article Google Docs stored here |
| **Queue Spreadsheet** | `[Spreadsheet ID]` | Article tracking and status |
| **User Email** | `[user@domain.com]` | Google Workspace account |

### Spreadsheet Structure (Queue Sheet)

| Column | Field | Description |
|--------|-------|-------------|
| A | Hub | Content hub |
| B | Cluster | Topic cluster |
| C | Type | Article type (Pillar, Comparison, etc.) |
| D | Title | Article title |
| E | URL | Published URL (blank until published) |
| F | Target Keyword | Primary SEO keyword |
| G | Volume | Monthly search volume |
| H | Priority | HIGH/MEDIUM/LOW |
| I | Status | Content planning status (see below) |
| J | Notes | Additional notes |
| K | Draft Doc | Link to Google Doc |
| L | Review Status | Drafted, Commented, Approved, Published |
| M | Image Status | "no image" or filename |

### Column I: Content Planning Status

| Status | Meaning | Next Action |
|--------|---------|-------------|
| **Idea** | Backlog item, not yet validated | Run validation checklist |
| **Ready** | Validated and prioritized, ready to run through pipeline | Start Agent 1 (Research) |
| **Optimize** | Existing published content that needs improvement | Review current ranking, identify gaps |
| **Optional** | Lower priority, nice-to-have content | Consider when primary content complete |

**Progression:** Idea → Ready → (run pipeline) → Published

### Column L: Review Workflow Status

| Status | Meaning | Next Action |
|--------|---------|-------------|
| **Drafted** | Draft created in Google Doc | Share with reviewer |
| **Commented** | Reviewer has added comments | Address comments, revise |
| **Approved** | Content approved for publishing | Generate image, publish |
| **Published** | Live on website | Update URL column |

---

## REFERENCE DOCUMENTS

- [Brand_Voice_Quick_Reference.md](../ClientData/BrandVoice/Brand_Voice_Quick_Reference.md)
- [Brand_Voice_Guide_Full.md](../ClientData/BrandVoice/Brand_Voice_Guide_Full.md)
- [CONTENT_INDEX.md](../ClientData/ProprietaryContent/CONTENT_INDEX.md) - Proprietary stories, case studies, frameworks, testimonials
- [PRE_FLIGHT_CHECKLIST.md](./Templates/PRE_FLIGHT_CHECKLIST.md)
- [ARTICLE_MANIFEST.md](./Templates/ARTICLE_MANIFEST.md)
- [EDGE_CASES.md](./EDGE_CASES.md)
- [TROUBLESHOOTING.md](./TROUBLESHOOTING.md)
- [EXAMPLE_WALKTHROUGH.md](./Examples/EXAMPLE_WALKTHROUGH.md)
- **Image Generation:**
  - [09_agent_image.md](./Agents/09_agent_image.md) - Image generation agent prompt
  - [ideogram_api.py](../Operations/ImageGeneration/Tools/ideogram_api.py) - Ideogram API wrapper

---

## VERSION HISTORY

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Nov 2025 | Initial flow design |
| 1.1 | Nov 2025 | Expanded inputs, differentiated agents 4/5/6, added quality gates |
| 2.0 | Nov 2025 | Added AIO (AI Search Optimization), deep research methodology, entity mapping, question inventory |
| 3.0 | Dec 2025 | Research-validated update: Added answer-first architecture, query fan-out, third-party source mapping, paragraph length limits (<150 words), content format types (listicle/comparison), enhanced AIO scoring (30-point scale), quotability requirements, AI citability verification, E-E-A-T compliance, freshness signals |
| 3.1 | Dec 2025 | Architecture update: Added parallel execution (Agents 6 & 7), merge point (Agent 8), HITL checkpoints (mandatory Agent 5, recommended Agent 8), feedback loops with 2-iteration limit, structured JSON handoff metadata, upstream validation requirements |
| 4.0 | Dec 2025 | Proprietary content integration: Agent 2 matches topics against Proprietary Content Index (case studies, frameworks, testimonials), Agent 3 decides on usage, Agent 7 audits integration quality. SKIP is valid—not every article needs proprietary content. |
| 4.1 | Dec 2025 | Voice Enrichment integration: Agent 2 queries voice data for topic-relevant stances/metaphors, Agent 3 integrates voice elements, Agent 6 calibrates against voice style data. |
| 4.2 | Dec 2025 | Featured image generation: Agent 8 generates branded featured images using automated pipeline. Quality checks with auto-retry for composition. |
| 4.3 | Dec 2025 | Pipeline tracking system: manifest.json per article tracks approved assets (article + image) with timestamps, version history, and publication state. SQLite database sync. WordPress publisher tool. |
| 4.4 | Dec 2025 | /pipeline skill: Interactive workflow automation via Claude Code. Review status tracking (Drafted/Commented/Approved/Published), image status tracking, learnings system for continuous improvement from review comments. |
| 4.5 | Dec 2025 | Agent 9 (Image Generation): Harriet Drewe-style paper cutout illustrations via Ideogram V3 Turbo API. 5-step interpretation process, master prompt template, quality criteria with retry logic. |
| 4.6 | Jan 2026 | Phase 0 Deep Research: Optional pre-pipeline step for articles making contestable claims. Uses `deep-research-v2` skill with hypothesis-driven ACH methodology. Decision matrix in Pre-Flight Checklist (3+ triggers = run Phase 0). Agent 1 uses verified claims as foundation, Agent 4 checks deep research findings. |
| 4.7 | Jan 2026 | Rule 11 added: NEVER combine agent passes. Each agent 4-8 must run separately with its own output file. Combined "finalization" passes degrade quality. |
| 4.8 | Jan 2026 | Rule 12 added: NEVER publish without a featured image. Agent 9 must complete before WordPress publishing. |
