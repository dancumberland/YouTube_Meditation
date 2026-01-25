#!/usr/bin/env python3
# ABOUTME: CLI tool for publishing articles from the pipeline to WordPress.
# ABOUTME: Uses WordPress REST API with application password authentication.

import argparse
import sqlite3
import json
import os
import re
import base64
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any

# Try to load dotenv, fall back to manual parsing if not available
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent.parent / ".env")
except ImportError:
    # Manual .env loading
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip())


# Database path relative to this script
DB_PATH = Path(__file__).parent.parent / "Operations" / "content_pipeline.db"
CONTENT_PATH = Path(__file__).parent.parent / "Pipeline" / "ContentQueue" / "IN_PROGRESS"

# WordPress config from environment
WP_SITE_URL = os.getenv("WP_SITE_URL", "").rstrip("/")
WP_USERNAME = os.getenv("WP_USERNAME", "")
WP_APP_PASSWORD = os.getenv("WP_APP_PASSWORD", "")


def get_connection():
    """Get database connection."""
    return sqlite3.connect(DB_PATH)


def parse_final_content(slug: str) -> Optional[Dict[str, Any]]:
    """Parse the 08_final.md file to extract SEO elements and content."""
    final_path = CONTENT_PATH / slug / "08_final.md"

    if not final_path.exists():
        return None

    content = final_path.read_text()

    # Extract meta title
    title_match = re.search(r"### Meta Title \(Final\)\s*```\s*(.+?)\s*```", content, re.DOTALL)
    meta_title = title_match.group(1).strip() if title_match else None

    # Extract meta description
    desc_match = re.search(r"### Meta Description \(Final\)\s*```\s*(.+?)\s*```", content, re.DOTALL)
    meta_desc = desc_match.group(1).strip() if desc_match else None

    # Extract URL slug
    slug_match = re.search(r"### URL Slug \(Final\)\s*```\s*(.+?)\s*```", content, re.DOTALL)
    url_slug = slug_match.group(1).strip() if slug_match else f"/{slug}"

    # Extract the final article content (after "## Final Article" section)
    # Try multiple possible section headers
    for header in ["## Final Article Content", "## Final Article"]:
        article_match = re.search(
            rf"{re.escape(header)}\s*(.+?)(?=\n## Agent Pipeline|\n## Feedback Loop|\n---\s*\n\*|$)",
            content, re.DOTALL
        )
        if article_match:
            article_content = article_match.group(1).strip()
            break
    else:
        article_content = None

    # Extract schema markup
    schema_match = re.search(r"### Article Schema.*?```json\s*(.+?)\s*```", content, re.DOTALL)
    schema = schema_match.group(1).strip() if schema_match else None

    # Extract FAQ schema
    faq_match = re.search(r"### FAQPage Schema.*?```json\s*(.+?)\s*```", content, re.DOTALL)
    faq_schema = faq_match.group(1).strip() if faq_match else None

    return {
        "meta_title": meta_title,
        "meta_description": meta_desc,
        "url_slug": url_slug.lstrip("/"),
        "article_content": article_content,
        "article_schema": schema,
        "faq_schema": faq_schema,
    }


def markdown_to_html(markdown: str) -> str:
    """Convert markdown to HTML for WordPress."""
    html = markdown

    # Convert headers
    html = re.sub(r"^### (.+)$", r"<h3>\1</h3>", html, flags=re.MULTILINE)
    html = re.sub(r"^## (.+)$", r"<h2>\1</h2>", html, flags=re.MULTILINE)
    html = re.sub(r"^# (.+)$", r"<h1>\1</h1>", html, flags=re.MULTILINE)

    # Convert bold and italic
    html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html)
    html = re.sub(r"\*(.+?)\*", r"<em>\1</em>", html)

    # Convert links
    html = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', html)

    # Convert blockquotes
    lines = html.split("\n")
    in_blockquote = False
    result = []
    for line in lines:
        if line.startswith("> "):
            if not in_blockquote:
                result.append("<blockquote>")
                in_blockquote = True
            result.append(line[2:])
        else:
            if in_blockquote:
                result.append("</blockquote>")
                in_blockquote = False
            result.append(line)
    if in_blockquote:
        result.append("</blockquote>")
    html = "\n".join(result)

    # Convert bullet lists
    lines = html.split("\n")
    in_list = False
    result = []
    for line in lines:
        if line.startswith("- "):
            if not in_list:
                result.append("<ul>")
                in_list = True
            result.append(f"<li>{line[2:]}</li>")
        else:
            if in_list:
                result.append("</ul>")
                in_list = False
            result.append(line)
    if in_list:
        result.append("</ul>")
    html = "\n".join(result)

    # Convert paragraphs (lines with text that aren't already in tags)
    lines = html.split("\n")
    result = []
    for line in lines:
        stripped = line.strip()
        if stripped and not stripped.startswith("<"):
            result.append(f"<p>{stripped}</p>")
        else:
            result.append(line)
    html = "\n".join(result)

    return html


