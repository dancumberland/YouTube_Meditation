# Integration Guide - Systems from The Meaning Movement

This document describes the integrated systems copied from The Meaning Movement content project.

---

## Integrated Systems

### 1. Image Generation System

**Location**: Operations/ImageGeneration/

**Purpose**: Generate cover images and thumbnails for meditation videos using Ideogram API.

**What it does**:
- Creates professional images in Harriet Drewe paper cutout illustration style
- Generates 16:9 images suitable for YouTube thumbnails  
- Uses Ideogram V3 API for high-quality results

**Usage**:
```python
from Operations.ImageGeneration.Tools.ideogram_api import generate_image

result = generate_image(
    prompt="[Meditation scene description]",
    aspect_ratio="16x9",
    style_type="DESIGN",
    model="V3_TURBO",
    output_filename="meditation_cover"
)
```

**Requirements**:
- Ideogram API key (set in .env)
- Python packages: ideogram-python

**Cost**: ~$0.03-0.09 per image

---

### 2. Competitor Analysis System

**Location**: Operations/CompetitorAnalysis/

**Purpose**: Analyze competitor meditation videos to find patterns and opportunities.

**Usage**:
```python
# Analyze competitor videos
python Operations/CompetitorAnalysis/competitor_analyzer.py --url [youtube_url]
```

**Requirements**:
- Python packages: yt-dlp, beautifulsoup4, pandas
- Potentially DataforSEO API for keyword research

---

### 3. Brand Voice Reference

**Location**: ClientData/BrandVoice/

**Purpose**: Reference brand voice patterns (originally for The Meaning Movement, adapt for meditation context).

Review when creating meditation scripts to ensure:
- Consistent, calming voice
- Appropriate pacing
- Effective meditation language patterns

---

### 4. Pipeline Structure

**Location**: Pipeline/

**Purpose**: Content pipeline workflow and agent system reference.

Reference `Pipeline/00-FLOW.md` to understand systematic content creation workflow.

---

### 5. Tools & Utilities

**Location**: tools/

**Purpose**: CLI tools and utilities for content management.

```bash
# Example: Use pipeline CLI for batch operations
python tools/pipeline_cli.py --help
```

---


### 6. YouTube Transcript Analysis System

**Location**: Operations/TranscriptAnalysis/

**Purpose**: Download and analyze YouTube meditation video transcripts to extract voice patterns and meditation-specific language.

**What it does**:
- Downloads transcripts from YouTube meditation videos (SRT format)
- Analyzes calming phrases, meditation instructions, and pacing patterns
- Extracts repetitive patterns (meditation anchors)
- Generates voice pattern reports

**Usage**:
```bash
# Download a meditation video transcript
cd ~/YouTube_Meditation
source venv/bin/activate
python Operations/TranscriptAnalysis/Tools/download_youtube_transcript.py "https://www.youtube.com/watch?v=VIDEO_ID"

# Analyze all downloaded transcripts
python Operations/TranscriptAnalysis/Tools/analyze_meditation_voice.py
```

**What it extracts**:
- Calming phrases (breathing, release, awareness, visualization)
- Meditation instructions (focus, breath guidance, mind-wandering handling)
- Repetitive patterns (phrases that repeat as anchors)
- Pacing analysis (slow pacing words, breath references, present moment language)

**Output**: Detailed markdown report in `Operations/TranscriptAnalysis/Data/analysis_output/meditation_voice_analysis.md`

**Requirements**:
- yt-dlp (already in requirements.txt)
- Python pathlib, re, collections (standard library)

**Use case**: Build meditation-specific voice patterns by analyzing successful meditation videos from competitors. Use extracted patterns to guide script writing and ensure consistent, calming voice across your meditation content.

---

## Setup Instructions

### 1. Install Dependencies

```bash
cd ~/YouTube_Meditation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure API Keys

Copy .env.example to .env and add your API keys:

```bash
cp .env.example .env
nano .env
```

Required keys:
- IDEOGRAM_API_KEY - For image generation
- ELEVEN_LABS_API_KEY - For voice synthesis
- YOUTUBE_API_KEY - For YouTube uploads
- DATAFORSEO_LOGIN / DATAFORSEO_PASSWORD - For competitor research (optional)

### 3. Test Image Generation

```python
# Test ideogram image generation
from Operations.ImageGeneration.Tools.ideogram_api import generate_image

