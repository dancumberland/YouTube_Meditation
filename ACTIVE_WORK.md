# Active Work

**Last Updated**: 2026-01-31
**Session**: Pipeline restructure + story database

---

## In Progress

Working on: 2nd script complete, ready for review
Key files: `scripts/drafts/260201_manifestation_5min_todays_win_v2.md`
Current step: Done -- Quality Gate PASS 8/8, awaiting user review

## Completed Today
- Created story database (`data/stories.json`) with 13 cataloged stories + 7% dynamic cap
- Created story usage log (`data/story_usage_log.json`) backfilled with first script
- Cached manifestation playbook (`research/timing/pipeline/playbooks/manifestation.md`)
- Deprecated Agent 1A (replaced by story database)
- Updated Agent 1B prompt for theme caching
- Rewrote Agent 2 prompt: shorter openings (3-9 sentences), story frames not teaches
- Updated Agent 5 prompt: story cap validation + adjusted opening timing
- Rewrote Orchestration Guide for new pipeline flow
- Updated CLAUDE.md pipeline docs
- Ran first script pipeline: "Manifest Today's Win" (5-min manifestation, PASS)

## Context
- Pipeline v2: Story DB → Playbook cache → Write (2+3+4) → Validate (5) → Log
- Agent 1A deprecated, 1B cached per theme
- Opening tone shift: less lesson-y, story frames not teaches
- Story 7% cap: dynamic based on max(200 planned, actual produced)

## Next Up
- Run second script to test new pipeline flow
- Create sleep and gratitude playbooks (Agent 1B, one-time each)
- Set up 11 Labs API for voice generation
- Create additional stories for database (to avoid hitting 7% cap early)

---

## Progress

### Completed This Session
- [x] Installed Claude Code template
- [x] Customized CLAUDE.md with project details
- [x] Created PROJECT_REQUIREMENTS.md with questions
- [x] Received integrated systems from The Meaning Movement
- [x] Reviewed Pipeline/00-FLOW.md (9-agent content system)
- [x] Reviewed INTEGRATION_GUIDE.md
- [x] Reviewed VPS_SETUP.md
- [x] Reviewed Ideogram API integration
- [x] Reviewed Brand Voice system architecture
- [x] Created comprehensive SYSTEMS_OVERVIEW.md
- [x] Conducted deep competitor research on YouTube meditation content
- [x] Created RESEARCH_SUMMARY.md with market analysis and key findings
- [x] Created CONSOLIDATED_PATTERNS.md with universal success patterns
- [x] Created manifestation/cover_analysis.md with detailed thumbnail analysis
- [x] Created manifestation/title_patterns.md with title optimization formulas
- [x] **Completed deep research: YouTube download methods**
  - Created research/timing/DOWNLOAD_SOLUTIONS.md (comprehensive guide)
  - Created research/timing/DOWNLOAD_RESEARCH_PROGRESS.md (hypothesis testing)
  - Tested 5 competing hypotheses using deep-research-v2 methodology
  - **Recommended solution**: youtube-transcript-api on local machine (free, simple)
  - Alternative for VPS: youtube-transcript-api + Webshare proxy (~$4.50/GB)
  - Identified why yt-dlp failed: VPS datacenter IPs blocked by YouTube
- [x] **Completed timing analysis on 4 meditation videos**
  - Modified analyze_timing.py to support JSON transcripts (youtube-transcript-api format)
  - Analyzed 4 videos: 5min manifestation, 10min gratitude, 10min manifestation, 30min sleep
  - Generated TIMING_REPORT.md with comprehensive patterns
  - Key findings: 48 WPM average (vs 125-150 normal), 2.7s avg pause, 25% silence
  - Manifestation: 54-56 WPM, Sleep: 37.6 WPM (much slower)
- [x] **Wrote first meditation script with PROPER humanization**
  - Initial draft: Generic AI voice (FAILED)
  - User feedback: "Too AI-generic"
  - Rewrite: Used Dan's ACTUAL voice patterns from ClientData/BrandVoice/
  - Applied humanization: specific story, contractions, em-dashes, parentheticals, burstiness
  - Created: scripts/drafts/260125_manifestation_10min_abundance.md
- [x] **Updated pipeline with humanization requirements**
  - Added Step 2.5 to SCRIPT_WRITING_GUIDE.md (critical humanization patterns)
  - Updated Tier 2 quality checklist (voice & humanization checks)
  - Created AI_DETECTION_KILLER_CHECKLIST.md (pre-publication validation)
  - Pipeline now enforces: specific stories, contractions, em-dashes, Both/And, burstiness

### Completed This Session
- [x] **Created complete automation architecture document**
  - Location: research/automation/COMPLETE_AUTOMATION_ARCHITECTURE.md
  - 8-agent system with full code implementation
  - Error handling, checkpointing, and recovery
  - Batch processing architecture (10-20 videos at once)
  - VPS deployment guide (step-by-step)
  - Cost analysis ($51-63/month base cost)
  - CLI interface with examples
  - State tracking and file management
  - Production-ready Python code skeletons
