# YouTube Download Research Progress

## Research Started
2026-01-25

## Competing Hypotheses

### H1: yt-dlp CAN work with proper configuration (cookies, auth, JavaScript runtime)
**Supporting evidence would include**:
- Recent 2026 GitHub issues showing successful bot bypass
- Specific yt-dlp flags or configurations that work
- Documentation on proper cookie/auth setup
- Success stories from users in 2026

**Refuting evidence would include**:
- YouTube has hardened bot detection making yt-dlp obsolete
- No working solutions in recent issues/discussions
- Developers acknowledging the tool no longer works reliably
- All advanced configurations still fail

### H2: Python library `youtube-transcript-api` works better than yt-dlp for transcript-only extraction
**Supporting evidence would include**:
- Active maintenance in 2026
- Recent successful usage examples
- Provides timestamped captions
- Bypasses bot protection by using different access method

**Refuting evidence would include**:
- Library no longer maintained
- Also blocked by YouTube's bot protection
- Doesn't provide timestamps
- Reports of failures in 2026

### H3: YouTube Data API v3 (official) is the most reliable method for caption access
**Supporting evidence would include**:
- Official API still provides caption endpoints
- Captions include timestamps
- No bot protection issues (authenticated API)
- Free tier sufficient for research purposes

**Refuting evidence would include**:
- Caption API endpoints deprecated or restricted
- Requires video owner permission
- No timestamp data available
- Prohibitive costs or rate limits

### H4: Third-party web services provide working transcript extraction
**Supporting evidence would include**:
- Services like downsub.com still operational in 2026
- Provide downloadable transcripts with timestamps
- Can be automated via API or scraping
- Free or low-cost

**Refuting evidence would include**:
- Services shut down or broken
- No timestamp data
- Cannot be automated
- Expensive or unreliable

### H5: Browser automation (Selenium/Playwright) can bypass bot protection
**Supporting evidence would include**:
- Headless browsers successfully download videos
- Can extract transcript from YouTube's UI
- Replicates human behavior enough to avoid detection
- Reasonable complexity to implement

**Refuting evidence would include**:
- YouTube detects headless browsers
- Overly complex for the use case
- Unreliable or slow
- Requires CAPTCHA solving

## Research Strategy

Testing each hypothesis through web research, prioritizing REFUTING evidence.

**Search Priority**:
1. H3 (Official API) - if it works, it's the most reliable
2. H2 (youtube-transcript-api) - simplest if it works
3. H1 (yt-dlp fixes) - already have it installed
4. H4 (Web services) - backup option
5. H5 (Browser automation) - last resort due to complexity

## Status

Phase 5: ANALYZE - Evidence Matrix Complete

---

## Evidence Matrix

| Evidence | H1 (yt-dlp) | H2 (youtube-transcript-api) | H3 (Official API) | H4 (Web Services) | H5 (Browser) | Diagnostic? |
|----------|-------------|----------------------------|-------------------|-------------------|--------------|-------------|
| Works on VPS/cloud without additional setup | -- | -- | - | + | - | Yes |
| Requires paid service | 0/+ | +/- | 0 | 0/+ | 0 | Yes |
| Provides timestamped data | ++ | ++ | ++ | ++ | + | No |
| Free tier available | ++ | ++ | -- | ++ | ++ | Yes |
| Active in 2026 | + | ++ | ++ | ++ | + | No |
| Works without video owner permission | ++ | ++ | -- | ++ | ++ | Yes |
| Easy to automate | + | ++ | + | + | - | Yes |
| Requires proxies for VPS | + | + | 0 | 0 | 0 | Yes |
| Python library available | ++ | ++ | ++ | + | ++ | No |
| Built-in proxy support | - | ++ | 0 | - | - | Yes |

**Legend**: ++ strongly supports, + supports, 0 neutral, - refutes, -- strongly refutes

---

## Hypothesis Verdicts

### H1: yt-dlp CAN work with proper configuration
**VERDICT: PARTIALLY SUPPORTED**
- Can work with `--cookies-from-browser chrome` (requires GUI browser)
- Can work with residential rotating proxies (costs money)
- On VPS/cloud: IP reputation issues make it unreliable without proxies
- **Blocker**: Cookies require same IP as browser (impractical for headless VPS)

### H2: youtube-transcript-api works better for transcript-only
**VERDICT: STRONGLY SUPPORTED**
- Active library, maintained in 2026
- Returns timestamps in clean format (start, duration, text)
- Built-in Webshare proxy support for VPS deployment
- Works locally without any setup
- **Free alternative**: Tor proxy for local development
- **VPS solution**: Webshare residential proxies (~$4.50/GB)

### H3: YouTube Data API v3 (official) is most reliable
**VERDICT: REFUTED**
- **Critical flaw**: Requires video owner permission
- Cannot download captions from other people's videos
- OAuth 2.0 authentication required
- Not suitable for competitor research

### H4: Third-party web services provide working extraction
**VERDICT: SUPPORTED**
- DownSub.com and SaveSubs.com still working in 2026
- Free to use, support SRT/VTT/TXT formats with timestamps
- Commercial APIs available (youtube-transcript.io, Supadata, etc.)
- Can be automated for bulk downloads
- Good for one-off or small batch downloads

### H5: Browser automation can bypass bot protection
**VERDICT: PARTIALLY REFUTED**
- Stealth techniques exist but are complex
- Arms race with detection systems
- Requires constant maintenance
- Overkill for transcript extraction
- Not recommended for this use case

---

## Key Findings Summary

1. **Best Free Solution (Local)**: `youtube-transcript-api` with Tor proxy
2. **Best Paid Solution (VPS)**: `youtube-transcript-api` with Webshare residential proxies
3. **Best Manual Solution**: DownSub.com or SaveSubs.com for small batches
4. **Not Recommended**: Official YouTube API (requires video ownership), Browser automation (too complex)
5. **yt-dlp Status**: Can work but requires either GUI browser for cookies OR paid proxies
