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

## DataforSEO MCP Setup (TODO)

DataforSEO MCP is not yet configured on the VPS. To add it:

1. Find or create DataforSEO MCP server
2. Add to .mcp.json in project root
3. Configure with DataforSEO credentials
4. Use for keyword research and content gap analysis

---

## Questions / Support

See PROJECT_REQUIREMENTS.md for open questions and information gaps.
