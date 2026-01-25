# Voice Enrichment System

Extracts [FOUNDER_NAME]'s voice elements from meeting transcripts for use in content production.

## Overview

This system captures the founder's authentic voice from conversations and structures it for AI content generation. It ensures content sounds like the founder, not like generic AI.

---

## Architecture

```
VoiceData/
├── L1_Raw/           # Full transcripts from meetings/calls
├── L2_Extractions/   # Per-meeting structured extractions
├── L3_Consolidated/  # Merged, deduplicated content
├── L4_Signature/     # Curated essentials (always loaded)
│   ├── CORE.md       # Essential voice elements
│   └── clusters/     # Topic-specific voice data
└── [Embeddings/]     # Optional: Semantic search database
```

### Layer Descriptions

| Layer | Purpose | Size | Update Frequency |
|-------|---------|------|------------------|
| **L1 Raw** | Unprocessed transcripts. Source of truth. | Large | Per meeting |
| **L2 Extractions** | Structured JSON per meeting | Medium | Per meeting |
| **L3 Consolidated** | Merged across all meetings, deduplicated | Medium | After batch of extractions |
| **L4 Signature** | Curated essential elements | Small | Quarterly |

---

## Voice Element Categories

These categories can be customized per client. Common categories:

| Category | Description | Example |
|----------|-------------|---------|
| **Stances** | Beliefs, positions, contrarian takes | "AI should amplify, not replace" |
| **Stories** | Personal anecdotes, case studies, origin stories | The burnout-to-rebuild journey |
| **Frameworks** | Mental models, processes, methodologies | The Power Framework |
| **Metaphors** | Recurring analogies, word pictures | "Drinking from the fire hose" |
| **Quotables** | Signature phrases, memorable lines | "Both are true. All of it matters." |

**Client Customization**: During voice discovery, assess which categories fit naturally. Some founders are story-heavy, others framework-heavy. Adapt the extraction template accordingly.

---

## Processing Workflow

### Initial Build

1. **Gather L1 Raw Material**
   - Export transcripts from meeting tools (TLDV, Gong, etc.)
   - Save to `L1_Raw/YYMMDD-Name-Topic.md`
   - Include: sales calls, coaching sessions, podcasts, team meetings

2. **Extract L2 Elements**
   - Use `Tools/EXTRACTION_AGENT.md` prompt
   - Extract via Claude Code (preferred) or API
   - Output: `L2_Extractions/YYMMDD-Name-Topic.extraction.json`

3. **Review & Refine**
   - Check extraction quality
   - Remove duplicates
   - Verify context accuracy

4. **Merge to L3**
   - Combine all L2 extractions
   - Deduplicate across meetings
   - Organize by category

5. **Curate L4 Signature**
   - Select 40-70 essential elements for CORE.md
   - Create topic clusters for specialized content

### Ongoing Maintenance

- **Per Meeting**: Add to L1, extract to L2
- **Monthly**: Merge new L2s to L3
- **Quarterly**: Review L4, add new signature elements

---

## Agent Usage

Content agents should:

1. **Always load** `L4_Signature/CORE.md`
2. **Load topic clusters** from `L4_Signature/clusters/` based on content topic
3. **Query L3** for specific elements (if search enabled)
4. **Reference L2/L1** for source verification (rare)

---

## File Naming Conventions

### L1 Raw Transcripts
```
YYMMDD-Name-Topic.md
```
Example: `250724-Janice-Castro-AI-Strategy.md`

### L2 Extractions
```
YYMMDD-Name-Topic.extraction.json
```
Example: `250724-Janice-Castro-AI-Strategy.extraction.json`

### L4 Topic Clusters
```
[topic-name].md
```
Example: `ai-adoption.md`, `entrepreneurship.md`, `teaching-approach.md`

---

## L2 Extraction JSON Schema

```json
{
  "meeting_id": "YYMMDD-Name-Topic",
  "date": "YYYY-MM-DD",
  "participant": "Name",
  "context": "Brief description of conversation",
  "stances": [
    {
      "id": "stance_001",
      "content": "The stance/belief statement",
      "topics": ["topic1", "topic2"],
      "cognitive_dissonance": 3,
      "quote": "Original quote if available"
    }
  ],
  "stories": [
    {
      "id": "story_001",
      "title": "Story title/name",
      "type": "personal|client_case_study|metaphor",
      "summary": "Brief summary",
      "emotional_beat": "The feeling/message",
      "topics": ["topic1", "topic2"]
    }
  ],
  "frameworks": [
    {
      "id": "framework_001",
      "name": "Framework name",
      "purpose": "What it helps with",
      "components": ["step1", "step2", "step3"],
      "topics": ["topic1", "topic2"]
    }
  ],
  "metaphors": [
    {
      "id": "metaphor_001",
      "phrase": "The metaphor phrase",
      "meaning": "What it represents",
      "topics": ["topic1", "topic2"]
    }
  ],
  "quotables": [
    {
      "id": "quote_001",
      "quote": "The exact quote",
      "category": "positioning|philosophy|practical|contrarian|insight",
      "topics": ["topic1", "topic2"]
    }
  ]
}
```

---

## Tools (Optional)

Located in `Tools/`:

- `EXTRACTION_AGENT.md` - Agent prompt for extracting voice elements
- `merge_to_l3.py` - Script to merge L2 extractions (if using Python tooling)
- `voice_search.py` - Semantic search across voice data (if using embeddings)

**Note**: These tools are optional. Extraction and curation can be done manually through Claude Code conversations.

---

## Getting Started for New Clients

1. **Gather Source Material**
   - Collect 5-10 meeting transcripts, podcast episodes, or calls
   - Focus on conversations where founder is teaching, explaining, or selling

2. **Assess Voice Categories**
   - Listen/read transcripts
   - Identify which categories are strongest (stories? frameworks? stances?)
   - Customize extraction template if needed

3. **Run Initial Extraction**
   - Process first 3-5 sources
   - Review quality
   - Refine extraction prompt if needed

4. **Build CORE.md**
   - Select top elements across categories
   - Aim for 40-70 items
   - Test with content generation

5. **Iterate**
   - Generate sample content
   - Compare to founder's actual voice
   - Add/remove elements as needed

---

## Quality Indicators

Good voice data produces content where:

- [ ] Founder recognizes their own voice
- [ ] Signature phrases appear naturally
- [ ] Stories and examples feel authentic
- [ ] Tone matches founder's speaking style
- [ ] Complexity/nuance is preserved
