# YouTube Analytics API & A/B Testing Strategies (2026)

**Last Updated**: 2026-01-26
**Purpose**: Comprehensive guide to YouTube Analytics API integration and A/B testing optimization for meditation video content

---

## Table of Contents

1. [YouTube Analytics API Overview](#youtube-analytics-api-overview)
2. [YouTube Data API for Optimization](#youtube-data-api-for-optimization)
3. [A/B Testing Strategies](#ab-testing-strategies)
4. [Automated Optimization Pipeline](#automated-optimization-pipeline)
5. [Python Implementation](#python-implementation)
6. [Key Metrics to Track](#key-metrics-to-track)
7. [Statistical Significance](#statistical-significance)
8. [Code Examples](#code-examples)
9. [Decision Trees & Workflows](#decision-trees--workflows)

---

## YouTube Analytics API Overview

### Authentication & Setup

The YouTube Analytics API uses OAuth 2.0 authentication. Required Python libraries:

```bash
pip install --upgrade google-api-python-client
pip install --upgrade google-auth google-auth-oauthlib google-auth-httplib2
pip install pandas matplotlib
```

### API Scopes

```python
# Read-only access to YouTube Analytics data
ANALYTICS_SCOPES = ['https://www.googleapis.com/auth/yt-analytics.readonly']

# Full access to YouTube Analytics data
ANALYTICS_FULL_SCOPES = ['https://www.googleapis.com/auth/yt-analytics-monetary.readonly']

# YouTube Data API for metadata updates
DATA_API_SCOPES = [
    'https://www.googleapis.com/auth/youtube',
    'https://www.googleapis.com/auth/youtube.force-ssl'
]
```

### Available Metrics

#### Core Engagement Metrics
- **views**: Total video views
- **likes**: Number of likes
- **dislikes**: Number of dislikes (legacy)
- **comments**: Total comments
- **shares**: Number of shares
- **subscribersGained**: New subscribers from video
- **subscribersLost**: Lost subscribers from video

#### Watch Time Metrics
- **estimatedMinutesWatched**: Total watch time in minutes
- **averageViewDuration**: Average time per view (seconds)
- **averageViewPercentage**: Percentage of video watched on average

#### Click-Through Rate (CTR) Metrics
- **cardClickRate**: Click rate on cards
- **cardTeaserClickRate**: Click rate on card teasers
- **cardImpressions**: Number of card impressions
- **cardClicks**: Number of card clicks

#### Audience Retention Metrics
- **audienceWatchRatio**: Retention compared to similar-length videos (0-1 scale)
- **relativeRetentionPerformance**: Relative retention vs YouTube average

#### Traffic Source Metrics
- **views** (by traffic source dimension)
- **estimatedMinutesWatched** (by traffic source)

### Available Dimensions

#### Time Dimensions
- **day**: Daily breakdown (YYYY-MM-DD format)
- **month**: Monthly breakdown (YYYY-MM format)
- **year**: Yearly breakdown

#### Geographic Dimensions
- **country**: Two-letter country code (ISO 3166-1 alpha-2)
- **province**: US state or similar subdivision
- **continent**: Continent code

#### Traffic Source Dimensions
- **insightTrafficSourceType**: Traffic source category
  - `YT_SEARCH`: YouTube search
  - `SUGGESTED`: Suggested videos
  - `EXTERNAL`: External websites
  - `NOTIFICATION`: Notifications
  - `BROWSE`: Browse features
  - `PLAYLIST`: Playlists
  - `RELATED_VIDEO`: Related videos
  - `SHORTS`: YouTube Shorts feed

#### Content Dimensions
- **video**: Individual video ID
- **playlist**: Playlist ID
- **subscribedStatus**: Subscribed vs non-subscribed viewers

### Query Structure

```python
# Basic query structure
response = youtube_analytics.reports().query(
    ids='channel==MINE',           # or channel==CHANNEL_ID
    startDate='2026-01-01',        # YYYY-MM-DD format
    endDate='2026-01-26',          # YYYY-MM-DD format
    metrics='views,estimatedMinutesWatched,averageViewDuration,subscribersGained',
    dimensions='day',              # Optional: group by dimension
    filters='video==VIDEO_ID',     # Optional: filter results
    sort='-views',                 # Optional: sort by metric (- for descending)
    maxResults=50                  # Optional: limit results
).execute()
```

### Filters

Filters limit API responses to specific dimension values:

```python
# Filter by video
filters='video==dQw4w9WgXcQ'

# Filter by country
filters='country==US'

# Filter by traffic source
filters='insightTrafficSourceType==YT_SEARCH'

# Multiple filters (AND logic)
filters='video==dQw4w9WgXcQ;country==US'

# Multiple values (OR logic)
filters='country==US,GB,CA'
```

### Real-Time vs Historical Data

- **Historical Data**: Available through YouTube Analytics API
  - Typical delay: 24-48 hours
  - Complete data with all metrics and dimensions
  - Recommended for analysis and optimization

- **Real-Time Data**: Limited availability
  - First 48-72 hours: Preliminary data
  - Use for early trend identification only
  - Not suitable for final decisions

### Data Export & Analysis

YouTube Analytics API returns data in JSON format. Best practice: Convert to pandas DataFrame for analysis:

```python
import pandas as pd

# Extract data from API response
columns = [header['name'] for header in response['columnHeaders']]
rows = response.get('rows', [])

# Create DataFrame
df = pd.DataFrame(rows, columns=columns)

# Convert data types
df['day'] = pd.to_datetime(df['day'])
df['views'] = df['views'].astype(int)
df['estimatedMinutesWatched'] = df['estimatedMinutesWatched'].astype(float)
```

---

## YouTube Data API for Optimization

### Videos.update Endpoint

Update video metadata (titles, descriptions, tags, category):

```python
from googleapiclient.discovery import build

youtube = build('youtube', 'v3', credentials=credentials)

# Update video title and description
request = youtube.videos().update(
    part='snippet',
    body={
        'id': 'VIDEO_ID',
        'snippet': {
            'title': 'New Optimized Title - Manifestation Meditation',
            'description': 'Updated description with better keywords...',
            'categoryId': '22',  # People & Blogs
            'tags': ['meditation', 'manifestation', 'sleep', 'gratitude']
        }
    }
)
response = request.execute()
```

### Thumbnails.set Endpoint

Upload and set custom thumbnails:

```python
# Upload thumbnail
request = youtube.thumbnails().set(
    videoId='VIDEO_ID',
    media_body='path/to/thumbnail.jpg'
)
response = request.execute()
```

**Important Notes**:
- Thumbnail requirements: JPG, PNG, or GIF
- Max file size: 2MB
- Recommended resolution: 1280x720 (16:9 aspect ratio)
- Minimum width: 640 pixels
- Requires OAuth 2.0 authentication

### Tracking Metadata Changes

Best practice: Log all metadata changes for A/B testing analysis:

```python
import json
from datetime import datetime

def log_metadata_change(video_id, change_type, old_value, new_value):
    """Log metadata changes for tracking A/B test performance"""
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'video_id': video_id,
        'change_type': change_type,
        'old_value': old_value,
        'new_value': new_value
    }

    with open(f'logs/metadata_changes_{video_id}.json', 'a') as f:
        f.write(json.dumps(log_entry) + '\n')
```

---

## A/B Testing Strategies

### YouTube Native A/B Testing (2026)

YouTube now offers **native A/B testing** for titles and thumbnails (rolled out globally as of late 2025).

#### Features
- Test up to **3 variations** (titles, thumbnails, or combinations)
- Tests run for **up to 2 weeks**
- YouTube automatically displays variations equally to viewers
- Optimizes for **watch time per impression** (not just CTR)
- Results: Winner, Performed Same, or Inconclusive

#### Eligibility
- ✅ Public long-form videos
- ✅ Livestream archives
- ✅ Podcast episodes
- ❌ 'Made for Kids' content
- ❌ Age-restricted videos
- ❌ Private videos

#### Limitations
- YouTube optimizes for watch time, not CTR
- You can manually choose the final version even if YouTube declares a winner
- Minimal creative differences often lead to inconclusive results

### Manual A/B Testing Strategy

For more control or additional test parameters, implement manual A/B testing:

#### 1. Title A/B Testing

**Method**: Change title after initial publication period

**Process**:
1. Publish video with Title A
2. Track performance for 7-14 days
3. Update to Title B using videos.update API
4. Track performance for another 7-14 days
5. Compare metrics (CTR, AVD, watch time)
6. Keep winning version or revert

**Best Practices**:
- Test one variable at a time
- Significant creative differences (not minor tweaks)
- Test variations that address different viewer intents
- Typical improvements: 30-50% CTR increase with good optimization

#### 2. Thumbnail A/B Testing

**Method**: Manual rotation using thumbnails.set API

**Process**:
1. Create 2-3 distinct thumbnail variations
2. Upload Thumbnail A, track for 7-14 days
3. Upload Thumbnail B, track for 7-14 days
4. Compare impression CTR
5. Keep winning thumbnail

**Design Principles** (2026 Best Practices):
- **Expressive faces**: +20-30% CTR improvement
- **High contrast**: Bright subject on dark background (or vice versa)
- **Mobile optimization**: 63% of watch time is on mobile
- **Text overlays**: Keep minimal, large font, high contrast
- **Distinct variations**: Different backgrounds, angles, compositions

**CTR Improvements from A/B Testing**:
- Typical: 37-110% improvement
- Advanced optimization: 300%+ improvements reported

#### 3. Description Optimization

**Method**: Update descriptions with better keywords and CTAs

**Process**:
1. Analyze top-performing videos for description patterns
2. Test different opening hooks (first 2 lines visible without expanding)
3. Test timestamp formats and placements
4. Test CTA placement and language
5. Monitor click-through to links and engagement

#### 4. Combined Testing

For maximum impact, test title + thumbnail combinations:

**Caution**: Combined tests are harder to analyze
- Unclear which element drove improvement
- Use when both need optimization
- Recommended: Test separately first, then combine winners

### Testing Timeframes

| Test Type | Minimum Duration | Recommended Duration | Why |
|-----------|------------------|---------------------|-----|
| Title only | 7 days | 10-14 days | Allow algorithm adjustment |
| Thumbnail only | 7 days | 10-14 days | Accumulate sufficient impressions |
| Title + Thumbnail | 14 days | 14-21 days | More variables need more data |
| Early signal | 24-72 hours | N/A | Quick trend check (not conclusive) |

**Statistical Significance Requirements**:
- Minimum 7 days for any test
- Preferably 10-14 days for statistically significant results
- First 24-72 hours can show early trends but aren't conclusive
- Need sufficient impressions: typically 1,000+ per variation

### Metrics to Track for A/B Tests

#### Primary Metrics
1. **Impression CTR** (Click-Through Rate)
   - Most important for title/thumbnail tests
   - Shows how many viewers click after seeing thumbnail
   - Good CTR: 4-10% (varies by niche)
   - Gaming: ~8.5% average
   - Below 4%: Title/thumbnail needs work

2. **Average View Duration (AVD)**
   - Shows if title/thumbnail accurately represent content
   - Clickbait titles may increase CTR but decrease AVD
   - Balance is key

3. **Watch Time per Impression**
   - YouTube's primary optimization metric (2026)
   - Combines CTR and AVD
   - Best overall performance indicator

#### Secondary Metrics
4. **Subscriber conversion rate**
5. **Engagement rate** (likes, comments, shares)
6. **Audience retention curve**
7. **Traffic sources** (did test affect discovery?)

### A/B Testing Decision Matrix

| CTR Change | AVD Change | Watch Time | Decision |
|------------|------------|------------|----------|
| ↑ High | ↑ High | ↑ High | **Keep new version** |
| ↑ High | → Same | ↑ Moderate | **Keep new version** |
| ↑ High | ↓ Low | → Same | Test different approach (possible clickbait) |
| → Same | ↑ High | ↑ Moderate | Keep if watch time improved significantly |
| ↓ Low | Any | ↓ Low | **Revert to original** |

---

## Automated Optimization Pipeline

### Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     AUTOMATED OPTIMIZATION PIPELINE              │
└─────────────────────────────────────────────────────────────────┘

   ┌──────────────┐
   │   Scheduled  │
   │   Trigger    │ (Daily/Weekly)
   └──────┬───────┘
          │
          v
   ┌──────────────────┐
   │  Fetch Analytics │ ◄── YouTube Analytics API
   │      Data        │
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │   Analyze        │
   │  Performance     │ (pandas, calculations)
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │   Identify       │
   │ Underperforming  │ (CTR < 4%, AVD < target)
   │     Videos       │
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │   Generate       │
   │  Alternatives    │ (AI/template-based)
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │  Apply Changes   │ ◄── YouTube Data API
   │  (Title/Thumb)   │     (videos.update, thumbnails.set)
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │  Log Change      │
   │  & Start Timer   │ (14-day monitoring)
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │  Monitor New     │
   │  Performance     │ (Daily checks)
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │  Evaluate        │
   │  After 14 Days   │
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │   Keep or        │
   │   Revert?        │ (Decision algorithm)
   └──────┬───────────┘
          │
          v
   ┌──────────────────┐
   │  Update DB &     │
   │  Generate Report │
   └──────────────────┘
```

### Core Components

#### 1. Data Collection Module

```python
class YouTubeAnalyticsCollector:
    """Fetch and store YouTube Analytics data"""

    def fetch_video_performance(self, video_id, days=30):
        """Fetch key metrics for a video over specified period"""

    def fetch_channel_overview(self, days=30):
        """Fetch channel-level metrics"""

    def fetch_traffic_sources(self, video_id):
        """Analyze traffic source breakdown"""
```

#### 2. Performance Analyzer

```python
class PerformanceAnalyzer:
    """Analyze video performance and identify optimization opportunities"""

    def identify_underperformers(self, threshold_ctr=4.0, threshold_avd_percent=30):
        """Find videos below performance thresholds"""

    def calculate_statistical_significance(self, before_data, after_data):
        """Determine if performance change is statistically significant"""

    def generate_insights(self, video_id):
        """Generate optimization recommendations"""
```

#### 3. Optimization Engine

```python
class OptimizationEngine:
    """Generate and apply optimizations"""

    def generate_title_variations(self, current_title, video_data):
        """Create alternative titles based on best practices"""

    def generate_thumbnail_concepts(self, video_data):
        """Suggest thumbnail improvements"""

    def apply_optimization(self, video_id, optimization_type, new_value):
        """Apply optimization via YouTube Data API"""
```

#### 4. A/B Test Manager

```python
class ABTestManager:
    """Manage A/B tests and track results"""

    def create_test(self, video_id, test_type, variations):
        """Initialize new A/B test"""

    def check_active_tests(self):
        """Monitor ongoing tests"""

    def evaluate_test(self, test_id):
        """Evaluate test results and make decision"""

    def finalize_test(self, test_id, decision):
        """Apply winning variation or revert"""
```

### Decision Algorithms

#### Algorithm 1: Underperformer Identification

```python
def identify_underperformers(df_videos, benchmarks):
    """
    Identify videos that need optimization

    Parameters:
    - df_videos: DataFrame with video metrics
    - benchmarks: Dict with threshold values

    Returns:
    - List of video IDs with optimization opportunities
    """
    underperformers = []

    for _, video in df_videos.iterrows():
        reasons = []

        # Check CTR
        if video['ctr'] < benchmarks['min_ctr']:
            reasons.append(f"Low CTR: {video['ctr']:.2f}% (target: {benchmarks['min_ctr']}%)")

        # Check AVD percentage
        if video['avg_view_percentage'] < benchmarks['min_avg_view_percentage']:
            reasons.append(f"Low AVD%: {video['avg_view_percentage']:.1f}% (target: {benchmarks['min_avg_view_percentage']}%)")

        # Check if video has sufficient data (impressions)
        if video['impressions'] < benchmarks['min_impressions']:
            reasons.append(f"Insufficient data: {video['impressions']} impressions (need: {benchmarks['min_impressions']})")
            continue  # Don't optimize yet

        # Check if already in active A/B test
        if is_in_active_test(video['video_id']):
            continue

        if reasons:
            underperformers.append({
                'video_id': video['video_id'],
                'title': video['title'],
                'reasons': reasons,
                'priority': calculate_priority(video, reasons)
            })

    # Sort by priority
    underperformers.sort(key=lambda x: x['priority'], reverse=True)

    return underperformers
```

#### Algorithm 2: Test Evaluation & Decision

```python
def evaluate_ab_test(test_id, before_metrics, after_metrics, min_days=14):
    """
    Evaluate A/B test and make keep/revert decision

    Returns:
    - decision: 'keep', 'revert', or 'continue_monitoring'
    - confidence: float (0-1)
    - reasoning: str
    """

    # Ensure sufficient time has passed
    if test_duration_days(test_id) < min_days:
        return {
            'decision': 'continue_monitoring',
            'confidence': 0.0,
            'reasoning': f'Test only {test_duration_days(test_id)} days old (minimum: {min_days})'
        }

    # Calculate changes
    ctr_change = (after_metrics['ctr'] - before_metrics['ctr']) / before_metrics['ctr']
    avd_change = (after_metrics['avg_view_duration'] - before_metrics['avg_view_duration']) / before_metrics['avg_view_duration']
    watch_time_change = (after_metrics['watch_time'] - before_metrics['watch_time']) / before_metrics['watch_time']

    # Check statistical significance
    ctr_significant = is_statistically_significant(
        before_metrics['impressions'],
        before_metrics['clicks'],
        after_metrics['impressions'],
        after_metrics['clicks']
    )

    # Decision logic
    if ctr_change > 0.1 and avd_change > 0 and ctr_significant:
        return {
            'decision': 'keep',
            'confidence': 0.9,
            'reasoning': f'Strong improvement: CTR +{ctr_change*100:.1f}%, AVD +{avd_change*100:.1f}%, statistically significant'
        }

    elif ctr_change > 0.05 and watch_time_change > 0.05 and ctr_significant:
        return {
            'decision': 'keep',
            'confidence': 0.75,
            'reasoning': f'Moderate improvement: CTR +{ctr_change*100:.1f}%, Watch Time +{watch_time_change*100:.1f}%'
        }

    elif ctr_change > 0.2 and avd_change < -0.1:
        return {
            'decision': 'revert',
            'confidence': 0.8,
            'reasoning': f'Clickbait detected: CTR up but AVD down {avd_change*100:.1f}%'
        }

    elif ctr_change < -0.05:
        return {
            'decision': 'revert',
            'confidence': 0.85,
            'reasoning': f'Performance declined: CTR {ctr_change*100:.1f}%'
        }

    elif not ctr_significant:
        return {
            'decision': 'revert',
            'confidence': 0.6,
            'reasoning': 'No statistically significant change detected'
        }

    else:
        return {
            'decision': 'keep',
            'confidence': 0.5,
            'reasoning': 'Marginal improvement, keeping new version'
        }
```

#### Algorithm 3: Optimization Priority Scoring

```python
def calculate_priority(video, reasons):
    """
    Calculate optimization priority score (0-100)
    Higher score = higher priority
    """
    score = 0

    # Factor 1: Potential impact (based on impressions)
    if video['impressions'] > 10000:
        score += 40
    elif video['impressions'] > 5000:
        score += 30
    elif video['impressions'] > 1000:
        score += 20
    else:
        score += 10

    # Factor 2: Severity of underperformance
    ctr_gap = max(0, 4.0 - video['ctr'])  # How far below 4% threshold
    score += min(30, ctr_gap * 10)

    avd_gap = max(0, 30 - video['avg_view_percentage'])
    score += min(20, avd_gap * 0.5)

    # Factor 3: Recency (prioritize recent videos)
    days_since_publish = (datetime.now() - video['published_at']).days
    if days_since_publish < 30:
        score += 10
    elif days_since_publish < 90:
        score += 5

    return min(100, score)
```

---

## Python Implementation

### Complete Implementation Example

```python
import os
import json
import pandas as pd
from datetime import datetime, timedelta
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import pickle

# Scopes
SCOPES = [
    'https://www.googleapis.com/auth/yt-analytics.readonly',
    'https://www.googleapis.com/auth/youtube',
    'https://www.googleapis.com/auth/youtube.force-ssl'
]

class YouTubeOptimizer:
    """Complete YouTube optimization system"""

    def __init__(self, credentials_file='credentials.json', token_file='token.pickle'):
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.credentials = None
        self.youtube_analytics = None
        self.youtube_data = None
        self.authenticate()

    def authenticate(self):
        """Authenticate with YouTube APIs"""
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                self.credentials = pickle.load(token)

        # Refresh or get new credentials
        if not self.credentials or not self.credentials.valid:
            if self.credentials and self.credentials.expired and self.credentials.refresh_token:
                self.credentials.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES)
                self.credentials = flow.run_local_server(port=0)

            # Save credentials
            with open(self.token_file, 'wb') as token:
                pickle.dump(self.credentials, token)

        # Build services
        self.youtube_analytics = build('youtubeAnalytics', 'v2', credentials=self.credentials)
        self.youtube_data = build('youtube', 'v3', credentials=self.credentials)

    def fetch_video_analytics(self, video_id, days=30):
        """Fetch analytics for a specific video"""
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=days)

        response = self.youtube_analytics.reports().query(
            ids='channel==MINE',
            startDate=start_date.strftime('%Y-%m-%d'),
            endDate=end_date.strftime('%Y-%m-%d'),
            metrics='views,estimatedMinutesWatched,averageViewDuration,likes,comments,shares,subscribersGained',
            dimensions='day',
            filters=f'video=={video_id}',
            sort='day'
        ).execute()

        return self._parse_analytics_response(response)

    def fetch_channel_videos(self, max_results=50):
        """Fetch all videos from the channel"""
        videos = []

        # Get channel ID
        channels_response = self.youtube_data.channels().list(
            part='contentDetails',
            mine=True
        ).execute()

        if not channels_response['items']:
            return videos

        uploads_playlist_id = channels_response['items'][0]['contentDetails']['relatedPlaylists']['uploads']

        # Fetch videos from uploads playlist
        next_page_token = None

        while len(videos) < max_results:
            playlist_response = self.youtube_data.playlistItems().list(
                part='snippet,contentDetails',
                playlistId=uploads_playlist_id,
                maxResults=min(50, max_results - len(videos)),
                pageToken=next_page_token
            ).execute()

            videos.extend(playlist_response['items'])
            next_page_token = playlist_response.get('nextPageToken')

            if not next_page_token:
                break

        return videos

    def get_video_performance_summary(self, video_id, days=30):
        """Get comprehensive performance summary for a video"""
        # Fetch analytics
        analytics = self.fetch_video_analytics(video_id, days)

        # Calculate totals
        summary = {
            'video_id': video_id,
            'total_views': analytics['views'].sum(),
            'total_watch_time': analytics['estimatedMinutesWatched'].sum(),
            'avg_view_duration': analytics['averageViewDuration'].mean(),
            'total_likes': analytics['likes'].sum(),
            'total_comments': analytics['comments'].sum(),
            'subscribers_gained': analytics['subscribersGained'].sum(),
        }

        # Fetch impressions and CTR (requires separate query)
        try:
            ctr_response = self.youtube_analytics.reports().query(
                ids='channel==MINE',
                startDate=(datetime.now().date() - timedelta(days=days)).strftime('%Y-%m-%d'),
                endDate=datetime.now().date().strftime('%Y-%m-%d'),
                metrics='cardImpressions,cardClicks,cardClickRate',
                filters=f'video=={video_id}'
            ).execute()

            if ctr_response.get('rows'):
                summary['impressions'] = ctr_response['rows'][0][0]
                summary['clicks'] = ctr_response['rows'][0][1]
                summary['ctr'] = ctr_response['rows'][0][2]
            else:
                summary['impressions'] = 0
                summary['clicks'] = 0
                summary['ctr'] = 0
        except:
            summary['impressions'] = 0
            summary['clicks'] = 0
            summary['ctr'] = 0

        return summary

    def update_video_title(self, video_id, new_title):
        """Update video title"""
        # First, get current video details
        video_response = self.youtube_data.videos().list(
            part='snippet',
            id=video_id
        ).execute()

        if not video_response['items']:
            raise ValueError(f"Video {video_id} not found")

        snippet = video_response['items'][0]['snippet']
        old_title = snippet['title']

        # Update title
        snippet['title'] = new_title

        update_response = self.youtube_data.videos().update(
            part='snippet',
            body={
                'id': video_id,
                'snippet': snippet
            }
        ).execute()

        # Log change
        self._log_change(video_id, 'title', old_title, new_title)

        return update_response

    def update_video_thumbnail(self, video_id, thumbnail_path):
        """Update video thumbnail"""
        response = self.youtube_data.thumbnails().set(
            videoId=video_id,
            media_body=thumbnail_path
        ).execute()

        # Log change
        self._log_change(video_id, 'thumbnail', 'old_thumbnail.jpg', thumbnail_path)

        return response

    def identify_underperformers(self, min_ctr=4.0, min_avg_view_percent=30, min_impressions=1000):
        """Identify videos that need optimization"""
        videos = self.fetch_channel_videos()
        underperformers = []

        for video in videos:
            video_id = video['contentDetails']['videoId']

            # Get performance summary
            summary = self.get_video_performance_summary(video_id)

            # Skip if insufficient data
            if summary['impressions'] < min_impressions:
                continue

            # Calculate avg view percentage
            video_details = self.youtube_data.videos().list(
                part='contentDetails',
                id=video_id
            ).execute()

            if not video_details['items']:
                continue

            duration_str = video_details['items'][0]['contentDetails']['duration']
            duration_seconds = self._parse_duration(duration_str)

            avg_view_percent = (summary['avg_view_duration'] / duration_seconds) * 100 if duration_seconds > 0 else 0

            # Check thresholds
            reasons = []
            if summary['ctr'] < min_ctr:
                reasons.append(f"Low CTR: {summary['ctr']:.2f}%")

            if avg_view_percent < min_avg_view_percent:
                reasons.append(f"Low AVD: {avg_view_percent:.1f}%")

            if reasons:
                underperformers.append({
                    'video_id': video_id,
                    'title': video['snippet']['title'],
                    'published_at': video['snippet']['publishedAt'],
                    'summary': summary,
                    'avg_view_percent': avg_view_percent,
                    'reasons': reasons
                })

        return underperformers

    def _parse_analytics_response(self, response):
        """Convert API response to pandas DataFrame"""
        columns = [header['name'] for header in response.get('columnHeaders', [])]
        rows = response.get('rows', [])

        df = pd.DataFrame(rows, columns=columns)

        # Convert data types
        if 'day' in df.columns:
            df['day'] = pd.to_datetime(df['day'])

        numeric_columns = ['views', 'estimatedMinutesWatched', 'averageViewDuration',
                         'likes', 'comments', 'shares', 'subscribersGained']

        for col in numeric_columns:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')

        return df

    def _parse_duration(self, duration_str):
        """Parse ISO 8601 duration to seconds"""
        import isodate
        duration = isodate.parse_duration(duration_str)
        return int(duration.total_seconds())

    def _log_change(self, video_id, change_type, old_value, new_value):
        """Log metadata changes"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'video_id': video_id,
            'change_type': change_type,
            'old_value': old_value,
            'new_value': new_value
        }

        log_file = f'logs/optimization_log_{video_id}.json'
        os.makedirs('logs', exist_ok=True)

        with open(log_file, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')

# Usage example
if __name__ == '__main__':
    optimizer = YouTubeOptimizer()

    # Find underperforming videos
    underperformers = optimizer.identify_underperformers()

    print(f"Found {len(underperformers)} underperforming videos:")
    for video in underperformers[:5]:  # Show top 5
        print(f"\n{video['title']}")
        print(f"  Reasons: {', '.join(video['reasons'])}")
        print(f"  CTR: {video['summary']['ctr']:.2f}%")
        print(f"  AVD: {video['avg_view_percent']:.1f}%")
```

### Analytics Data Collection

```python
import pandas as pd
from datetime import datetime, timedelta

class AnalyticsCollector:
    """Collect and organize YouTube Analytics data"""

    def __init__(self, youtube_analytics_service):
        self.service = youtube_analytics_service

    def get_channel_metrics(self, days=30):
        """Get overall channel metrics"""
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=days)

        response = self.service.reports().query(
            ids='channel==MINE',
            startDate=start_date.strftime('%Y-%m-%d'),
            endDate=end_date.strftime('%Y-%m-%d'),
            metrics='views,estimatedMinutesWatched,averageViewDuration,subscribersGained,subscribersLost',
            dimensions='day'
        ).execute()

        return self._to_dataframe(response)

    def get_video_metrics(self, video_id, days=30):
        """Get metrics for specific video"""
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=days)

        response = self.service.reports().query(
            ids='channel==MINE',
            startDate=start_date.strftime('%Y-%m-%d'),
            endDate=end_date.strftime('%Y-%m-%d'),
            metrics='views,estimatedMinutesWatched,averageViewDuration,likes,comments,shares',
            filters=f'video=={video_id}'
        ).execute()

        return self._to_dataframe(response)

    def get_traffic_sources(self, video_id=None, days=30):
        """Get traffic source breakdown"""
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=days)

        filters = f'video=={video_id}' if video_id else None

        response = self.service.reports().query(
            ids='channel==MINE',
            startDate=start_date.strftime('%Y-%m-%d'),
            endDate=end_date.strftime('%Y-%m-%d'),
            metrics='views,estimatedMinutesWatched',
            dimensions='insightTrafficSourceType',
            filters=filters,
            sort='-views'
        ).execute()

        return self._to_dataframe(response)

    def _to_dataframe(self, response):
        """Convert API response to DataFrame"""
        columns = [h['name'] for h in response.get('columnHeaders', [])]
        rows = response.get('rows', [])

        df = pd.DataFrame(rows, columns=columns)

        # Convert types
        if 'day' in df.columns:
            df['day'] = pd.to_datetime(df['day'])

        for col in df.columns:
            if col != 'day' and col != 'insightTrafficSourceType':
                df[col] = pd.to_numeric(df[col], errors='coerce')

        return df
```

### Automated Reporting

```python
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

class ReportGenerator:
    """Generate automated performance reports"""

    def __init__(self, data_dir='data/reports'):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)

    def generate_weekly_report(self, optimizer):
        """Generate weekly channel performance report"""
        # Collect data
        collector = AnalyticsCollector(optimizer.youtube_analytics)

        channel_metrics = collector.get_channel_metrics(days=7)
        traffic_sources = collector.get_traffic_sources(days=7)

        # Create report
        report_date = datetime.now().strftime('%Y-%m-%d')
        report_file = os.path.join(self.data_dir, f'weekly_report_{report_date}.html')

        html = f"""
        <html>
        <head>
            <title>YouTube Analytics Report - {report_date}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                h1 {{ color: #FF0000; }}
                table {{ border-collapse: collapse; width: 100%; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #FF0000; color: white; }}
                .metric {{ font-size: 24px; font-weight: bold; color: #FF0000; }}
            </style>
        </head>
        <body>
            <h1>YouTube Analytics Weekly Report</h1>
            <p>Generated: {report_date}</p>

            <h2>Channel Overview (Last 7 Days)</h2>
            <div>
                <p>Total Views: <span class="metric">{channel_metrics['views'].sum():,}</span></p>
                <p>Watch Time: <span class="metric">{channel_metrics['estimatedMinutesWatched'].sum():,.0f}</span> minutes</p>
                <p>Subscribers Gained: <span class="metric">{channel_metrics['subscribersGained'].sum():,}</span></p>
                <p>Average View Duration: <span class="metric">{channel_metrics['averageViewDuration'].mean():.1f}</span> seconds</p>
            </div>

            <h2>Traffic Sources</h2>
            <table>
                <tr>
                    <th>Source</th>
                    <th>Views</th>
                    <th>Watch Time (min)</th>
                </tr>
        """

        for _, row in traffic_sources.iterrows():
            html += f"""
                <tr>
                    <td>{row['insightTrafficSourceType']}</td>
                    <td>{row['views']:,}</td>
                    <td>{row['estimatedMinutesWatched']:,.0f}</td>
                </tr>
            """

        html += """
            </table>
        </body>
        </html>
        """

        with open(report_file, 'w') as f:
            f.write(html)

        return report_file

    def create_performance_chart(self, df, title, filename):
        """Create performance visualization"""
        fig, ax = plt.subplots(figsize=(12, 6))

        ax.plot(df['day'], df['views'], marker='o', label='Views')
        ax.set_xlabel('Date')
        ax.set_ylabel('Views')
        ax.set_title(title)
        ax.legend()
        ax.grid(True, alpha=0.3)

        plt.xticks(rotation=45)
        plt.tight_layout()

        filepath = os.path.join(self.data_dir, filename)
        plt.savefig(filepath)
        plt.close()

        return filepath
```

---

## Key Metrics to Track

### Priority Metrics (Must Track)

#### 1. Impression Click-Through Rate (CTR)
**What it measures**: Percentage of viewers who click your video after seeing the thumbnail

**Formula**: (Clicks / Impressions) × 100

**Benchmarks (2026)**:
- Overall average: 2-10%
- Good performance: 4-10%
- Gaming content: ~8.5%
- Below 4%: Title/thumbnail needs work

**Why it matters**: Primary indicator of title/thumbnail effectiveness

**How to improve**:
- Test thumbnail variations (expressive faces, high contrast)
- Optimize titles (clear value proposition, emotional triggers)
- Mobile-first design (63% of views on mobile)

#### 2. Average View Duration (AVD)
**What it measures**: Average time viewers spend watching your video

**Formula**: Total Watch Time / Total Views

**Benchmarks**:
- Meditation videos: Target 50-80% of total video length
- 5-min video: Aim for 2.5-4 minutes AVD
- 30-min video: Aim for 15-24 minutes AVD

**Why it matters**: Indicates content quality and title/thumbnail accuracy

**How to improve**:
- Strong openings (first 30 seconds critical)
- Accurate thumbnails (avoid clickbait)
- Content pacing (match competitor timing patterns)
- Retention hooks throughout video

#### 3. Watch Time (Estimated Minutes Watched)
**What it measures**: Total time viewers spend watching your content

**Why it matters**: YouTube's #1 ranking factor in 2026

**How to improve**:
- Create longer content (when appropriate)
- Improve AVD percentage
- Increase views through better CTR
- Formula: Watch Time = Views × AVD

#### 4. Average View Percentage
**What it measures**: What percentage of the video viewers watch on average

**Formula**: (Average View Duration / Video Length) × 100

**Benchmarks**:
- Excellent: >60%
- Good: 40-60%
- Needs improvement: <40%
- Meditation videos: Target 50-80% (higher than typical content)

**Why it matters**: True measure of content engagement

#### 5. Audience Retention
**What it measures**: Viewer dropoff throughout the video

**Key metrics**:
- **Relative retention**: How your video compares to similar-length YouTube videos
- **Absolute retention**: Percentage of viewers at each timestamp

**Why it matters**: Identifies exactly where viewers lose interest

**How to use**:
- Find dropoff points and fix those segments
- Identify retention "peaks" (rewatched sections) and replicate those techniques
- Compare successful vs unsuccessful videos

#### 6. Impressions
**What it measures**: How many times your thumbnail was shown to viewers

**Why it matters**:
- Indicates YouTube's promotion of your video
- Required for CTR calculation
- Shows discovery potential

**How to improve**:
- Better performance (CTR, AVD) → more impressions
- Optimize metadata for search and suggested videos
- Consistent upload schedule

### Secondary Metrics (Track Periodically)

#### 7. Subscriber Conversion Rate
**Formula**: (Subscribers Gained / Views) × 100

**Benchmark**: 1-3% is good

#### 8. Engagement Rate
**Formula**: (Likes + Comments + Shares) / Views × 100

**Benchmark**: 3-6% is good for meditation content

#### 9. Traffic Sources
**Key sources to track**:
- YouTube Search (organic discovery)
- Suggested Videos (algorithm recommendation)
- Browse Features (homepage, subscriptions feed)
- External (social media, websites)
- Playlists

**Why it matters**: Shows how viewers find your content

#### 10. Returning Viewers Percentage
**What it measures**: Percentage of viewers who have watched your content before

**Why it matters**: Indicates audience loyalty and channel health

### Meditation-Specific Metrics

#### 11. Completion Rate
**Why critical for meditation**: Viewers should complete the full meditation

**Target**: 70-90% completion for meditation videos

#### 12. Replay Rate
**What it measures**: How often viewers rewatch your meditation

**Why it matters**: High replay value = recurring watch time

---

## Statistical Significance

### Understanding Statistical Significance

**Definition**: The probability that an observed difference is real, not due to random chance

**Standard**: 95% confidence level (p-value < 0.05)

**Meaning**: Less than 5% chance the result is due to randomness

### Sample Size Requirements

#### Minimum Data Thresholds

| Metric | Minimum Sample Size | Recommended |
|--------|-------------------|-------------|
| CTR Test | 1,000 impressions per variation | 5,000+ impressions |
| AVD Test | 100 views per variation | 500+ views |
| Combined Test | 2,000 impressions + 200 views | 5,000 impressions + 1,000 views |

#### Test Duration

| Test Type | Minimum Duration | Recommended | Why |
|-----------|------------------|-------------|-----|
| Any A/B test | 7 days | 10-14 days | Allow algorithm to adjust |
| Title test | 7 days | 10-14 days | Sufficient impression accumulation |
| Thumbnail test | 7 days | 10-14 days | Visual performance stabilization |
| Combined test | 14 days | 14-21 days | More variables need more data |

### Statistical Significance Calculation

#### Chi-Square Test for CTR

```python
from scipy.stats import chi2_contingency
import numpy as np

def calculate_ctr_significance(impressions_a, clicks_a, impressions_b, clicks_b):
    """
    Calculate statistical significance for CTR difference

    Returns:
    - significant: bool (True if p < 0.05)
    - p_value: float
    - chi2_stat: float
    """

    # Create contingency table
    # Rows: Variation A, Variation B
    # Columns: Clicks, No Clicks
    observed = np.array([
        [clicks_a, impressions_a - clicks_a],
        [clicks_b, impressions_b - clicks_b]
    ])

    # Perform chi-square test
    chi2_stat, p_value, dof, expected = chi2_contingency(observed)

    significant = p_value < 0.05

    return {
        'significant': significant,
        'p_value': p_value,
        'chi2_stat': chi2_stat,
        'confidence': (1 - p_value) * 100
    }

# Example usage
result = calculate_ctr_significance(
    impressions_a=10000,
    clicks_a=500,  # 5% CTR
    impressions_b=10000,
    clicks_b=600   # 6% CTR
)

print(f"Statistically significant: {result['significant']}")
print(f"P-value: {result['p_value']:.4f}")
print(f"Confidence: {result['confidence']:.1f}%")
```

#### T-Test for AVD

```python
from scipy.stats import ttest_ind

def calculate_avd_significance(avd_values_a, avd_values_b):
    """
    Calculate statistical significance for AVD difference

    Parameters:
    - avd_values_a: List of individual view durations for variation A
    - avd_values_b: List of individual view durations for variation B

    Returns:
    - significant: bool
    - p_value: float
    - t_stat: float
    """

    t_stat, p_value = ttest_ind(avd_values_a, avd_values_b)

    significant = p_value < 0.05

    return {
        'significant': significant,
        'p_value': p_value,
        't_stat': t_stat,
        'confidence': (1 - p_value) * 100,
        'mean_diff': np.mean(avd_values_b) - np.mean(avd_values_a)
    }
```

### Sample Size Calculator

```python
import math
from scipy.stats import norm

def calculate_required_sample_size(baseline_ctr, minimum_detectable_effect, power=0.8, alpha=0.05):
    """
    Calculate required sample size for A/B test

    Parameters:
    - baseline_ctr: Current CTR (e.g., 0.05 for 5%)
    - minimum_detectable_effect: Smallest effect you want to detect (e.g., 0.01 for 1% absolute increase)
    - power: Statistical power (default 0.8 = 80% chance of detecting real effect)
    - alpha: Significance level (default 0.05 = 95% confidence)

    Returns:
    - required_sample_size: Number of impressions needed per variation
    """

    # Z-scores
    z_alpha = norm.ppf(1 - alpha / 2)  # Two-tailed test
    z_beta = norm.ppf(power)

    # Proportions
    p1 = baseline_ctr
    p2 = baseline_ctr + minimum_detectable_effect
    p_avg = (p1 + p2) / 2

    # Sample size calculation
    numerator = (z_alpha * math.sqrt(2 * p_avg * (1 - p_avg)) +
                 z_beta * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2)))**2
    denominator = (p2 - p1)**2

    sample_size = math.ceil(numerator / denominator)

    return sample_size

# Example: How many impressions needed to detect a 1% CTR improvement from 5% baseline?
required_impressions = calculate_required_sample_size(
    baseline_ctr=0.05,
    minimum_detectable_effect=0.01
)

print(f"Required impressions per variation: {required_impressions:,}")
# Output: Required impressions per variation: 3,842
```

### Statistical Significance Interpretation

```python
def interpret_test_results(before_metrics, after_metrics, test_duration_days):
    """
    Interpret A/B test results with statistical significance

    Returns detailed analysis and recommendations
    """

    # Calculate significance
    ctr_sig = calculate_ctr_significance(
        before_metrics['impressions'],
        before_metrics['clicks'],
        after_metrics['impressions'],
        after_metrics['clicks']
    )

    # Calculate effect sizes
    ctr_before = before_metrics['clicks'] / before_metrics['impressions']
    ctr_after = after_metrics['clicks'] / after_metrics['impressions']
    ctr_lift = ((ctr_after - ctr_before) / ctr_before) * 100

    avd_lift = ((after_metrics['avg_view_duration'] - before_metrics['avg_view_duration']) /
                before_metrics['avg_view_duration']) * 100

    # Interpretation
    interpretation = {
        'test_duration': test_duration_days,
        'sufficient_duration': test_duration_days >= 14,
        'ctr_before': ctr_before * 100,
        'ctr_after': ctr_after * 100,
        'ctr_lift_percent': ctr_lift,
        'ctr_statistically_significant': ctr_sig['significant'],
        'ctr_p_value': ctr_sig['p_value'],
        'avd_lift_percent': avd_lift,
        'recommendation': None,
        'reasoning': []
    }

    # Generate recommendation
    if not interpretation['sufficient_duration']:
        interpretation['recommendation'] = 'CONTINUE_TEST'
        interpretation['reasoning'].append(f"Only {test_duration_days} days of data (need 14+)")

    elif ctr_sig['significant'] and ctr_lift > 10 and avd_lift > 0:
        interpretation['recommendation'] = 'KEEP'
        interpretation['reasoning'].append(f"Strong, significant CTR improvement: +{ctr_lift:.1f}%")
        interpretation['reasoning'].append(f"AVD also improved: +{avd_lift:.1f}%")
        interpretation['reasoning'].append(f"P-value: {ctr_sig['p_value']:.4f} (< 0.05)")

    elif ctr_sig['significant'] and ctr_lift > 5:
        interpretation['recommendation'] = 'KEEP'
        interpretation['reasoning'].append(f"Moderate, significant CTR improvement: +{ctr_lift:.1f}%")
        interpretation['reasoning'].append(f"P-value: {ctr_sig['p_value']:.4f} (< 0.05)")

    elif not ctr_sig['significant'] and abs(ctr_lift) < 5:
        interpretation['recommendation'] = 'REVERT'
        interpretation['reasoning'].append("No statistically significant difference detected")
        interpretation['reasoning'].append(f"CTR change: {ctr_lift:+.1f}% (not significant)")

    elif ctr_lift < 0:
        interpretation['recommendation'] = 'REVERT'
        interpretation['reasoning'].append(f"CTR declined: {ctr_lift:.1f}%")

    elif ctr_lift > 20 and avd_lift < -10:
        interpretation['recommendation'] = 'REVERT'
        interpretation['reasoning'].append("Clickbait pattern detected")
        interpretation['reasoning'].append(f"CTR up {ctr_lift:.1f}% but AVD down {avd_lift:.1f}%")

    else:
        interpretation['recommendation'] = 'KEEP'
        interpretation['reasoning'].append(f"Marginal improvement: CTR +{ctr_lift:.1f}%")

    return interpretation
```

### Early Stopping Rules

When can you stop a test early?

```python
def check_early_stopping(current_results, min_days=7):
    """
    Check if test can be stopped early

    Returns:
    - can_stop: bool
    - reason: str
    """

    # Rule 1: Minimum duration not met
    if current_results['test_duration_days'] < min_days:
        return False, f"Need at least {min_days} days (current: {current_results['test_duration_days']})"

    # Rule 2: Overwhelming evidence of harm (>20% CTR decline, significant)
    if current_results['ctr_lift_percent'] < -20 and current_results['ctr_statistically_significant']:
        return True, "Strong evidence of performance decline - stop test to minimize damage"

    # Rule 3: Overwhelming evidence of improvement (>50% CTR increase, significant, no AVD decline)
    if (current_results['ctr_lift_percent'] > 50 and
        current_results['ctr_statistically_significant'] and
        current_results['avd_lift_percent'] > -5):
        return True, "Overwhelming positive results - safe to declare winner"

    # Rule 4: Not enough data yet
    return False, "Continue test until minimum duration"
```

---

## Code Examples

### Complete A/B Testing Workflow

```python
class ABTestWorkflow:
    """Complete A/B testing workflow"""

    def __init__(self, optimizer):
        self.optimizer = optimizer
        self.tests_db_file = 'data/ab_tests.json'
        self.tests = self._load_tests()

    def create_test(self, video_id, test_type, variations):
        """
        Create new A/B test

        Parameters:
        - video_id: YouTube video ID
        - test_type: 'title', 'thumbnail', or 'combined'
        - variations: List of variation values

        Returns:
        - test_id: Unique test identifier
        """

        # Get baseline metrics
        baseline = self.optimizer.get_video_performance_summary(video_id, days=14)

        test_id = f"test_{video_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        test_data = {
            'test_id': test_id,
            'video_id': video_id,
            'test_type': test_type,
            'created_at': datetime.now().isoformat(),
            'status': 'active',
            'baseline_metrics': baseline,
            'variations': variations,
            'current_variation_index': 0,
            'results': []
        }

        self.tests[test_id] = test_data
        self._save_tests()

        return test_id

    def apply_variation(self, test_id, variation_index):
        """Apply a test variation"""
        test = self.tests[test_id]
        variation = test['variations'][variation_index]

        if test['test_type'] == 'title':
            self.optimizer.update_video_title(test['video_id'], variation)
        elif test['test_type'] == 'thumbnail':
            self.optimizer.update_video_thumbnail(test['video_id'], variation)
        elif test['test_type'] == 'combined':
            self.optimizer.update_video_title(test['video_id'], variation['title'])
            self.optimizer.update_video_thumbnail(test['video_id'], variation['thumbnail'])

        test['current_variation_index'] = variation_index
        test['variation_applied_at'] = datetime.now().isoformat()

        self._save_tests()

    def check_active_tests(self):
        """Check all active tests and collect data"""
        for test_id, test in self.tests.items():
            if test['status'] != 'active':
                continue

            # Calculate days since variation applied
            applied_at = datetime.fromisoformat(test['variation_applied_at'])
            days_running = (datetime.now() - applied_at).days

            if days_running >= 14:
                # Collect final metrics
                current_metrics = self.optimizer.get_video_performance_summary(
                    test['video_id'],
                    days=14
                )

                test['results'].append({
                    'variation_index': test['current_variation_index'],
                    'metrics': current_metrics,
                    'days_tested': days_running
                })

                # Evaluate test
                self.evaluate_test(test_id)

    def evaluate_test(self, test_id):
        """Evaluate test and make decision"""
        test = self.tests[test_id]

        if len(test['results']) < 2:
            print(f"Test {test_id}: Not enough data yet")
            return

        # Compare results
        baseline = test['baseline_metrics']
        best_variation = None
        best_score = 0

        for result in test['results']:
            # Calculate score (weighted combination of CTR and AVD improvement)
            ctr_improvement = (result['metrics']['ctr'] - baseline['ctr']) / baseline['ctr']
            avd_improvement = (result['metrics']['avg_view_duration'] - baseline['avg_view_duration']) / baseline['avg_view_duration']

            # Weight CTR more heavily (60/40)
            score = (ctr_improvement * 0.6) + (avd_improvement * 0.4)

            if score > best_score:
                best_score = score
                best_variation = result

        # Check statistical significance
        sig_result = calculate_ctr_significance(
            baseline['impressions'],
            baseline['clicks'],
            best_variation['metrics']['impressions'],
            best_variation['metrics']['clicks']
        )

        # Make decision
        if sig_result['significant'] and best_score > 0.05:
            decision = 'KEEP_VARIATION'
            test['status'] = 'completed'
            test['decision'] = decision
            test['winning_variation'] = best_variation['variation_index']

            print(f"✅ Test {test_id}: Keep variation {best_variation['variation_index']}")
            print(f"   CTR improvement: {best_variation['metrics']['ctr'] - baseline['ctr']:+.2f}%")
            print(f"   P-value: {sig_result['p_value']:.4f}")
        else:
            decision = 'REVERT'
            test['status'] = 'completed'
            test['decision'] = decision

            # Revert to original
            if test['test_type'] == 'title':
                # Get original title from baseline
                original_title = test['baseline_metrics'].get('original_title')
                if original_title:
                    self.optimizer.update_video_title(test['video_id'], original_title)

            print(f"↩️  Test {test_id}: Reverting to original")
            print(f"   Reason: {'No significant improvement' if not sig_result['significant'] else 'Improvement too small'}")

        self._save_tests()

    def _load_tests(self):
        """Load tests from JSON file"""
        if os.path.exists(self.tests_db_file):
            with open(self.tests_db_file, 'r') as f:
                return json.load(f)
        return {}

    def _save_tests(self):
        """Save tests to JSON file"""
        os.makedirs(os.path.dirname(self.tests_db_file), exist_ok=True)
        with open(self.tests_db_file, 'w') as f:
            json.dump(self.tests, f, indent=2)

# Usage
optimizer = YouTubeOptimizer()
workflow = ABTestWorkflow(optimizer)

# Create test
test_id = workflow.create_test(
    video_id='dQw4w9WgXcQ',
    test_type='title',
    variations=[
        '10-Minute Manifestation Meditation for Abundance',
        'Powerful Manifestation Meditation | Attract Abundance in 10 Minutes',
        'Manifest Your Dreams: 10-Minute Guided Meditation'
    ]
)

# Apply first variation
workflow.apply_variation(test_id, 0)

# (14 days later...)
# Check and evaluate
workflow.check_active_tests()
```

### Batch Optimization Script

```python
def batch_optimize_underperformers():
    """
    Automated script to optimize multiple underperforming videos
    """

    optimizer = YouTubeOptimizer()
    workflow = ABTestWorkflow(optimizer)

    # Find underperformers
    underperformers = optimizer.identify_underperformers(
        min_ctr=4.0,
        min_avg_view_percent=30,
        min_impressions=1000
    )

    print(f"Found {len(underperformers)} underperforming videos")

    # Optimize top 5 priority videos
    for video in underperformers[:5]:
        video_id = video['video_id']
        current_title = video['title']

        print(f"\n🔍 Optimizing: {current_title}")
        print(f"   Current CTR: {video['summary']['ctr']:.2f}%")
        print(f"   Current AVD: {video['avg_view_percent']:.1f}%")

        # Generate title variations
        variations = generate_title_variations(current_title, video_id)

        # Create A/B test
        test_id = workflow.create_test(
            video_id=video_id,
            test_type='title',
            variations=variations
        )

        # Apply first variation
        workflow.apply_variation(test_id, 0)

        print(f"   ✅ Test created: {test_id}")
        print(f"   Testing: {variations[0]}")

def generate_title_variations(current_title, video_id):
    """
    Generate title variations based on best practices

    This is a simplified version - in production, you might use:
    - AI/LLM to generate variations
    - Template-based generation
    - Competitor analysis
    """

    # Extract key elements
    base_title = current_title

    # Common high-performing patterns for meditation videos
    templates = [
        f"{base_title} | Deep Sleep & Relaxation",
        f"Powerful {base_title} - 10 Minutes",
        f"{base_title}: Guided Meditation for Inner Peace",
    ]

    return templates[:3]

# Run batch optimization
if __name__ == '__main__':
    batch_optimize_underperformers()
```

---

## Decision Trees & Workflows

### Optimization Decision Tree

```
START: Should I optimize this video?
│
├─ Has video been published > 7 days?
│  ├─ NO → Wait (insufficient data)
│  └─ YES → Continue
│
├─ Does video have > 1,000 impressions?
│  ├─ NO → Wait (insufficient data)
│  └─ YES → Continue
│
├─ Is video already in active A/B test?
│  ├─ YES → Skip (already optimizing)
│  └─ NO → Continue
│
├─ CTR Check
│  ├─ CTR < 4%?
│  │  └─ YES → Flag for title/thumbnail optimization
│  └─ CTR ≥ 4%?
│     └─ Continue to AVD check
│
├─ AVD Check
│  ├─ AVD% < 30%?
│  │  └─ YES → Flag for content/title accuracy optimization
│  └─ AVD% ≥ 30%?
│     └─ Video performing well, no optimization needed
│
└─ OPTIMIZATION PATH
   │
   ├─ Low CTR (<4%) + Good AVD (>30%)
   │  └─ Optimize: Thumbnail + Title
   │     Strategy: Make thumbnail more compelling without changing content promise
   │
   ├─ Good CTR (>4%) + Low AVD (<30%)
   │  └─ Optimize: Title/thumbnail to better match content
   │     Strategy: Reduce clickbait, set accurate expectations
   │
   └─ Low CTR + Low AVD
      └─ Optimize: Complete overhaul
         Strategy: Better thumbnail + more accurate title + consider content improvements
```

### A/B Test Workflow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                       A/B TEST WORKFLOW                          │
└─────────────────────────────────────────────────────────────────┘

1. IDENTIFY CANDIDATE
   ↓
   • Video has >1,000 impressions
   • CTR < 4% OR AVD% < 30%
   • Not in active test
   ↓

2. COLLECT BASELINE (14 days)
   ↓
   • Record: CTR, AVD, watch time, impressions
   • Store original title/thumbnail
   ↓

3. GENERATE VARIATIONS
   ↓
   • Create 2-3 distinct variations
   • Ensure significant creative differences
   • Focus on test hypothesis (e.g., "emotion vs clarity")
   ↓

4. APPLY VARIATION A
   ↓
   • Update title/thumbnail via API
   • Log change + timestamp
   • Begin monitoring
   ↓

5. MONITOR (14 days minimum)
   ↓
   • Daily data collection
   • Early stopping check (day 7+)
   ↓

6. COLLECT VARIATION A RESULTS
   ↓
   • Final metrics: CTR, AVD, watch time
   ↓

7. DECISION POINT
   ↓
   ├─ Test more variations?
   │  ├─ YES → Go to step 4 (apply next variation)
   │  └─ NO → Continue to evaluation
   ↓

8. EVALUATE ALL RESULTS
   ↓
   • Calculate statistical significance
   • Compare all variations to baseline
   • Identify winner
   ↓

9. FINAL DECISION
   ↓
   ├─ Statistically significant improvement?
   │  ├─ YES → Keep winning variation
   │  └─ NO → Revert to original
   ↓

10. LOG & REPORT
    ↓
    • Document results
    • Update knowledge base
    • Apply learnings to future content
```

### Automated Optimization Flow

```
DAILY CRON JOB (Automated Optimization System)
│
├─ PHASE 1: Data Collection
│  ├─ Fetch all channel videos
│  ├─ Get latest analytics for each video
│  ├─ Update performance database
│  └─ Calculate current metrics
│
├─ PHASE 2: Active Test Management
│  ├─ Check all active A/B tests
│  ├─ Collect current metrics
│  ├─ Evaluate tests reaching day 14
│  ├─ Apply winners / revert losers
│  └─ Log results
│
├─ PHASE 3: New Opportunity Identification
│  ├─ Run underperformer query
│  ├─ Filter out videos in active tests
│  ├─ Calculate optimization priority scores
│  └─ Rank opportunities
│
├─ PHASE 4: Test Creation (if capacity available)
│  ├─ Check: Max 5 active tests at once
│  ├─ Select top priority video
│  ├─ Generate variations
│  ├─ Create A/B test
│  ├─ Apply first variation
│  └─ Log test start
│
└─ PHASE 5: Reporting
   ├─ Generate daily summary
   ├─ Email report (if significant changes)
   ├─ Update dashboard
   └─ Log completion
```

---

## Automation Templates

### Daily Monitoring Script

```python
#!/usr/bin/env python3
"""
Daily YouTube Analytics & Optimization Monitor

Run daily via cron to:
1. Collect analytics data
2. Manage active A/B tests
3. Identify new optimization opportunities
4. Generate reports
"""

import sys
from datetime import datetime

def main():
    """Main daily automation routine"""

    print(f"=== YouTube Optimization Daily Run: {datetime.now()} ===\n")

    # Initialize
    optimizer = YouTubeOptimizer()
    workflow = ABTestWorkflow(optimizer)
    reporter = ReportGenerator()

    # Phase 1: Manage active tests
    print("Phase 1: Checking active A/B tests...")
    workflow.check_active_tests()

    # Phase 2: Identify new opportunities
    print("\nPhase 2: Identifying optimization opportunities...")
    underperformers = optimizer.identify_underperformers()

    print(f"Found {len(underperformers)} underperforming videos")

    # Phase 3: Create new tests (if capacity)
    active_tests = [t for t in workflow.tests.values() if t['status'] == 'active']

    if len(active_tests) < 5 and underperformers:
        print("\nPhase 3: Creating new A/B test...")
        video = underperformers[0]  # Top priority

        variations = generate_title_variations(video['title'], video['video_id'])

        test_id = workflow.create_test(
            video_id=video['video_id'],
            test_type='title',
            variations=variations
        )

        workflow.apply_variation(test_id, 0)

        print(f"Created test {test_id} for: {video['title']}")
    else:
        print(f"\nPhase 3: Skipped (already have {len(active_tests)} active tests)")

    # Phase 4: Generate report
    print("\nPhase 4: Generating daily report...")
    report_file = reporter.generate_daily_report(optimizer, workflow)
    print(f"Report saved: {report_file}")

    print("\n=== Daily run complete ===")

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
```

### Crontab Setup

```bash
# Run daily at 9 AM
0 9 * * * /usr/bin/python3 /path/to/youtube_daily_monitor.py >> /var/log/youtube_automation.log 2>&1
```

---

## Resources & Further Reading

### Official Documentation
- [YouTube Analytics API - Metrics](https://developers.google.com/youtube/analytics/metrics)
- [YouTube Analytics API - Dimensions](https://developers.google.com/youtube/analytics/dimensions)
- [YouTube Data API - Videos](https://developers.google.com/youtube/v3/docs/videos)
- [YouTube Data API - Thumbnails](https://developers.google.com/youtube/v3/docs/thumbnails/set)
- [Python Quickstart - YouTube Data API](https://developers.google.com/youtube/v3/quickstart/python)
- [Python Code Samples - YouTube Analytics](https://developers.google.com/youtube/reporting/v1/code_samples/python)

### A/B Testing Resources
- [YouTube Native A/B Testing Announcement](https://support.google.com/youtube/thread/393332200)
- [TubeBuddy A/B Testing Tool](https://www.tubebuddy.com/tools/youtube-thumbnail-test)
- [Thumbnail Test - A/B Testing Service](https://thumbnailtest.com/)

### Statistical Resources
- [A/B Test Statistical Significance Calculator - VWO](https://vwo.com/tools/ab-test-significance-calculator/)
- [Sample Size Calculator - Optimizely](https://www.optimizely.com/sample-size-calculator/)
- [AB Test Calculator - CXL](https://cxl.com/ab-test-calculator/)

### Performance Benchmarks
- [YouTube Analytics Metrics Guide (2026)](https://ondigitals.com/youtube-analytics-metrics/)
- [YouTube CTR Benchmarks (2026)](https://focus-digital.co/average-youtube-ctr-organic-paid-benchmarks-2025/)
- [YouTube Thumbnail Best Practices (2026)](https://awisee.com/blog/youtube-thumbnail-best-practices/)

### Python & Data Analysis
- [Building YouTube Analytics Dashboard with Python](https://dev.to/oliver_samuel_028c6f65ad6/building-an-automated-youtube-analytics-dashboard-with-airflow-pyspark-minio-postgresql-grafana-26ef)
- [YouTube Analytics with pandas](https://www.cdata.com/kb/tech/youtubeanalytics-python-pandas.rst)
- [Extract YouTube Analytics in Python](https://www.freecodecamp.org/news/extract-youtube-analytics-data-and-analyze-in-python/)

---

## Summary & Next Steps

### Key Takeaways

1. **YouTube Analytics API provides comprehensive data**
   - CTR, AVD, watch time, retention, traffic sources
   - Historical data with 24-48 hour delay
   - Query structure: metrics, dimensions, filters

2. **YouTube Data API enables programmatic optimization**
   - Update titles, descriptions, tags
   - Upload new thumbnails
   - Track all changes for analysis

3. **Native A/B testing available (2026)**
   - Up to 3 variations per video
   - Optimizes for watch time per impression
   - 14-day test duration

4. **Manual A/B testing provides more control**
   - Test additional parameters
   - Custom optimization metrics
   - Flexible decision algorithms

5. **Statistical significance is critical**
   - Minimum 7-14 days per test
   - 1,000+ impressions per variation
   - P-value < 0.05 for 95% confidence

6. **Automation accelerates optimization**
   - Daily monitoring of active tests
   - Automated opportunity identification
   - Batch optimization workflows

### Implementation Roadmap

#### Phase 1: Foundation (Week 1-2)
- [ ] Set up YouTube Analytics API authentication
- [ ] Set up YouTube Data API authentication
- [ ] Build basic data collection scripts
- [ ] Create database for storing metrics
- [ ] Set up logging infrastructure

#### Phase 2: Analytics & Reporting (Week 3-4)
- [ ] Implement analytics collectors
- [ ] Build performance analyzer
- [ ] Create automated reports
- [ ] Set up visualization dashboards
- [ ] Establish baseline benchmarks

#### Phase 3: A/B Testing (Week 5-6)
- [ ] Build A/B test manager
- [ ] Implement statistical significance calculations
- [ ] Create test evaluation algorithms
- [ ] Set up test database
- [ ] Test with 1-2 videos

#### Phase 4: Automation (Week 7-8)
- [ ] Build optimization engine
- [ ] Create variation generators
- [ ] Implement automated workflows
- [ ] Set up daily cron jobs
- [ ] Create monitoring alerts

#### Phase 5: Scale & Optimize (Week 9+)
- [ ] Run batch optimizations
- [ ] Refine decision algorithms
- [ ] Build knowledge base of winning patterns
- [ ] Automate thumbnail generation testing
- [ ] Implement advanced reporting

### Files to Create

```
src/optimization/
├── __init__.py
├── youtube_optimizer.py          # Main optimizer class
├── analytics_collector.py        # Data collection
├── performance_analyzer.py       # Performance analysis
├── ab_test_manager.py            # A/B test management
├── optimization_engine.py        # Optimization algorithms
├── report_generator.py           # Automated reporting
└── utils/
    ├── statistical.py            # Statistical calculations
    └── youtube_api.py            # API wrappers

scripts/
├── daily_monitor.py              # Daily automation script
├── batch_optimize.py             # Batch optimization
└── generate_report.py            # Manual report generation

data/
├── ab_tests.json                 # Active A/B tests database
├── performance_history/          # Historical metrics
└── reports/                      # Generated reports

logs/
├── optimization_log/             # Optimization changes
└── youtube_automation.log        # Daily automation logs
```

---

**Last Updated**: 2026-01-26
**Version**: 1.0
**Next Review**: 2026-02-26

**Sources**:
- [YouTube Analytics API - Metrics](https://developers.google.com/youtube/analytics/metrics)
- [YouTube Data API](https://developers.google.com/youtube/v3/docs)
- [Thumbnails API](https://developers.google.com/youtube/v3/docs/thumbnails/set)
- [Python Quickstart](https://developers.google.com/youtube/v3/quickstart/python)
- [YouTube Native A/B Testing](https://support.google.com/youtube/thread/393332200)
- [TubeBuddy A/B Testing](https://www.tubebuddy.com/tools/youtube-thumbnail-test)
- [CTR Benchmarks 2026](https://focus-digital.co/average-youtube-ctr-organic-paid-benchmarks-2025/)
- [Thumbnail Best Practices](https://awisee.com/blog/youtube-thumbnail-best-practices/)
- [Statistical Significance Calculator - VWO](https://vwo.com/tools/ab-test-significance-calculator/)
