# Brand Voice System

This folder contains the voice architecture for AI-powered content production.

---

## Architecture Overview

The voice system has two complementary layers:

### Layer 1: Prescriptive (Brand Guidelines)
**What it is**: Rules, guidelines, and examples that define how the brand SHOULD sound.

| File | Purpose | When to Load |
|------|---------|--------------|
| `BRAND_GUIDELINES.md` | Core voice rules, do's/don'ts, AI tells to avoid | Always |
| `Brand_Voice_Quick_Reference.md` | Condensed reference with emergency checklist | Quick reference |
| `AUDIENCE_PROFILES.md` | Target personas AND anti-personas | Content planning |
| `TONE_EXAMPLES.md` | Real examples with WHY explanations | Voice calibration |
| `TERMINOLOGY.md` | Terms to use/avoid, signature phrases | Writing/editing |

### Layer 2: Descriptive (Voice Data)
**What it is**: Extracted voice elements from the founder's actual conversations.

Located in `Operations/VoiceEnrichment/VoiceData/`:

| Layer | Purpose | Size |
|-------|---------|------|
| L1 Raw | Meeting transcripts, original source material | Large |
| L2 Extractions | Per-meeting voice elements extracted | Medium |
| L3 Consolidated | All extractions merged by category | Medium |
| L4 Signature | Curated essential elements (CORE.md) | Small |

---

## Voice Element Categories

These categories may vary per client. Common categories include:

| Category | What It Contains | Example |
|----------|------------------|---------|
| **Stances** | Beliefs, positions, contrarian takes | "AI should amplify, not replace" |
| **Stories** | Personal anecdotes, case studies | The Enchantments Hike metaphor |
| **Frameworks** | Mental models, processes | Token Optimization Framework |
| **Metaphors** | Recurring analogies, word pictures | "Drinking from the fire hose" |
| **Quotables** | Signature phrases, memorable lines | "Both are true. All of it matters." |

**Client Customization**: During onboarding, assess which categories fit the client's voice. Some founders are story-heavy, others are framework-heavy. Adapt accordingly.

---

## File Requirements

### Required Files (Minimum Viable Voice)
- `BRAND_GUIDELINES.md` - Core voice DNA
- `Brand_Voice_Quick_Reference.md` - Agent quick reference

### Recommended Files
- `AUDIENCE_PROFILES.md` - Targeting and anti-personas
- `TONE_EXAMPLES.md` - Calibration examples
- `TERMINOLOGY.md` - Language consistency

### Optional (If VoiceEnrichment Built)
- `Operations/VoiceEnrichment/VoiceData/L4_Signature/CORE.md` - Curated voice elements
- Topic cluster files for content-specific voice loading

---

## Pipeline Integration

### Which Agents Load Which Files

| Agent | Primary Files | Optional Files |
|-------|---------------|----------------|
| 01-Research | - | - |
| 02-Planning | BRAND_GUIDELINES, AUDIENCE_PROFILES | - |
| 03-Outlining | Brand_Voice_Quick_Reference | CORE.md |
| 04-Drafting | BRAND_GUIDELINES, TERMINOLOGY | CORE.md, Topic Clusters |
| 05-Styling | TONE_EXAMPLES, TERMINOLOGY | CORE.md |
| 06-SEO-AIO | Brand_Voice_Quick_Reference | - |
| 07-Review | BRAND_GUIDELINES | Full voice audit |
| 08-Finalization | Brand_Voice_Quick_Reference | - |

---

## Emergency Checklist

Before publishing any content, verify:

1. Does it sound like [FOUNDER] talking to a peer?
2. Is there a real story or specific example?
3. Does it acknowledge complexity (Both/And)?
4. Is the outcome human-focused, not tech-focused?
5. Would [TARGET_AUDIENCE] find this valuable?

**If all 5 pass → On brand**
**If any fail → Revise**

---

## Building Voice Data (VoiceEnrichment)

If building from scratch:

1. **Gather L1 Raw Material**
   - Meeting transcripts (sales calls, coaching, podcasts)
   - Existing content (blog posts, videos, social)
   - Client communications

2. **Extract L2 Elements**
   - Run extraction prompts on each source
   - Tag by category (stance, story, framework, etc.)

3. **Consolidate to L3**
   - Merge all extractions
   - Dedupe and normalize

4. **Curate L4 Signature**
   - Select top 40-70 essential elements for CORE.md
   - Create topic clusters for specialized content

See `Operations/VoiceEnrichment/README.md` for detailed instructions.

---

## Template Files

All files in this folder use placeholders in format `[PLACEHOLDER_NAME]`:

- `[BRAND_NAME]` - Company/brand name
- `[FOUNDER_NAME]` - Founder's name
- `[TARGET_AUDIENCE]` - Primary audience description
- `[INDUSTRY]` - Industry/vertical
- `[CORE_VALUE_1]`, `[CORE_VALUE_2]` - Brand values
- `[SIGNATURE_PHRASE_1]` - Key messaging

Replace these during client onboarding.
