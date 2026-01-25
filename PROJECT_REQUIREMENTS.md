# YouTube Meditation Project - Requirements & Integration Needs

**Date**: 2026-01-25
**Status**: Initial Planning Phase
**Purpose**: Document current understanding and information gaps for content system integration

---

## Project Goal

Create an automated AI-driven pipeline to produce high-quality guided meditation videos for YouTube, focused on three main themes: **manifestation, sleep, and gratitude**.

---

## The Pipeline (Current Understanding)

### Phase 1: Research & Analysis

#### Competitor Research
- Download competitor meditation videos from successful YouTube channels
- Transcribe videos **with timestamps** to understand pacing/timing patterns
- Analyze what makes top-performing videos successful
- Extract patterns: title formats, thumbnail styles, content structure, voice pacing

#### Market Gap Analysis
- Identify underserved meditation topics/keywords
- Find length gaps (5min, 10min, 20min, 30min, 60min variations)
- Determine which theme+length+topic combinations have opportunity

### Phase 2: Content Creation

#### Script Generation
- Use existing meditation scripts (mentioned these mostly already exist)
- Apply **content enhancement system** (NEED DETAILS) to improve/optimize scripts
- Tailor scripts to target length and theme
- Match timing patterns from successful competitors

#### Voice Synthesis
- Use **11 Labs API** to generate natural meditation voice
- Need to figure out preferred voice settings/parameters
- Splice audio to match meditation timing patterns
- Ensure pacing matches successful competitor patterns

#### Background Audio
- Add background music (possibly using **Suno** or similar)
- Mix voice + music appropriately for meditation context

#### Visual Creation
- Generate cover images using **Image Gen** with existing process (NEED DETAILS)
- Video is mostly static screen with cover image
- May need simple video assembly

### Phase 3: Publishing

#### Bulk Creation
- Generate multiple variations (different lengths, themes, topics)
- Create optimized metadata (titles, descriptions, tags)
- Generate thumbnails following successful patterns

#### YouTube Upload
- Connect to **YouTube API** for automated publishing
- Upload videos with optimized metadata
- Schedule releases if needed

### Phase 4: Optimization

#### Performance Monitoring
- Track views, CTR (click-through rate), watch time
- Identify which videos perform best

#### Continuous Improvement
- A/B test titles and thumbnails
- Update underperforming content
- Apply learnings to new content creation

---

## Key Integrations Needed

1. **11 Labs API** - Voice synthesis
2. **YouTube API** - Publishing and analytics
3. **Content Enhancement System** - Script optimization (EXISTING SYSTEM - NEED DETAILS)
4. **Image Generation** - Cover/thumbnail creation (EXISTING PROCESS - NEED DETAILS)
5. **Music System** - Background audio (Suno or alternative)
6. **Transcription Service** - For competitor analysis

---

## CRITICAL INFORMATION NEEDED

### 1. Content Enhancement System

**Need to understand:**
- What is it? What does it do to enhance content?
- Input/Output? Takes scripts, returns what?
- How does it work? Rules-based? AI-driven? Template system?
- Integration method? API? Files? Prompts? Claude Code skills?
- Quality criteria? What makes "enhanced" content good?
- File formats? JSON, Markdown, plain text?
- Dependencies? What other systems does it rely on?

**Specific questions:**
- Can it be adapted for meditation scripts specifically?
- Does it handle timing/pacing instructions?
- Does it optimize for spoken word vs. written content?
- Are there templates or examples I can review?

### 2. Image Generation Process

**Need to understand:**
- What tool/service? DALL-E, Midjourney, Stable Diffusion, other?
- Workflow? Prompts, templates, style guides?
- Automation level? Fully automated or manual review?
- Output format? Specs for YouTube thumbnails (1280x720, etc.)?
- Style consistency? How to maintain brand/look across videos?

**Specific questions:**
- Are there prompt templates for meditation/wellness imagery?
- How are prompts generated or selected?
- What approval process exists (if any)?
- Can this be fully automated for bulk creation?

