# YouTube Data API v3 - Automated Video Upload Guide (2026)

**Last Updated:** January 26, 2026

This comprehensive guide covers automated video upload and management using the YouTube Data API v3, with production-ready Python implementations for bulk meditation video publishing.

---

## Table of Contents

1. [Authentication & Setup](#authentication--setup)
2. [Video Upload API](#video-upload-api)
3. [Video Metadata Optimization](#video-metadata-optimization)
4. [Python Implementation](#python-implementation)
5. [Quota Management](#quota-management)
6. [Production Best Practices](#production-best-practices)

---

## Authentication & Setup

### OAuth 2.0 vs Service Accounts vs API Keys

**CRITICAL: Service Accounts DO NOT work with YouTube Data API v3**

| Auth Method | Use Case | YouTube Data API Support |
|-------------|----------|--------------------------|
| **OAuth 2.0** | User-specific operations (uploads, updates) | **REQUIRED** for write operations |
| **API Keys** | Public read-only data | Limited to public data retrieval |
| **Service Accounts** | Server-to-server automation | **NOT SUPPORTED** - Cannot associate YouTube channels with service accounts |

For automated video uploads, you **MUST use OAuth 2.0 user authentication**.

### OAuth 2.0 Setup Process

#### 1. Create OAuth 2.0 Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create or select a project
3. Enable the YouTube Data API v3
4. Navigate to **Credentials** → **Create Credentials** → **OAuth 2.0 Client ID**

**For web applications:**
- Set authorized JavaScript origins (e.g., `http://localhost:8080`)
- Set authorized redirect URIs (e.g., `http://localhost:8080/oauth2callback`)

**For desktop/server scripts:**
- Choose **Desktop app** application type
- No redirect URI needed

#### 2. Download client_secrets.json

```json
{
  "installed": {
    "client_id": "YOUR_CLIENT_ID.apps.googleusercontent.com",
    "client_secret": "YOUR_CLIENT_SECRET",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "redirect_uris": ["http://localhost"]
  }
}
```

**Security Warning:** NEVER commit this file to version control!

#### 3. OAuth 2.0 Scopes

For video uploads, use one of these scopes:

| Scope | Access Level | Use Case |
|-------|-------------|----------|
| `https://www.googleapis.com/auth/youtube.upload` | Upload only | Recommended for upload-only apps |
| `https://www.googleapis.com/auth/youtube` | Full access | Complete channel management |
| `https://www.googleapis.com/auth/youtube.force-ssl` | SSL-only access | Enhanced security |

**Best Practice:** Use the most restrictive scope (`youtube.upload`) for production.

### Token Management

#### Access Tokens vs Refresh Tokens

- **Access Token:** Short-lived (~1 hour) - Used for API requests
- **Refresh Token:** Long-lived - Used to obtain new access tokens

#### Refresh Token Storage Best Practices (2026)

**DO:**
- Store refresh tokens encrypted at rest
- Use secure storage solutions:
  - **Cloud:** Google Cloud Secret Manager, AWS Secrets Manager
  - **Local:** Encrypted vault (HashiCorp Vault)
  - **Database:** Encrypted column with restricted access
- Implement automatic token refresh before expiration
- Revoke tokens when no longer needed

**DON'T:**
- Hardcode credentials in source code
- Commit tokens to version control
- Store tokens in plaintext files
- Transmit tokens over unencrypted connections
- Share tokens publicly or in logs

#### Token Refresh Implementation

```python
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
import pickle
import os

SCOPES = ['https://www.googleapis.com/auth/youtube.upload']
TOKEN_PICKLE_FILE = 'token.pickle'

def get_authenticated_service():
    creds = None

    # Load existing credentials
    if os.path.exists(TOKEN_PICKLE_FILE):
        with open(TOKEN_PICKLE_FILE, 'rb') as token:
            creds = pickle.load(token)

    # Refresh or create new credentials
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            # Automatic refresh
            creds.refresh(Request())
        else:
            # New OAuth flow
            flow = InstalledAppFlow.from_client_secrets_file(
                'client_secrets.json', SCOPES)
            creds = flow.run_local_server(port=0)

        # Save credentials for next run
        with open(TOKEN_PICKLE_FILE, 'wb') as token:
            pickle.dump(creds, token)

    return build('youtube', 'v3', credentials=creds)
```

**Security Enhancement:** Replace pickle with encrypted storage in production.

### Quota Allocation

- **Default:** 10,000 units/day per project
- **Reset:** Midnight Pacific Time (PT) daily
- **No rollover** to next day

---

## Video Upload API

### videos.insert Endpoint

**Endpoint URL:**
```
POST https://www.googleapis.com/upload/youtube/v3/videos?uploadType={uploadType}&part={part}
```

**Upload Types:**

| Type | Use Case | Implementation |
|------|----------|----------------|
| `simple` | Small files (<5MB), metadata only | Single request |
| `multipart` | Small-medium files with metadata | Single request, combined payload |
| `resumable` | **Recommended** - Large files, unstable connections | Two-phase protocol |

### Resumable Upload Protocol (Recommended)

**Benefits:**
- Handle large video files (>100MB)
- Resume after network interruptions
- Progress tracking
- Reduced upload failures

#### Phase 1: Initiation Request

```http
POST https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json; charset=UTF-8
X-Upload-Content-Length: FILE_SIZE_IN_BYTES
X-Upload-Content-Type: video/*

{
  "snippet": {
    "title": "10 Minute Morning Gratitude Meditation",
    "description": "Start your day with gratitude...",
    "tags": ["meditation", "gratitude", "morning routine"],
    "categoryId": "22"
  },
  "status": {
    "privacyStatus": "private"
  }
}
```

**Response:**
```http
HTTP/1.1 200 OK
Location: https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&upload_id=UPLOAD_SESSION_ID
Content-Length: 0
```

#### Phase 2: File Upload

```http
PUT UPLOAD_SESSION_URL
Content-Length: FILE_SIZE
Content-Type: video/*

[BINARY VIDEO DATA]
```

**Upload Progress Tracking:**
```http
PUT UPLOAD_SESSION_URL
Content-Length: 0
Content-Range: bytes */TOTAL_FILE_SIZE
```

**Response (308 Resume Incomplete):**
```http
HTTP/1.1 308 Resume Incomplete
Range: bytes=0-LAST_BYTE_RECEIVED
```

**Response (201 Upload Complete):**
```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "kind": "youtube#video",
  "id": "VIDEO_ID",
  "snippet": { ... },
  "status": { ... }
}
```

### Video Metadata Specification

#### Required Fields

```python
{
  "snippet": {
    "title": str,           # Max 100 characters
    "description": str,     # Max 5,000 characters
    "categoryId": str,      # See category IDs below
    "tags": [str],          # Max 500 characters total, 30 tags max
    "defaultLanguage": str  # ISO 639-1 (e.g., "en")
  },
  "status": {
    "privacyStatus": str,   # "public", "private", "unlisted"
    "selfDeclaredMadeForKids": bool,
    "embeddable": bool,
    "license": str,         # "youtube" or "creativeCommon"
    "publicStatsViewable": bool
  }
}
```

#### Optional Fields

```python
{
  "snippet": {
    "defaultAudioLanguage": "en",
    "publishedAt": "2026-01-26T10:00:00Z"  # Read-only after upload
  },
  "status": {
    "publishAt": "2026-01-27T10:00:00Z"  # Must be private status
  },
  "recordingDetails": {
    "recordingDate": "2026-01-26T10:00:00Z"
  }
}
```

### Video Category IDs (US Region)

Common categories for meditation content:

| ID | Category | Use For |
|----|----------|---------|
| **22** | People & Blogs | **Recommended for meditation** |
| **24** | Entertainment | General audience content |
| **26** | Howto & Style | Instructional meditations |
| **27** | Education | Educational meditation content |
| **28** | Science & Technology | Neuroscience-based meditation |
| **10** | Music | Music-focused meditation |

**Note:** Categories vary by region. Query the API for your target region:
```
GET https://www.googleapis.com/youtube/v3/videoCategories?part=snippet&regionCode=US
```

### Privacy Settings

| Status | Visibility | Use Case |
|--------|-----------|----------|
| `public` | Everyone | Immediate publication |
| `unlisted` | Anyone with link | Soft launch, limited sharing |
| `private` | You and specified users | Testing, scheduled publishing |

**Scheduled Publishing:**
- Set `privacyStatus: "private"`
- Set `publishAt` to future ISO 8601 datetime
- Video auto-publishes at specified time
- **Limitation:** Cannot schedule unlisted videos via API

### Thumbnail Upload (Separate Endpoint)

**Important:** Custom thumbnails require verified YouTube account.

**Endpoint:**
```
POST https://www.googleapis.com/youtube/v3/thumbnails/set?videoId={videoId}
```

**Python Implementation:**
```python
def upload_thumbnail(youtube, video_id, thumbnail_path):
    """
    Upload custom thumbnail for video.

    Args:
        youtube: Authenticated YouTube service
        video_id: Target video ID
        thumbnail_path: Local path to thumbnail image

    Returns:
        API response dict
    """
    request = youtube.thumbnails().set(
        videoId=video_id,
        media_body=MediaFileUpload(
            thumbnail_path,
            mimetype='image/jpeg',
            resumable=True
        )
    )
    response = request.execute()
    return response
```

**Quota Cost:** 50 units

**Requirements:**
- Image formats: JPG, GIF, PNG
- Resolution: 1280x720 (16:9 ratio recommended)
- Max file size: 2MB
- Account must be verified

---

## Video Metadata Optimization

### Title Optimization (Max 100 characters)

**SEO Best Practices 2026:**

1. **Front-load keywords:** Primary keyword in first 5 words
2. **Include duration:** "10 Minute", "30 Minute", "1 Hour"
3. **Target emotion:** "Deep Sleep", "Morning Energy", "Calm Anxiety"
4. **Use power words:** "Powerful", "Guided", "Deep", "Ultimate"

**Examples:**

```
✓ "10 Minute Morning Gratitude Meditation | Manifest Abundance & Joy"
✓ "Deep Sleep Meditation 8 Hours | Release Anxiety & Insomnia"
✓ "30 Minute Guided Manifestation Meditation | Attract Your Goals"

✗ "A Nice Relaxing Meditation Session for Sleep" (too vague)
✗ "Meditation" (not specific)
```

**Template for Meditation Videos:**
```
{DURATION} {TIME_OF_DAY} {THEME} Meditation | {BENEFIT_1} & {BENEFIT_2}
```

### Description Optimization (Max 5,000 characters)

**Structure:**

```markdown
[Hook - First 1-2 sentences, appears "above the fold"]
This 10-minute morning gratitude meditation helps you manifest abundance and start your day with positive energy.

[What viewer will experience]
In this guided meditation, you'll:
• Connect with feelings of gratitude
• Set powerful intentions for your day
• Align with abundance and joy
• Release limiting beliefs

[Timestamps - Critical for SEO and UX]
0:00 - Introduction
0:30 - Settling in and breath awareness
2:00 - Gratitude practice
5:00 - Manifestation visualization
8:30 - Setting intentions
9:45 - Closing and integration

[Call to action]
🔔 Subscribe for daily guided meditations
👍 Like if this meditation resonated with you
💬 Share your manifestations in the comments below

[Related content - Internal links]
More manifestation meditations:
• 30 Minute Deep Manifestation: [LINK]
• Gratitude Sleep Meditation: [LINK]

[Resources - External links]
📱 Download our free meditation app: [LINK]
🎵 Background music: [CREDIT/LINK]

[Tags/Keywords at bottom]
#meditation #gratitude #manifestation #morningroutine #guidedmeditation

[Legal/Disclaimer if needed]
This meditation is for relaxation purposes only...
```

**AI & LLM Optimization (2025-2026):**

- **Rich context:** LLMs like ChatGPT, Perplexity, and Google Gemini parse transcripts and descriptions
- **Semantic keywords:** Use natural language, not keyword stuffing
- **Answer questions:** Include FAQ-style content in description
- **Transcript accuracy:** Ensure captions/transcripts are accurate for AI parsing

### Tags Optimization (Max 500 characters total, 30 tags)

**Tag Strategy:**

```python
# Primary tags (exact match)
primary_tags = [
    "guided meditation",
    "morning meditation",
    "gratitude meditation",
    "manifestation meditation"
]

# Secondary tags (related searches)
secondary_tags = [
    "meditation for beginners",
    "10 minute meditation",
    "positive affirmations",
    "law of attraction"
]

# Long-tail tags (specific)
longtail_tags = [
    "morning gratitude practice",
    "manifest abundance meditation",
    "start your day with gratitude"
]

# Branded tags
branded_tags = [
    "your_channel_name",
    "guided meditation series"
]

# Combine (prioritize primary)
video_tags = primary_tags + secondary_tags + longtail_tags + branded_tags
```

**Tag Best Practices:**
- Include misspellings of popular terms
- Use both singular and plural forms
- Include variations (e.g., "meditate", "meditation", "meditating")
- Match tags to actual search queries (use YouTube autocomplete research)

### Playlist Assignment

**Why playlists matter:**
- Increase session watch time
- Improve content organization
- Boost recommendations
- Create content series

**Assign during upload:**
```python
def add_video_to_playlist(youtube, video_id, playlist_id):
    """Add uploaded video to playlist."""
    request = youtube.playlistItems().insert(
        part="snippet",
        body={
            "snippet": {
                "playlistId": playlist_id,
                "resourceId": {
                    "kind": "youtube#video",
                    "videoId": video_id
                }
            }
        }
    )
    response = request.execute()
    return response
```

**Quota Cost:** 50 units

**Playlist Strategy for Meditation Channel:**
```
- "Morning Meditations" (all morning content)
- "Sleep Meditations by Duration" (5min, 10min, 30min, 1hr, 8hr)
- "Gratitude Meditation Series"
- "Manifestation Meditations"
- "Beginner Meditation Course"
```

### End Screens and Cards (Limited API Support)

**Important Limitation (2026):**
- YouTube API does NOT fully support programmatic end screen/card management
- API access for these features was restricted in recent years
- Must configure manually in YouTube Studio or use third-party tools (TubeBuddy, VidIQ)

**Workaround:**
1. Create template end screen in YouTube Studio
2. Apply to new uploads manually or via bulk tools
3. Focus API automation on core metadata (title, description, tags)

---

## Python Implementation

### Required Libraries

```bash
pip install --upgrade google-api-python-client
pip install --upgrade google-auth-oauthlib google-auth-httplib2
pip install --upgrade httplib2
```

### Complete Upload Script with Error Handling

```python
#!/usr/bin/env python3
"""
YouTube Video Upload Script with Resumable Upload and Retry Logic
Production-ready implementation for automated meditation video publishing
"""

import os
import sys
import time
import random
import pickle
import httplib2
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# OAuth 2.0 scope for uploads
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

# Retry configuration
MAX_RETRIES = 10
RETRIABLE_EXCEPTIONS = (
    httplib2.HttpLib2Error,
    IOError,
    ConnectionError,
    TimeoutError
)
RETRIABLE_STATUS_CODES = [500, 502, 503, 504]

# Set httplib2 retries
httplib2.RETRIES = 1

class YouTubeUploader:
    """Handle YouTube video uploads with retry logic and error handling."""

    def __init__(self, client_secrets_file='client_secrets.json',
                 token_file='token.pickle'):
        """
        Initialize YouTube uploader.

        Args:
            client_secrets_file: Path to OAuth client secrets
            token_file: Path to stored credentials
        """
        self.client_secrets_file = client_secrets_file
        self.token_file = token_file
        self.youtube = self._get_authenticated_service()

    def _get_authenticated_service(self):
        """Authenticate and return YouTube service object."""
        creds = None

        # Load existing credentials
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                creds = pickle.load(token)

        # Refresh or create new credentials
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("Refreshing access token...")
                creds.refresh(Request())
            else:
                print("Running OAuth flow...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.client_secrets_file, SCOPES)
                creds = flow.run_local_server(port=0)

            # Save credentials
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)

        return build('youtube', 'v3', credentials=creds)

    def upload_video(self, video_file, metadata, thumbnail_file=None):
        """
        Upload video with resumable upload protocol.

        Args:
            video_file: Path to video file
            metadata: Video metadata dict
            thumbnail_file: Optional path to thumbnail

        Returns:
            dict: Upload response with video ID
        """
        if not os.path.exists(video_file):
            raise FileNotFoundError(f"Video file not found: {video_file}")

        # Prepare media upload
        media = MediaFileUpload(
            video_file,
            mimetype='video/*',
            resumable=True,
            chunksize=10 * 1024 * 1024  # 10MB chunks
        )

        # Create insert request
        request = self.youtube.videos().insert(
            part=','.join(metadata.keys()),
            body=metadata,
            media_body=media
        )

        # Execute resumable upload with retry logic
        response = self._resumable_upload(request, video_file)

        # Upload thumbnail if provided
        if thumbnail_file and response:
            video_id = response['id']
            self.upload_thumbnail(video_id, thumbnail_file)

        return response

    def _resumable_upload(self, request, video_file):
        """
        Execute resumable upload with exponential backoff retry.

        Args:
            request: MediaUpload request object
            video_file: Path to video file (for logging)

        Returns:
            dict: API response
        """
        response = None
        error = None
        retry = 0

        while response is None:
            try:
                print(f"Uploading {video_file}...")
                status, response = request.next_chunk()

                if status:
                    progress = int(status.progress() * 100)
                    print(f"Upload progress: {progress}%")

                if response:
                    video_id = response['id']
                    print(f"✓ Upload complete! Video ID: {video_id}")
                    print(f"  Watch at: https://www.youtube.com/watch?v={video_id}")
                    return response

            except HttpError as e:
                if e.resp.status in RETRIABLE_STATUS_CODES:
                    error = f"HTTP error {e.resp.status}: {e.content}"
                else:
                    raise

            except RETRIABLE_EXCEPTIONS as e:
                error = f"Retriable error: {str(e)}"

            # Retry with exponential backoff
            if error:
                print(f"✗ {error}")
                retry += 1

                if retry > MAX_RETRIES:
                    print("✗ Maximum retries exceeded. Upload failed.")
                    return None

                sleep_time = random.random() * (2 ** retry)
                print(f"Retrying in {sleep_time:.1f} seconds... (Attempt {retry}/{MAX_RETRIES})")
                time.sleep(sleep_time)

    def upload_thumbnail(self, video_id, thumbnail_file):
        """
        Upload custom thumbnail for video.

        Args:
            video_id: YouTube video ID
            thumbnail_file: Path to thumbnail image
        """
        if not os.path.exists(thumbnail_file):
            print(f"✗ Thumbnail file not found: {thumbnail_file}")
            return

        try:
            print(f"Uploading thumbnail for video {video_id}...")
            request = self.youtube.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(thumbnail_file, mimetype='image/jpeg')
            )
            response = request.execute()
            print(f"✓ Thumbnail uploaded successfully")
            return response

        except HttpError as e:
            print(f"✗ Thumbnail upload failed: {e}")
            return None

    def add_to_playlist(self, video_id, playlist_id):
        """
        Add video to playlist.

        Args:
            video_id: YouTube video ID
            playlist_id: YouTube playlist ID
        """
        try:
            request = self.youtube.playlistItems().insert(
                part="snippet",
                body={
                    "snippet": {
                        "playlistId": playlist_id,
                        "resourceId": {
                            "kind": "youtube#video",
                            "videoId": video_id
                        }
                    }
                }
            )
            response = request.execute()
            print(f"✓ Added to playlist: {playlist_id}")
            return response

        except HttpError as e:
            print(f"✗ Playlist addition failed: {e}")
            return None


def create_meditation_metadata(title, description, duration_minutes,
                                theme, privacy_status='private'):
    """
    Create optimized metadata for meditation video.

    Args:
        title: Video title
        description: Video description
        duration_minutes: Video duration (for tags)
        theme: Meditation theme (gratitude, sleep, manifestation)
        privacy_status: public, private, or unlisted

    Returns:
        dict: Formatted metadata for API
    """
    # Generate optimized tags
    base_tags = [
        "guided meditation",
        "meditation",
        f"{theme} meditation",
        "meditation for beginners",
        "mindfulness",
        "relaxation"
    ]

    duration_tags = [
        f"{duration_minutes} minute meditation",
        f"{duration_minutes}min meditation"
    ]

    theme_tags = {
        'gratitude': ["gratitude practice", "thankfulness", "appreciation"],
        'sleep': ["sleep meditation", "deep sleep", "insomnia relief", "bedtime meditation"],
        'manifestation': ["law of attraction", "manifest", "visualization", "abundance"]
    }

    tags = base_tags + duration_tags + theme_tags.get(theme, [])

    # Format metadata
    metadata = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags[:30],  # Max 30 tags
            "categoryId": "22",  # People & Blogs
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en"
        },
        "status": {
            "privacyStatus": privacy_status,
            "selfDeclaredMadeForKids": False,
            "embeddable": True,
            "publicStatsViewable": True,
            "license": "youtube"
        }
    }

    return metadata


# Example usage
if __name__ == '__main__':
    # Initialize uploader
    uploader = YouTubeUploader(
        client_secrets_file='client_secrets.json',
        token_file='token.pickle'
    )

    # Prepare video metadata
    metadata = create_meditation_metadata(
        title="10 Minute Morning Gratitude Meditation | Manifest Abundance & Joy",
        description="""Start your day with this powerful 10-minute gratitude meditation.

In this guided meditation, you'll:
• Connect with feelings of gratitude
• Set positive intentions for your day
• Align with abundance and joy
• Release limiting beliefs

TIMESTAMPS:
0:00 - Introduction
0:30 - Settling in and breath awareness
2:00 - Gratitude practice
5:00 - Manifestation visualization
8:30 - Setting intentions
9:45 - Closing

🔔 Subscribe for daily guided meditations
👍 Like if this resonated with you

#meditation #gratitude #manifestation #morningroutine""",
        duration_minutes=10,
        theme='gratitude',
        privacy_status='private'  # Start private, publish after review
    )

    # Upload video
    response = uploader.upload_video(
        video_file='/path/to/meditation_video.mp4',
        metadata=metadata,
        thumbnail_file='/path/to/thumbnail.jpg'
    )

    # Add to playlist (optional)
    if response:
        video_id = response['id']
        uploader.add_to_playlist(video_id, 'YOUR_PLAYLIST_ID')
```

### Batch Upload Implementation

```python
#!/usr/bin/env python3
"""
Batch upload multiple meditation videos with progress tracking.
"""

import os
import json
from pathlib import Path
from youtube_uploader import YouTubeUploader, create_meditation_metadata

class BatchUploader:
    """Handle batch video uploads with progress persistence."""

    def __init__(self, uploader, progress_file='upload_progress.json'):
        """
        Initialize batch uploader.

        Args:
            uploader: YouTubeUploader instance
            progress_file: Path to progress tracking file
        """
        self.uploader = uploader
        self.progress_file = progress_file
        self.progress = self._load_progress()

    def _load_progress(self):
        """Load upload progress from file."""
        if os.path.exists(self.progress_file):
            with open(self.progress_file, 'r') as f:
                return json.load(f)
        return {"completed": [], "failed": []}

    def _save_progress(self):
        """Save upload progress to file."""
        with open(self.progress_file, 'w') as f:
            json.dump(self.progress, f, indent=2)

    def upload_batch(self, videos_config):
        """
        Upload multiple videos from configuration.

        Args:
            videos_config: List of dicts with video info

        Format:
            [
                {
                    "video_file": "/path/to/video.mp4",
                    "thumbnail_file": "/path/to/thumb.jpg",
                    "title": "Video title",
                    "description": "Description",
                    "duration_minutes": 10,
                    "theme": "gratitude",
                    "privacy_status": "private",
                    "playlist_id": "PLxxxxxx" (optional)
                },
                ...
            ]
        """
        total = len(videos_config)
        print(f"\n{'='*60}")
        print(f"BATCH UPLOAD: {total} videos queued")
        print(f"{'='*60}\n")

        for idx, config in enumerate(videos_config, 1):
            video_file = config['video_file']

            # Skip if already uploaded
            if video_file in self.progress['completed']:
                print(f"[{idx}/{total}] ⊙ Skipping (already uploaded): {video_file}")
                continue

            print(f"\n[{idx}/{total}] Uploading: {Path(video_file).name}")
            print(f"{'-'*60}")

            try:
                # Create metadata
                metadata = create_meditation_metadata(
                    title=config['title'],
                    description=config['description'],
                    duration_minutes=config['duration_minutes'],
                    theme=config['theme'],
                    privacy_status=config.get('privacy_status', 'private')
                )

                # Upload video
                response = self.uploader.upload_video(
                    video_file=video_file,
                    metadata=metadata,
                    thumbnail_file=config.get('thumbnail_file')
                )

                if response:
                    video_id = response['id']

                    # Add to playlist if specified
                    if config.get('playlist_id'):
                        self.uploader.add_to_playlist(video_id, config['playlist_id'])

                    # Track success
                    self.progress['completed'].append(video_file)
                    self._save_progress()

                    print(f"✓ SUCCESS [{idx}/{total}]")
                else:
                    # Track failure
                    self.progress['failed'].append({
                        "video_file": video_file,
                        "error": "Upload returned None"
                    })
                    self._save_progress()
                    print(f"✗ FAILED [{idx}/{total}]")

            except Exception as e:
                print(f"✗ ERROR: {str(e)}")
                self.progress['failed'].append({
                    "video_file": video_file,
                    "error": str(e)
                })
                self._save_progress()

        # Summary
        print(f"\n{'='*60}")
        print(f"BATCH UPLOAD COMPLETE")
        print(f"{'='*60}")
        print(f"✓ Successful: {len(self.progress['completed'])}/{total}")
        print(f"✗ Failed: {len(self.progress['failed'])}/{total}")

        if self.progress['failed']:
            print(f"\nFailed uploads:")
            for failure in self.progress['failed']:
                print(f"  - {failure['video_file']}: {failure['error']}")


# Example usage
if __name__ == '__main__':
    # Initialize uploader
    uploader = YouTubeUploader()
    batch = BatchUploader(uploader)

    # Configure batch upload
    videos_config = [
        {
            "video_file": "/path/to/meditation_5min.mp4",
            "thumbnail_file": "/path/to/thumb_5min.jpg",
            "title": "5 Minute Quick Gratitude Meditation | Morning Reset",
            "description": "Quick morning gratitude practice...",
            "duration_minutes": 5,
            "theme": "gratitude",
            "privacy_status": "private",
            "playlist_id": "PLxxxxxx"
        },
        {
            "video_file": "/path/to/meditation_10min.mp4",
            "thumbnail_file": "/path/to/thumb_10min.jpg",
            "title": "10 Minute Morning Gratitude Meditation | Manifest Abundance",
            "description": "Deepen your gratitude practice...",
            "duration_minutes": 10,
            "theme": "gratitude",
            "privacy_status": "private",
            "playlist_id": "PLxxxxxx"
        },
        # Add more videos...
    ]

    # Execute batch upload
    batch.upload_batch(videos_config)
```

---

## Quota Management

### Daily Quota Limits

- **Default allocation:** 10,000 units/day
- **Reset time:** Midnight Pacific Time (PT)
- **No rollover:** Unused quota does not carry over

### Operation Costs

| Operation | Quota Cost | Example |
|-----------|-----------|---------|
| **Video upload** | 1,600 units | Upload one meditation video |
| **Thumbnail upload** | 50 units | Set custom thumbnail |
| **Playlist insertion** | 50 units | Add video to playlist |
| **Video update** | 50 units | Modify title, description, etc. |
| **Video list** | 1 unit | Retrieve video details |
| **Search** | 100 units | Search for videos |
| **Video delete** | 50 units | Remove video |

### Quota Calculator

**Example: Daily bulk upload workflow**

```
Operation                    | Cost  | Count | Total
----------------------------|-------|-------|-------
Upload 5 meditation videos   | 1,600 | 5     | 8,000
Upload 5 thumbnails          | 50    | 5     | 250
Add 5 videos to playlists    | 50    | 5     | 250
Update 2 video metadata      | 50    | 2     | 100
List uploaded videos         | 1     | 5     | 5
----------------------------|-------|-------|-------
TOTAL                        |       |       | 8,605 / 10,000
```

**Maximum daily uploads with default quota:**
- Videos only: ~6 uploads (6 × 1,600 = 9,600)
- Videos + thumbnails + playlists: ~5 complete uploads (5 × 1,700 = 8,500)

### Quota Optimization Strategies

#### 1. Use `fields` Parameter

Reduce bandwidth and processing by requesting only needed fields:

```python
# Bad: Returns all fields (no quota savings, but slower)
request = youtube.videos().list(
    part="snippet,contentDetails,statistics",
    id=video_id
)

# Good: Return only specific fields
request = youtube.videos().list(
    part="snippet,contentDetails,statistics",
    id=video_id,
    fields="items(id,snippet(title,description),statistics(viewCount))"
)
```

#### 2. Implement Response Caching

```python
import time
from functools import wraps

def cache_response(ttl_seconds=3600):
    """Cache API responses to reduce quota usage."""
    cache = {}

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            cache_key = (func.__name__, str(args), str(kwargs))

            if cache_key in cache:
                result, timestamp = cache[cache_key]
                if time.time() - timestamp < ttl_seconds:
                    print(f"✓ Cache hit: {func.__name__}")
                    return result

            result = func(*args, **kwargs)
            cache[cache_key] = (result, time.time())
            return result

        return wrapper
    return decorator

@cache_response(ttl_seconds=3600)
def get_video_details(youtube, video_id):
    """Get video details with 1-hour cache."""
    request = youtube.videos().list(
        part="snippet,statistics",
        id=video_id
    )
    return request.execute()
```

#### 3. Use ETags for Conditional Requests

```python
def get_video_with_etag(youtube, video_id, etag=None):
    """Use ETags to avoid fetching unchanged data."""
    headers = {}
    if etag:
        headers['If-None-Match'] = etag

    try:
        request = youtube.videos().list(
            part="snippet",
            id=video_id,
            headers=headers
        )
        response = request.execute()

        # Store new ETag for next request
        new_etag = response.get('etag')
        return response, new_etag

    except HttpError as e:
        if e.resp.status == 304:
            print("✓ Data unchanged (304 Not Modified)")
            return None, etag
        raise
```

#### 4. Batch Requests (Where Supported)

```python
from googleapiclient.http import BatchHttpRequest

def batch_callback(request_id, response, exception):
    """Handle batch request responses."""
    if exception:
        print(f"Request {request_id} failed: {exception}")
    else:
        print(f"Request {request_id} succeeded: {response['id']}")

def get_multiple_videos(youtube, video_ids):
    """Fetch multiple videos in batch (saves quota vs individual requests)."""
    batch = BatchHttpRequest(callback=batch_callback)

    for idx, video_id in enumerate(video_ids):
        batch.add(
            youtube.videos().list(
                part="snippet,statistics",
                id=video_id
            ),
            request_id=str(idx)
        )

    batch.execute()
```

#### 5. GZIP Compression

```python
import httplib2

# Enable GZIP compression for all requests
http = httplib2.Http()
http.force_exception_to_status_code = True

youtube = build('youtube', 'v3',
                credentials=creds,
                http=http,
                static_discovery=False)
```

### Requesting Quota Increase

**When to request:**
- Default quota insufficient for legitimate use case
- Already optimized API usage (caching, fields parameter, batching)
- Compliance with YouTube API Terms of Service

**How to request:**

1. **Audit form:** [YouTube API Services - Audit and Quota Extension Form](https://support.google.com/youtube/contact/yt_api_form)

2. **Required information:**
   - Project details and OAuth client ID
   - Current quota usage analysis
   - Optimization steps already taken
   - Justification for higher quota
   - Expected daily API call volume
   - Description of application and user benefit

3. **Review process:**
   - YouTube API Services team reviews submission
   - May request additional information
   - Approval based on:
     - Compliance with Terms of Service
     - Demonstrated optimization efforts
     - Legitimate use case
     - No abuse/spam patterns

4. **Approval timeline:**
   - Response typically within 2-4 weeks
   - May be faster for urgent, well-justified requests

**Tips for approval:**
- Document optimization efforts (caching, field selection, batching)
- Show quota usage logs demonstrating efficiency
- Clearly explain user benefit and value proposition
- Ensure full ToS compliance
- Provide analytics showing responsible usage patterns

**Free quota increases:**
- No monetary cost for quota increase
- Google does not charge per-unit above default quota
- Focus is on responsible API usage, not payment

---

## Production Best Practices

### 1. Error Handling and Logging

```python
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'upload_{datetime.now().strftime("%Y%m%d")}.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def upload_with_logging(uploader, video_file, metadata):
    """Upload video with comprehensive logging."""
    try:
        logger.info(f"Starting upload: {video_file}")
        logger.info(f"Metadata: {metadata['snippet']['title']}")

        response = uploader.upload_video(video_file, metadata)

        if response:
            logger.info(f"Upload successful: {response['id']}")
            logger.info(f"URL: https://www.youtube.com/watch?v={response['id']}")
        else:
            logger.error(f"Upload failed: No response")

        return response

    except Exception as e:
        logger.exception(f"Upload error: {str(e)}")
        raise
```

### 2. Rate Limiting

```python
import time
from datetime import datetime, timedelta

class RateLimiter:
    """Prevent quota exhaustion with rate limiting."""

    def __init__(self, quota_limit=10000, reset_hour=0):
        """
        Initialize rate limiter.

        Args:
            quota_limit: Daily quota limit
            reset_hour: Hour when quota resets (PT midnight = 0)
        """
        self.quota_limit = quota_limit
        self.reset_hour = reset_hour
        self.quota_used = 0
        self.last_reset = datetime.now()

    def check_and_wait(self, operation_cost):
        """
        Check quota and wait if necessary.

        Args:
            operation_cost: Quota cost of next operation

        Raises:
            QuotaExceededError: If quota exceeded and won't reset soon
        """
        # Reset quota at midnight PT
        now = datetime.now()
        if now.hour == self.reset_hour and now.day != self.last_reset.day:
            self.quota_used = 0
            self.last_reset = now
            print("✓ Daily quota reset")

        # Check if operation would exceed quota
        if self.quota_used + operation_cost > self.quota_limit:
            next_reset = now.replace(hour=self.reset_hour, minute=0, second=0)
            if next_reset <= now:
                next_reset += timedelta(days=1)

            wait_seconds = (next_reset - now).total_seconds()

            if wait_seconds > 3600:  # More than 1 hour
                raise QuotaExceededError(
                    f"Quota exceeded. Resets in {wait_seconds/3600:.1f} hours"
                )

            print(f"⏳ Quota limit reached. Waiting {wait_seconds/60:.1f} minutes...")
            time.sleep(wait_seconds + 60)  # Wait until after reset
            self.quota_used = 0

        self.quota_used += operation_cost
        print(f"Quota used: {self.quota_used}/{self.quota_limit}")

class QuotaExceededError(Exception):
    """Raised when quota exceeded and won't reset soon."""
    pass

# Usage
limiter = RateLimiter(quota_limit=10000)

for video_config in videos:
    limiter.check_and_wait(operation_cost=1600)  # Video upload cost
    upload_video(video_config)
```

### 3. Secure Credential Management

```python
import os
from google.cloud import secretmanager

def get_credentials_from_secret_manager(project_id, secret_id):
    """
    Retrieve credentials from Google Cloud Secret Manager.

    Args:
        project_id: GCP project ID
        secret_id: Secret name

    Returns:
        str: Secret value (client_secrets.json content)
    """
    client = secretmanager.SecretManagerServiceClient()
    name = f"projects/{project_id}/secrets/{secret_id}/versions/latest"

    response = client.access_secret_version(request={"name": name})
    return response.payload.data.decode('UTF-8')

# Environment variable approach (simpler)
CLIENT_SECRETS = os.getenv('YOUTUBE_CLIENT_SECRETS')
if not CLIENT_SECRETS:
    raise ValueError("YOUTUBE_CLIENT_SECRETS environment variable not set")
```

### 4. Upload Progress Monitoring

```python
class ProgressTracker:
    """Track and display upload progress."""

    def __init__(self, total_videos):
        self.total = total_videos
        self.completed = 0
        self.failed = 0
        self.start_time = time.time()

    def update(self, success=True):
        """Update progress counters."""
        if success:
            self.completed += 1
        else:
            self.failed += 1

        self.display()

    def display(self):
        """Display progress bar and stats."""
        processed = self.completed + self.failed
        percent = (processed / self.total) * 100
        elapsed = time.time() - self.start_time

        if processed > 0:
            avg_time = elapsed / processed
            remaining = (self.total - processed) * avg_time
        else:
            remaining = 0

        bar_length = 40
        filled = int(bar_length * processed / self.total)
        bar = '█' * filled + '░' * (bar_length - filled)

        print(f"\r[{bar}] {percent:.1f}% | "
              f"✓ {self.completed} ✗ {self.failed} | "
              f"ETA: {remaining/60:.1f}m", end='')

        if processed == self.total:
            print()  # New line when complete

# Usage
tracker = ProgressTracker(total_videos=len(videos))
for video in videos:
    try:
        upload_video(video)
        tracker.update(success=True)
    except Exception:
        tracker.update(success=False)
```

### 5. Metadata Validation

```python
def validate_metadata(metadata):
    """
    Validate metadata before upload to prevent API errors.

    Args:
        metadata: Metadata dict

    Returns:
        tuple: (is_valid, errors)
    """
    errors = []

    # Title validation
    title = metadata.get('snippet', {}).get('title', '')
    if not title:
        errors.append("Title is required")
    elif len(title) > 100:
        errors.append(f"Title too long: {len(title)}/100 characters")

    # Description validation
    description = metadata.get('snippet', {}).get('description', '')
    if len(description) > 5000:
        errors.append(f"Description too long: {len(description)}/5000 characters")

    # Tags validation
    tags = metadata.get('snippet', {}).get('tags', [])
    if len(tags) > 30:
        errors.append(f"Too many tags: {len(tags)}/30")

    total_tag_length = sum(len(tag) for tag in tags)
    if total_tag_length > 500:
        errors.append(f"Tags total too long: {total_tag_length}/500 characters")

    # Privacy status validation
    privacy = metadata.get('status', {}).get('privacyStatus')
    if privacy not in ['public', 'private', 'unlisted']:
        errors.append(f"Invalid privacy status: {privacy}")

    # Category validation
    category = metadata.get('snippet', {}).get('categoryId')
    if not category:
        errors.append("Category ID is required")

    return len(errors) == 0, errors

# Usage
metadata = create_meditation_metadata(...)
is_valid, errors = validate_metadata(metadata)

if not is_valid:
    print("✗ Metadata validation failed:")
    for error in errors:
        print(f"  - {error}")
    sys.exit(1)
```

### 6. Scheduled Publishing Automation

```python
from datetime import datetime, timedelta

def schedule_batch_publishing(uploader, videos_config,
                               start_date, interval_hours=24):
    """
    Upload videos with scheduled publish times.

    Args:
        uploader: YouTubeUploader instance
        videos_config: List of video configurations
        start_date: First publish datetime
        interval_hours: Hours between publishes
    """
    publish_time = start_date

    for config in videos_config:
        # Set scheduled publish time
        config['metadata']['status']['privacyStatus'] = 'private'
        config['metadata']['status']['publishAt'] = publish_time.isoformat() + 'Z'

        print(f"Scheduling: {config['title']}")
        print(f"  Publish at: {publish_time}")

        # Upload
        response = uploader.upload_video(
            video_file=config['video_file'],
            metadata=config['metadata']
        )

        if response:
            print(f"✓ Scheduled successfully")

        # Increment publish time
        publish_time += timedelta(hours=interval_hours)

# Usage: Schedule 7 videos, one per day starting tomorrow at 8am
start_date = datetime.now().replace(hour=8, minute=0, second=0) + timedelta(days=1)
schedule_batch_publishing(uploader, videos_config, start_date, interval_hours=24)
```

---

## Additional Resources

### Official Documentation
- [YouTube Data API Reference](https://developers.google.com/youtube/v3/docs)
- [Upload a Video Guide](https://developers.google.com/youtube/v3/guides/uploading_a_video)
- [Resumable Upload Protocol](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol)
- [OAuth 2.0 Authentication](https://developers.google.com/youtube/v3/guides/authentication)
- [Quota Calculator](https://developers.google.com/youtube/v3/determine_quota_cost)
- [Quota Audit Form](https://support.google.com/youtube/contact/yt_api_form)

### Python Libraries
- [google-api-python-client](https://github.com/googleapis/google-api-python-client)
- [google-auth](https://googleapis.dev/python/google-auth/latest/)
- [google-auth-oauthlib](https://github.com/googleapis/google-auth-library-python-oauthlib)

### Community Resources
- [Official API Samples (GitHub)](https://github.com/youtube/api-samples)
- [YouTube API Issue Tracker](https://issuetracker.google.com/issues?q=componentid:186900)
- [Stack Overflow - YouTube API](https://stackoverflow.com/questions/tagged/youtube-api)

### Third-Party Tools
- **TubeBuddy**: Bulk operations, analytics (limited API access post-2024)
- **VidIQ**: SEO optimization, analytics
- **Zapier/Make**: No-code automation workflows
- **n8n**: Self-hosted workflow automation

---

## Summary

### Key Takeaways

1. **Authentication:** OAuth 2.0 is required for uploads (service accounts don't work)
2. **Upload Method:** Use resumable upload protocol for reliability
3. **Quota:** Default 10,000 units/day; video upload = 1,600 units (~6 daily uploads)
4. **Optimization:** Implement caching, ETags, field selection, and GZIP compression
5. **Metadata:** Front-load keywords in titles, use structured descriptions with timestamps
6. **Error Handling:** Implement exponential backoff retry logic for network issues
7. **Batch Uploads:** Track progress, handle failures gracefully, respect rate limits
8. **Security:** Never hardcode credentials; use encrypted storage/secret managers

### Recommended Workflow for Meditation Channel

```
1. Generate meditation videos (5min, 10min, 20min, 30min, 60min)
2. Create optimized thumbnails (1280x720, <2MB)
3. Validate all metadata
4. Upload as private with scheduled publish times
5. Monitor quota usage
6. Review uploaded videos in YouTube Studio
7. Publish or adjust schedule as needed
8. Track performance and iterate
```

### Next Steps

1. Set up OAuth 2.0 credentials
2. Implement basic upload script
3. Test with single video upload
4. Add error handling and retry logic
5. Implement batch upload capability
6. Set up quota monitoring
7. Create scheduled publishing pipeline
8. Monitor and optimize based on analytics

---

**Last Updated:** January 26, 2026
**API Version:** YouTube Data API v3
**Python Version:** 3.8+