def publish_to_wordpress(parsed: Dict[str, Any], status: str = "draft") -> Dict[str, Any]:
    """Publish article to WordPress via REST API."""
    if not all([WP_SITE_URL, WP_USERNAME, WP_APP_PASSWORD]):
        raise ValueError("WordPress credentials not configured. Check .env file.")

    # Convert markdown content to HTML
    html_content = markdown_to_html(parsed["article_content"]) if parsed["article_content"] else ""

    # Prepare post data
    post_data = {
        "title": parsed["meta_title"] or "Untitled",
        "content": html_content,
        "status": status,
        "slug": parsed["url_slug"],
        "meta": {
            "yoast_wpseo_metadesc": parsed["meta_description"] or "",
        }
    }

    # Make API request using urllib
    api_url = f"{WP_SITE_URL}/wp-json/wp/v2/posts"
    data = json.dumps(post_data).encode("utf-8")

    # Create Basic Auth header
    credentials = f"{WP_USERNAME}:{WP_APP_PASSWORD.replace(' ', '')}"
    auth_header = base64.b64encode(credentials.encode()).decode()

    request = urllib.request.Request(
        api_url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Basic {auth_header}"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if e.fp else "No response body"
        raise Exception(f"WordPress API error: {e.code} - {error_body}")


def preview(args):
    """Preview what would be published without actually publishing."""
    parsed = parse_final_content(args.slug)

    if not parsed:
        print(f"Error: No 08_final.md found for '{args.slug}'")
        return

    print(f"\n{'=' * 60}")
    print(f"PUBLISH PREVIEW: {args.slug}")
    print(f"{'=' * 60}")

    print(f"\n📝 META TITLE:")
    print(f"   {parsed['meta_title'] or 'Not found'}")

    print(f"\n📄 META DESCRIPTION:")
    print(f"   {parsed['meta_description'] or 'Not found'}")

    print(f"\n🔗 URL SLUG:")
    print(f"   /{parsed['url_slug']}")

    print(f"\n📊 CONTENT:")
    if parsed['article_content']:
        word_count = len(parsed['article_content'].split())
        print(f"   {word_count} words")
        print(f"   First 200 chars: {parsed['article_content'][:200]}...")
    else:
        print("   ⚠️  No article content found in 08_final.md")
        print("   Looking for '## Final Article Content' section")

    print(f"\n📋 SCHEMA MARKUP:")
    print(f"   Article schema: {'✅ Found' if parsed['article_schema'] else '❌ Not found'}")
    print(f"   FAQ schema: {'✅ Found' if parsed['faq_schema'] else '❌ Not found'}")

    # Check database status
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT current_stage, status, final_aio_score, wordpress_post_id
        FROM articles WHERE slug = ?
    ''', (args.slug,))
    row = cursor.fetchone()
    conn.close()

    print(f"\n🗄️  DATABASE STATUS:")
    if row:
        stage, status, aio, wp_id = row
        print(f"   Stage: {stage}")
        print(f"   Status: {status}")
        print(f"   AIO Score: {aio or '-'}")
        print(f"   WordPress ID: {wp_id or 'Not published'}")

        if stage < 8:
            print(f"\n⚠️  WARNING: Article not at stage 8 (currently at stage {stage})")
        if wp_id:
            print(f"\n⚠️  WARNING: Already published as WordPress post #{wp_id}")
    else:
        print("   ❌ Article not found in database")

    print()


def publish(args):
    """Publish article to WordPress."""
    # Check database status first
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, current_stage, status, wordpress_post_id
        FROM articles WHERE slug = ?
    ''', (args.slug,))
    row = cursor.fetchone()

    if not row:
        print(f"Error: Article '{args.slug}' not found in database.")
        conn.close()
        return

    article_id, stage, status, existing_wp_id = row

    if stage < 8 and not args.force:
        print(f"Error: Article not at stage 8 (currently at stage {stage}).")
        print("Use --force to publish anyway.")
        conn.close()
        return

    if existing_wp_id and not args.force:
        print(f"Error: Article already published as WordPress post #{existing_wp_id}.")
        print("Use --force to create a new post anyway.")
        conn.close()
        return

    # Parse content
    parsed = parse_final_content(args.slug)
    if not parsed:
        print(f"Error: No 08_final.md found for '{args.slug}'")
        conn.close()
        return

    if not parsed['article_content']:
        print("Error: No article content found in 08_final.md")
        print("Looking for '## Final Article Content' section")
        conn.close()
        return

    # Determine status
    wp_status = "publish" if args.publish else "draft"

    print(f"\nPublishing '{args.slug}' to WordPress as {wp_status}...")

    try:
        result = publish_to_wordpress(parsed, status=wp_status)
        wp_post_id = result.get("id")
        wp_link = result.get("link")

        # Update database
        cursor.execute('''
            UPDATE articles
            SET wordpress_post_id = ?,
                wordpress_status = ?,
                published_at = CURRENT_TIMESTAMP,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (wp_post_id, wp_status, article_id))
        conn.commit()

        print(f"\n✅ SUCCESS!")
        print(f"   WordPress Post ID: {wp_post_id}")
        print(f"   Status: {wp_status}")
        print(f"   URL: {wp_link}")

    except Exception as e:
        print(f"\n❌ FAILED: {e}")

    conn.close()


def status(args):
    """Show publishing status for all articles."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT slug, title, current_stage, status,
               wordpress_post_id, wordpress_status, published_at
        FROM articles
        ORDER BY current_stage DESC, published_at DESC
    ''')

    articles = cursor.fetchall()
    conn.close()

    if not articles:
        print("\nNo articles in pipeline.")
        return

    print(f"\n{'=' * 80}")
    print(f"{'PUBLISHING STATUS':^80}")
    print(f"{'=' * 80}")
    print(f"{'Slug':<25} {'Stage':>6} {'Pipeline':>10} {'WP ID':>8} {'WP Status':<12} {'Published':<12}")
    print("-" * 80)

    for article in articles:
        slug, title, stage, pipeline_status, wp_id, wp_status, published = article
        slug_display = (slug or title or "Untitled")[:24]
        wp_id_str = str(wp_id) if wp_id else "-"
        wp_status_str = wp_status or "-"
        published_str = published[:10] if published else "-"

        # Color coding
        if wp_id:
            status_color = "\033[92m"  # Green
        elif stage == 8:
            status_color = "\033[93m"  # Yellow - ready
        else:
            status_color = "\033[90m"  # Gray
        reset = "\033[0m"

        print(f"{status_color}{slug_display:<25} {stage:>6} {pipeline_status:>10} {wp_id_str:>8} {wp_status_str:<12} {published_str:<12}{reset}")

    print()


def main():
    parser = argparse.ArgumentParser(
        description="WordPress Publishing CLI - Publish pipeline articles to WordPress"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Preview command
    preview_parser = subparsers.add_parser("preview", help="Preview what would be published")
    preview_parser.add_argument("slug", help="Article slug")
    preview_parser.set_defaults(func=preview)

    # Publish command
    publish_parser = subparsers.add_parser("publish", help="Publish article to WordPress")
    publish_parser.add_argument("slug", help="Article slug")
    publish_parser.add_argument("--publish", "-p", action="store_true",
                                help="Publish immediately (default: draft)")
    publish_parser.add_argument("--force", "-f", action="store_true",
                                help="Force publish even if not at stage 8 or already published")
    publish_parser.set_defaults(func=publish)

    # Status command
    status_parser = subparsers.add_parser("status", help="Show publishing status")
    status_parser.set_defaults(func=status)

    args = parser.parse_args()

    if args.command:
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