result = generate_image(
    prompt="Peaceful meditation scene with mountains at sunset, paper cutout art style",
    aspect_ratio="16x9",
    style_type="DESIGN",
    model="V3_TURBO",
    output_filename="test_meditation"
)
```

---

## Adapting for Meditation Content

### Image Generation

**Original**: Harriet Drewe paper cutout art for blog posts
**Adaptation**: Use same style for calming meditation visuals

**Prompts should include**:
- Meditation themes (peaceful, calm, serene)
- Relevant imagery (nature, abstract, celestial)
- Color palettes (blues, purples, warm earth tones)
- Paper cutout art style direction

### Voice Patterns

**Original**: Dan Cumberland's blog voice
**Adaptation**: Calm, soothing meditation voice

**Focus on**:
- Slow, measured pacing
- Calming, gentle tone
- Repetitive, hypnotic patterns
- Positive, reassuring language

---

## Integration with PROJECT_REQUIREMENTS.md

These integrated systems address several items from the requirements:

| Requirement | System | Status |
|-------------|--------|--------|
| Image Generation | Operations/ImageGeneration/ | Ready |
| Content Enhancement | Operations/VoiceEnrichment/ | Reference available |
| Competitor Research | Operations/CompetitorAnalysis/ | Tool available |
| Pipeline Workflow | Pipeline/ | Reference model |
| Transcript Analysis | Operations/TranscriptAnalysis/ | Ready |
| Voice Synthesis | - | Needs 11 Labs integration |
| YouTube API | - | Needs implementation |
| Music System | - | Needs Suno or alternative |

---

## Next Steps

1. Set up 11 Labs integration for voice synthesis
2. Implement YouTube API for automated uploading
3. Add music system (Suno or music library)
4. Create meditation-specific templates based on Pipeline patterns
5. Build video assembly pipeline combining image + voice + music
6. Develop competitor research workflow using existing tools
7. Test end-to-end pipeline with one meditation video

---


## Questions / Support

See PROJECT_REQUIREMENTS.md for open questions and information gaps.
## DataforSEO MCP Setup

DataforSEO MCP server is now configured on the VPS and ready to use once you add your API credentials.

### Current Status

✅ MCP server installed and configured globally for Claude Code
⚠️ Requires API credentials to function

### Add Your Credentials

**Step 1: Get Your DataforSEO API Credentials**

1. Visit https://app.dataforseo.com/api-access
2. Copy your API login (username) and password

**Step 2: Update the MCP Server Configuration**

On the VPS, edit the Claude Code configuration:

```bash
# Connect to VPS
ssh vps

# Edit the Claude configuration
nano /home/claude/.claude.json
```

Find the `dfs-mcp` section and replace the placeholder credentials:

```json
"dfs-mcp": {
  "type": "stdio",
  "command": "npx",
  "args": [
    "-y",
    "dataforseo-mcp-server"
  ],
  "env": {
    "DATAFORSEO_USERNAME": "your_actual_username",
    "DATAFORSEO_PASSWORD": "your_actual_password"
  }
}
```

**Step 3: Test the Connection**

```bash
# Switch to claude user
su - claude

# Test the MCP connection
claude mcp test dfs-mcp
```

You should see a success message indicating the DataforSEO API is accessible.

### Usage in Claude Code

Once configured, the DataforSEO MCP provides tools for:
- SERP analysis (search engine results)
- Keyword research and difficulty scores
- Competitor analysis
- Backlink data
- On-page SEO metrics
- Domain analytics

Use these tools during Claude Code sessions for competitor research and content gap analysis.

### Troubleshooting

**Connection Failed:**
- Verify credentials are correct (no extra spaces)
- Ensure you have an active DataforSEO subscription
- Check API access at https://app.dataforseo.com/api-access

**"No such MCP server" error:**
- Ensure you're running as the `claude` user when using Claude Code
- Verify the MCP server is listed with `claude mcp list`

---