- [x] **Completed comprehensive API research**
  - Suno API Integration: research/audio/api/SUNO_API_INTEGRATION.md
    - No official API (unofficial providers only)
    - Cost: $0.01-$0.04 per track
    - Recommendation: Build reusable library (30-50 tracks)
    - Complete Python implementation with error handling
  - YouTube Upload API: research/youtube/YOUTUBE_UPLOAD_API.md
    - OAuth 2.0 authentication (service accounts don't work)
    - Resumable upload protocol for large files
    - Quota: 1,600 units per upload (~6 videos/day default)
    - Complete upload automation with retry logic
  - YouTube Analytics & A/B Testing: research/youtube/YOUTUBE_ANALYTICS_AB_TESTING.md
    - Analytics API for CTR, watch time, retention metrics
    - Native A/B testing (rolled out 2025, 3 variations, 14 days)
    - Automated optimization pipeline design
    - Statistical significance calculators
  - Complete Automation Architecture: research/automation/COMPLETE_AUTOMATION_ARCHITECTURE.md
    - 8-agent system (Researcher → Script → Voice → Mix → Video → Upload → Analytics → Optimize)
    - Production-ready code with CLI interface
    - VPS deployment guide
    - Cost: $51-63/month base, $0.94/video
- [x] **Researched 11 Labs voice options WITHOUT personal cloning**
  - Location: research/audio/VOICE_OPTIONS_WITHOUT_CLONING.md
  - Pre-made Voice Library: Thousands of PVCs from professional voice actors
  - Voice Design: Create synthetic voices from text prompts
  - Default Voices: Pre-built high-quality voices (Thomas, Rachel, Sarah)
  - **Recommended:** Pre-made Library - use "Erin" (best for meditation)
  - Commercial licensing: Full rights with $5+ plans (no attribution required)
  - Cost analysis: Pro plan ($99/mo) supports 50 videos at 10 min each
  - Quality comparison: PVC > Voice Design > Default for meditation
  - Step-by-step Voice Design guide with meditation prompt examples
  - Decision eliminated need for personal voice cloning

### In Progress
- [ ] Set up Suno AI account ($10/month Pro) for background music
- [ ] Install production dependencies (ffmpeg, pydub, elevenlabs SDK)
- [ ] Generate test audio with 11 Labs
- [ ] Test timing by reading script aloud

### Recently Completed
- [x] Deep competitor research (manifestation, sleep, gratitude meditations)
  - Researched top performers across all three themes
  - Analyzed cover images, titles, scripts, performance patterns
  - Created comprehensive documentation with actionable insights

### Up Next
- [ ] **Set up audio production tools**
  - Create 11 Labs account (Pro plan $99/month for 50+ videos)
  - Browse Voice Library and test "Erin" voice (recommended for meditation)
  - Alternative: Test Voice Design with custom meditation prompts
  - Create Suno AI account (Pro plan $10/month)
  - Get API keys and add to .env file
- [ ] **Generate first test meditation**
  - Use scripts/drafts/260125_manifestation_10min_abundance.md
  - Generate voice with 11 Labs (using Erin from Voice Library)
  - Generate background music with Suno AI
  - Mix audio (voice + music) with PyDub
  - Create video with FFmpeg
  - Upload test to YouTube (unlisted)
- [ ] Install production dependencies: ffmpeg, pydub, elevenlabs, google-api-python-client
- [ ] Test image generation with meditation prompts

---

## Blockers

**Need API Keys** (user to provide):
- IDEOGRAM_API_KEY - For image generation
- ELEVEN_LABS_API_KEY - For voice synthesis
- YOUTUBE_API_KEY - For video uploads
- SUNO_API_KEY - For music generation (optional)

---

## Context for Next Session

### Key Decisions Made
- Use Ideogram V3 API for image generation (paper cutout style)
- Adapt 9-agent content pipeline from blog posts to meditation scripts
- Use 11 Labs for voice synthesis (**Pre-made Voice Library recommended** - no personal cloning needed)
- Target 3 themes (manifestation, sleep, gratitude) × 5 lengths
- **Use youtube-transcript-api for transcript extraction** (local: free, VPS: Webshare proxy)
- **Music: Hybrid approach - Suno AI Pro ($10/mo) + Epidemic Sound ($12/mo) = $22/mo**
- **Voice: 11 Labs Pro plan ($99/mo) using "Erin" from Voice Library** (highest quality for meditation)
- **Alternative Voice: Voice Design for custom created voices** (no cloning required)
- **Video Assembly: PyDub for mixing + FFmpeg for video creation**
- **Timing Control: Post-processing with pydub (insert precise pauses after generation)**

### Important Discoveries
- Complete content pipeline system already built and tested
- Image generation system ready to use immediately
- Brand voice system provides framework for meditation voice adaptation
- Competitor analysis tools already available
- All Python dependencies identified in requirements.txt
- **YouTube blocks VPS datacenter IPs** - requires proxies or local extraction
- **youtube-transcript-api works reliably** - active in 2026, provides timestamps
- **Official YouTube API requires video owner permission** - not usable for competitor research

### Systems Ready to Use
- ✅ Image Generation (Ideogram V3 API)
- ✅ 9-Agent Content Pipeline Architecture
- ✅ Brand Voice Reference System
- ✅ Competitor Analysis Tools
- ✅ VPS Development Environment

### Commands/Patterns Used
```bash
# Activate Python environment
cd ~/YouTube_Meditation
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Generate image (when API key ready)
python Operations/ImageGeneration/Tools/ideogram_api.py
```

---

## Active Instances

<!-- For multi-instance coordination -->

| Instance | Task Focus | Files Claimed | Started |
|----------|-----------|---------------|---------|
| [none active] | - | - | - |

---

## Recent Session Log

| Date | Session | Summary |
|------|---------|---------|
| [YYMMDD] | [brief-name] | [1-sentence summary] |

---

<!--
USAGE NOTES:
- Update this file BEFORE using /clear
- Each Claude instance should claim files in Active Instances
- This file is the source of truth for task state
- Run /sync-state to update from conversation context
- Run /catchup to reload this file into context
-->
