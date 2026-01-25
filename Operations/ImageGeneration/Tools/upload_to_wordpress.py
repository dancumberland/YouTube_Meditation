# ABOUTME: Upload generated featured images to WordPress
# ABOUTME: Replaces existing featured images for published articles

import os
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load environment
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
load_dotenv(PROJECT_ROOT / ".env")

WP_URL = os.getenv("WP_SITE_URL")
WP_USER = os.getenv("WP_USER")
WP_APP_PASSWORD = os.getenv("Wordpress_Rest_API_KEY")

AUTH = (WP_USER, WP_APP_PASSWORD)
IMAGES_DIR = Path(__file__).parent.parent / "Generated" / "Final"

# Articles to update (slug -> webp filename)
ARTICLES = [
    "career-change-at-40",
    "career-change-at-50",
    "career-pivot-how-to",
    "complete-guide-changing-careers",
    "finding-yourself",
    "identity-crisis",
    "know-yourself-guide",
    "leaving-corporate-job",
    "mid-life-career-change",
    "quit-my-job-guide",
]


def get_post_by_slug(slug: str) -> dict | None:
    """Find a post by its slug."""
    url = f"{WP_URL}/wp-json/wp/v2/posts"
    params = {"slug": slug, "status": "publish,draft,pending,private"}
    resp = requests.get(url, auth=AUTH, params=params)
    if resp.status_code == 200 and resp.json():
        return resp.json()[0]
    return None


def upload_image(image_path: Path, title: str) -> dict | None:
    """Upload image to WordPress media library."""
    url = f"{WP_URL}/wp-json/wp/v2/media"

    with open(image_path, "rb") as f:
        files = {
            "file": (image_path.name, f, "image/webp")
        }
        data = {
            "title": title,
            "alt_text": title,
        }
        resp = requests.post(url, auth=AUTH, files=files, data=data)

    if resp.status_code == 201:
        return resp.json()
    else:
        print(f"  Upload failed: {resp.status_code} - {resp.text[:200]}")
        return None


def set_featured_image(post_id: int, media_id: int) -> bool:
    """Set the featured image for a post."""
    url = f"{WP_URL}/wp-json/wp/v2/posts/{post_id}"
    data = {"featured_media": media_id}
    resp = requests.post(url, auth=AUTH, json=data)
    return resp.status_code == 200


def main():
    print("WordPress Featured Image Upload")
    print("=" * 60)

    results = {"success": [], "failed": []}

    for slug in ARTICLES:
        print(f"\n{slug}:")

        # Find the post
        post = get_post_by_slug(slug)
        if not post:
            print(f"  ❌ Post not found")
            results["failed"].append((slug, "Post not found"))
            continue

        post_id = post["id"]
        title = post["title"]["rendered"]
        print(f"  Found post #{post_id}: {title[:50]}...")

        # Find the image
        image_path = IMAGES_DIR / f"{slug}_featured.webp"
        if not image_path.exists():
            print(f"  ❌ Image not found: {image_path.name}")
            results["failed"].append((slug, "Image not found"))
            continue

        # Upload image
        print(f"  Uploading {image_path.name}...")
        media = upload_image(image_path, f"{title} - Featured Image")
        if not media:
            results["failed"].append((slug, "Upload failed"))
            continue

        media_id = media["id"]
        print(f"  Uploaded as media #{media_id}")

        # Set as featured image
        if set_featured_image(post_id, media_id):
            print(f"  ✅ Featured image updated")
            results["success"].append(slug)
        else:
            print(f"  ❌ Failed to set featured image")
            results["failed"].append((slug, "Set featured failed"))

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Success: {len(results['success'])}/{len(ARTICLES)}")
    if results["failed"]:
        print(f"\nFailed:")
        for slug, reason in results["failed"]:
            print(f"  - {slug}: {reason}")


if __name__ == "__main__":
    main()
