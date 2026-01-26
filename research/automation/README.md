# Automation Architecture - Quick Reference

**Created:** 2026-01-26
**Status:** Production Ready

---

## What's Here

This directory contains the complete automation architecture for the meditation YouTube channel.

### Key Documents

1. **COMPLETE_AUTOMATION_ARCHITECTURE.md** (Main Document)
   - Complete 8-agent system design
   - Full Python implementation examples
   - Error handling and recovery
   - Batch processing architecture
   - VPS deployment guide
   - Cost analysis and ROI

---

## Quick Start

### 1. Review the Architecture
```bash
# Read the complete architecture document
cat COMPLETE_AUTOMATION_ARCHITECTURE.md | less
```

### 2. Understand the Flow
```
Research → Script → Voice → Audio Mix → Video → Upload → Analytics → Optimize
```

### 3. Key Components

**8 Agents:**
1. Researcher - Competitor analysis
2. Script Writer - Dan's voice + timing
3. Voice Generator - 11 Labs API
4. Audio Mixer - Voice + music mixing
5. Video Creator - Image + audio → MP4
6. YouTube Publisher - Upload + metadata
7. Analytics Monitor - Performance tracking
8. Optimizer - A/B testing

**Infrastructure:**
- Checkpoint system (error recovery)
- Batch processor (10-20 videos)
- State manager (JSON tracking)
- CLI interface (easy control)

---

## Production Costs

**Monthly Base:** $51-63
- 11 Labs Creator: $11
- Suno AI Pro: $10
- Ideogram: ~$5
- VPS (4GB): $24

**Per Video:** ~$0.94
- Voice: $0.46
- Music: $0.40
- Image: $0.08

---

## Next Steps

### Phase 1: Setup (Week 1)
- [ ] Set up API keys (11 Labs, Ideogram, YouTube)
- [ ] Deploy to VPS
- [ ] Install dependencies
- [ ] Test single video creation

### Phase 2: Production (Week 2)
- [ ] Record Dan's voice samples (2-3 hours)
- [ ] Create Professional Voice Clone (11 Labs PVC)
- [ ] Generate initial batch (15 videos: 3 themes × 5 durations)
- [ ] Upload to YouTube (private for testing)

### Phase 3: Optimization (Week 3-4)
- [ ] Monitor performance (views, CTR, retention)
- [ ] Test title/thumbnail variants
- [ ] Optimize underperforming videos
- [ ] Publish best performers

### Phase 4: Automation (Month 2+)
- [ ] Schedule weekly batch jobs (cron)
- [ ] Automated analytics monitoring
- [ ] Continuous optimization
- [ ] Scale to 20-50 videos/month

---

## CLI Commands

```bash
# Create single video
python -m src.cli.main create-video --theme manifestation --duration 10

# Process batch
python -m src.cli.main batch --config config/batch_config.yaml

# Check status
python -m src.cli.main status manifestation_10min_v1

# List all videos
python -m src.cli.main list-videos

# Resume failed video
python -m src.cli.main resume manifestation_10min_v1 batch_001
```

---

## File Locations

### Scripts
- `scripts/raw/` - Input scripts
- `scripts/processed/` - Scripts with timing markers

### Audio
- `audio/voice/raw/` - Raw voice synthesis
- `audio/background/` - Music library
- `audio/final/` - Mixed audio (kept)

### Video
- `video/final/` - Published videos
- `images/covers/` - Cover images
- `images/thumbnails/` - Custom thumbnails

### State
- `data/state/production_state.json` - Main state
- `data/state/checkpoints/` - Error recovery
- `logs/` - All logs

---

## Monitoring

### Daily Checks
- [ ] Review production logs
- [ ] Verify batch jobs completed
- [ ] Check API quota usage

### Weekly Tasks
- [ ] Review video performance
- [ ] Update optimization queue
- [ ] Archive old files

### Monthly Tasks
- [ ] Analyze channel growth
- [ ] Review costs
- [ ] Update content strategy

---

## Support

**Issues?**
1. Check logs: `tail -f logs/production.log`
2. Review checkpoints: `ls data/state/checkpoints/`
3. Run health check: `python health_check.py`

**Need Help?**
- See main architecture document for detailed troubleshooting
- Review error logs: `logs/error.log`
- Check API status (11 Labs, YouTube, Ideogram)

---

## Production Timeline

**Week 1:** Setup and testing
**Week 2:** Initial batch (15 videos)
**Week 3-4:** Monitor and optimize
**Month 2+:** Automated weekly production

**Break-even:** Month 4-6
**Positive ROI:** Month 7+

---

**Last Updated:** 2026-01-26
**Maintained By:** YouTube Meditation Project