### 3. Similar Content Projects

**Need to understand:**
- What are they? Other YouTube channels? Blog content? Podcasts?
- What patterns work? Successful workflows to replicate
- Shared infrastructure? Common tools/systems to reuse
- Lessons learned? What to avoid or prioritize
- Documentation? Where can I learn about these systems?

**Specific questions:**
- Which content project is most similar to this meditation project?
- What automation exists that can be reused?
- What manual processes should be automated for this project?
- Are there existing Claude Code skills for content workflows?

### 4. Existing Meditation Scripts

**Need to understand:**
- Where are they located? File paths, repositories, cloud storage?
- What format? Plain text, structured data, with metadata?
- How many exist? Coverage of themes/lengths?
- Quality level? Ready to use or need enhancement?
- Licensing/source? Original content or sourced elsewhere?

**Specific questions:**
- Do they include timing markers or pacing instructions?
- Are they organized by theme (manifestation/sleep/gratitude)?
- Are there length variants already, or all one duration?
- What metadata exists (keywords, target audience, etc.)?

---

## Technical Questions

### Voice Synthesis (11 Labs)
1. Do you have 11 Labs API credentials already?
2. Which voice model/voice ID should be used for meditations?
3. What audio settings work best (pace, stability, clarity)?
4. How to handle timing - TTS speed control or post-processing?
5. Output format? MP3, WAV, other?

### Music/Background Audio
1. Suno or different service?
2. Pre-existing music library or generate per video?
3. Licensing considerations for YouTube?
4. How to mix voice + music programmatically?
5. Volume balancing approach?

### Video Assembly
1. What tool creates final video? FFmpeg? Cloud service?
2. Static image + audio, or any transitions/effects?
3. YouTube upload specs to target?
4. Thumbnail vs. video cover image - same or different?

### YouTube API
1. Do you have YouTube API credentials/channel access?
2. Single channel or multiple channels?
3. Automated publishing or review step before publish?
4. Metadata optimization - manual or automated?
5. Analytics extraction - what metrics matter most?

---

## Critical Success Factors

1. **Timing is crucial** - Must match competitor pacing patterns precisely
2. **Length variety matters** - Multiple duration options for discoverability
3. **Bulk creation capability** - Need to produce volume efficiently
4. **Quality standards** - Professional voice, good music, proper pacing
5. **Data-driven decisions** - Research gaps first, create to fill them
6. **Optimization loop** - Continuous improvement based on performance

---

## Proposed Project Structure

```
YouTube_Meditation/
├── scripts/           # Meditation scripts (source content)
│   ├── manifestation/
│   ├── sleep/
│   └── gratitude/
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
└── PROJECT_STATUS.md  # Project status and metrics
```

---

## Questions for Content System AI

Please provide information about:

1. **Content Enhancement System**
   - Full description of how it works
   - Integration instructions for this project
   - Examples or templates
   - File locations if code exists

2. **Image Generation Workflow**
   - Tools and services used
   - Prompt engineering approach
   - Automation capabilities
   - YouTube thumbnail specifications you follow

3. **Existing Content Project Patterns**
   - Which projects are most relevant to reference
   - What automation workflows exist
   - What has worked well vs. what to avoid
   - Documentation locations

4. **Meditation Script Access**
   - Where are existing scripts stored
   - Format and organization
   - What exists vs. what needs creation

5. **API Credentials & Access**
   - What's already set up (11 Labs, YouTube, etc.)
   - What needs to be configured
   - Any existing integration code to reference

6. **Quality Standards**
   - Content quality guidelines for meditation videos
   - Voice quality standards
   - Visual style guidelines
   - Performance benchmarks

---

## Next Steps (After Information Gathering)

1. Design competitor research system
2. Build content gap analysis tools
3. Integrate content enhancement system
4. Set up 11 Labs voice synthesis
5. Create video assembly pipeline
6. Implement YouTube API integration
7. Build performance optimization system
8. Generate initial batch of videos

---

**Please review this document and provide the missing details so we can proceed with implementation.**
