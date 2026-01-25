#!/usr/bin/env python3
# ABOUTME: CLI tool for managing the content pipeline database.
# ABOUTME: Tracks articles through 8 agent stages with quality scores and WordPress integration.

import argparse
import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import Optional

# Database path relative to this script
DB_PATH = Path(__file__).parent.parent / "Operations" / "content_pipeline.db"

AGENT_NAMES = {
    1: "Research",
    2: "Brief",
    3: "Draft",
    4: "Verification",
    5: "Technical",
    6: "Brand Voice",
    7: "Engagement",
    8: "Finalization"
}

STATUS_COLORS = {
    "pending": "\033[93m",      # Yellow
    "processing": "\033[94m",   # Blue
    "complete": "\033[92m",     # Green
    "error": "\033[91m",        # Red
    "published": "\033[95m",    # Magenta
}
RESET = "\033[0m"


def get_connection():
    """Get database connection."""
    return sqlite3.connect(DB_PATH)


def status(args):
    """Show overall pipeline status."""
    conn = get_connection()
    cursor = conn.cursor()

    print(f"\n{'=' * 60}")
    print(f"{'CONTENT PIPELINE STATUS':^60}")
    print(f"{'=' * 60}\n")

    # Count articles at each stage
    print(f"{'Stage':<20} {'Pending':>10} {'Processing':>12} {'Complete':>10} {'Error':>8}")
    print("-" * 60)

    for stage in range(9):  # 0-8, where 8 means all stages complete
        if stage == 0:
            stage_name = "0. Not Started"
        elif stage == 8:
            stage_name = "8. All Complete"
        else:
            stage_name = f"{stage}. {AGENT_NAMES.get(stage, 'Unknown')}"

        cursor.execute('''
            SELECT
                SUM(CASE WHEN current_stage = ? AND status = 'pending' THEN 1 ELSE 0 END),
                SUM(CASE WHEN current_stage = ? AND status = 'processing' THEN 1 ELSE 0 END),
                SUM(CASE WHEN current_stage = ? AND status = 'complete' THEN 1 ELSE 0 END),
                SUM(CASE WHEN current_stage = ? AND status = 'error' THEN 1 ELSE 0 END)
            FROM articles
        ''', (stage, stage, stage, stage))

        pending, processing, complete, error = cursor.fetchone()
        pending = pending or 0
        processing = processing or 0
        complete = complete or 0
        error = error or 0

        print(f"{stage_name:<20} {pending:>10} {processing:>12} {complete:>10} {error:>8}")

    # Summary
    cursor.execute('SELECT COUNT(*) FROM articles')
    total = cursor.fetchone()[0]

    cursor.execute('SELECT COUNT(*) FROM articles WHERE current_stage = 8 AND status = "complete"')
    fully_complete = cursor.fetchone()[0]

    cursor.execute('SELECT COUNT(*) FROM articles WHERE wordpress_post_id IS NOT NULL')
    published = cursor.fetchone()[0]

    print("-" * 60)
    print(f"{'TOTAL':>20} {total:>10} articles")
    print(f"{'FULLY COMPLETE':>20} {fully_complete:>10} articles")
    print(f"{'PUBLISHED':>20} {published:>10} articles")
    print()

    conn.close()


def list_articles(args):
    """List all articles in the pipeline."""
    conn = get_connection()
    cursor = conn.cursor()

    query = '''
        SELECT id, slug, title, current_stage, status,
               final_aio_score, final_engagement_score,
               wordpress_post_id, created_at
        FROM articles
        ORDER BY current_stage DESC, created_at DESC
    '''

    cursor.execute(query)
    articles = cursor.fetchall()

    if not articles:
        print("\nNo articles in pipeline. Use 'pipeline add <slug>' to add one.\n")
        return

    print(f"\n{'=' * 100}")
    print(f"{'ARTICLES IN PIPELINE':^100}")
    print(f"{'=' * 100}")
    print(f"{'ID':>4} {'Slug':<25} {'Stage':>6} {'Status':<12} {'AIO':>5} {'Eng':>5} {'WP ID':>8} {'Created':<12}")
    print("-" * 100)

    for article in articles:
        id, slug, title, stage, status, aio, eng, wp_id, created = article
        slug_display = (slug or title or "Untitled")[:24]
        status_color = STATUS_COLORS.get(status, "")
        aio_str = str(aio) if aio else "-"
        eng_str = str(eng) if eng else "-"
        wp_str = str(wp_id) if wp_id else "-"
        created_str = created[:10] if created else "-"

        print(f"{id:>4} {slug_display:<25} {stage:>6} {status_color}{status:<12}{RESET} {aio_str:>5} {eng_str:>5} {wp_str:>8} {created_str:<12}")

    print()
    conn.close()


def add_article(args):
    """Add a new article to the pipeline."""
    conn = get_connection()
    cursor = conn.cursor()

    # Check if slug already exists
    cursor.execute('SELECT id FROM articles WHERE slug = ?', (args.slug,))
    if cursor.fetchone():
        print(f"Error: Article with slug '{args.slug}' already exists.")
        conn.close()
        return

    # Insert new article
    cursor.execute('''
        INSERT INTO articles (title, slug, keyword_cluster, status, current_stage)
        VALUES (?, ?, ?, 'pending', 0)
    ''', (args.title or args.slug, args.slug, args.cluster))

    article_id = cursor.lastrowid
    conn.commit()
    conn.close()

    print(f"\nAdded article #{article_id}: {args.slug}")
    print(f"  Title: {args.title or args.slug}")
    print(f"  Cluster: {args.cluster or 'None'}")
    print(f"  Status: pending (Stage 0 - Not Started)")
    print(f"\nRun 'pipeline advance {args.slug}' after completing Agent 1.\n")


def advance_article(args):
    """Advance an article to the next stage."""
    conn = get_connection()
    cursor = conn.cursor()

    # Find article
    cursor.execute('SELECT id, current_stage, status FROM articles WHERE slug = ?', (args.slug,))
    row = cursor.fetchone()

    if not row:
        print(f"Error: Article '{args.slug}' not found.")
        conn.close()
        return

    article_id, current_stage, status = row

    if current_stage >= 8:
        print(f"Article '{args.slug}' has already completed all stages.")
        conn.close()
        return

    new_stage = current_stage + 1
    new_status = 'complete' if new_stage == 8 else 'pending'

    cursor.execute('''
        UPDATE articles
        SET current_stage = ?, status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (new_stage, new_status, article_id))

    # Log the advancement
    cursor.execute('''
        INSERT INTO processing_log (article_id, stage, agent_name, status, completed_at)
        VALUES (?, ?, ?, 'complete', CURRENT_TIMESTAMP)
    ''', (article_id, new_stage, AGENT_NAMES.get(new_stage, f"Agent {new_stage}")))

    conn.commit()
    conn.close()

    agent_name = AGENT_NAMES.get(new_stage, f"Agent {new_stage}")
    print(f"\nAdvanced '{args.slug}' to Stage {new_stage}: {agent_name}")

    if new_stage == 8:
        print("  All stages complete! Ready for publishing.")
        print(f"  Run 'pipeline publish {args.slug}' to publish to WordPress.\n")
    else:
        next_agent = AGENT_NAMES.get(new_stage + 1, f"Agent {new_stage + 1}")
        print(f"  Ready for Agent {new_stage + 1}: {next_agent}\n")


def set_scores(args):
    """Set quality scores for an article."""
    conn = get_connection()
    cursor = conn.cursor()

    # Find article
    cursor.execute('SELECT id FROM articles WHERE slug = ?', (args.slug,))
    row = cursor.fetchone()

    if not row:
        print(f"Error: Article '{args.slug}' not found.")
        conn.close()
        return

    article_id = row[0]

    updates = []
    values = []

    if args.aio is not None:
        updates.append("final_aio_score = ?")
        values.append(args.aio)
    if args.eeat is not None:
        updates.append("final_eeat_score = ?")
        values.append(args.eeat)
    if args.voice is not None:
        updates.append("final_voice_score = ?")
        values.append(args.voice)
    if args.engagement is not None:
        updates.append("final_engagement_score = ?")
        values.append(args.engagement)
    if args.citability is not None:
        updates.append("final_citability_score = ?")
        values.append(args.citability)

    if not updates:
        print("No scores provided. Use --aio, --eeat, --voice, --engagement, or --citability.")
        conn.close()
        return

    updates.append("updated_at = CURRENT_TIMESTAMP")
    values.append(article_id)

    cursor.execute(f'''
        UPDATE articles
        SET {", ".join(updates)}
        WHERE id = ?
    ''', values)

    conn.commit()
    conn.close()

    print(f"\nUpdated scores for '{args.slug}':")
    if args.aio is not None:
        print(f"  AIO Score: {args.aio}/35")
    if args.eeat is not None:
        print(f"  E-E-A-T Score: {args.eeat}/20")
    if args.voice is not None:
        print(f"  Voice Score: {args.voice}/25")
    if args.engagement is not None:
        print(f"  Engagement Score: {args.engagement}/35")
    if args.citability is not None:
        print(f"  Citability Score: {args.citability}%")
    print()


def show_article(args):
    """Show detailed info for a specific article."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT * FROM articles WHERE slug = ?
    ''', (args.slug,))

    row = cursor.fetchone()

    if not row:
        print(f"Error: Article '{args.slug}' not found.")
        conn.close()
        return

    # Get column names
    columns = [desc[0] for desc in cursor.description]
    article = dict(zip(columns, row))

    print(f"\n{'=' * 60}")
    print(f"ARTICLE: {article['slug']}")
    print(f"{'=' * 60}")
    print(f"  ID: {article['id']}")
    print(f"  Title: {article['title']}")
    print(f"  Cluster: {article.get('keyword_cluster') or 'None'}")
    print(f"  Content Type: {article.get('content_type') or 'article'}")
    print(f"  Current Stage: {article['current_stage']} ({AGENT_NAMES.get(article['current_stage'], 'Unknown')})")
    print(f"  Status: {article['status']}")
    print(f"  Created: {article['created_at']}")
    print(f"  Updated: {article['updated_at']}")

    # Get associated keywords
    cursor.execute('''
        SELECT k.keyword, k.priority_tier, kam.is_primary
        FROM keywords k
        JOIN keyword_article_map kam ON k.id = kam.keyword_id
        WHERE kam.article_id = ?
        ORDER BY kam.is_primary DESC, k.priority_tier
    ''', (article['id'],))
    keywords = cursor.fetchall()
    if keywords:
        print(f"\n  KEYWORDS:")
        for kw, tier, is_primary in keywords:
            primary_mark = " (primary)" if is_primary else ""
            print(f"    - {kw} [{tier}]{primary_mark}")

    print(f"\n  QUALITY SCORES:")
    print(f"    AIO: {article['final_aio_score'] or '-'}/35")
    print(f"    E-E-A-T: {article['final_eeat_score'] or '-'}/20")
    print(f"    Voice: {article['final_voice_score'] or '-'}/25")
    print(f"    Engagement: {article['final_engagement_score'] or '-'}/35")
    print(f"    Citability: {article['final_citability_score'] or '-'}%")

    print(f"\n  WORDPRESS:")
    print(f"    Post ID: {article['wordpress_post_id'] or 'Not published'}")
    print(f"    Status: {article['wordpress_status'] or '-'}")
    print(f"    Published: {article['published_at'] or '-'}")

    # Get processing history
    cursor.execute('''
        SELECT stage, agent_name, status, started_at, completed_at
        FROM processing_log
        WHERE article_id = ?
        ORDER BY stage
    ''', (article['id'],))

    logs = cursor.fetchall()
    if logs:
        print(f"\n  PROCESSING HISTORY:")
        for log in logs:
            stage, agent, status, started, completed = log
            print(f"    Stage {stage} ({agent}): {status} - {completed or started}")

    print()
    conn.close()


def list_keywords(args):
    """List all keywords with coverage status."""
    conn = get_connection()
    cursor = conn.cursor()

    # Get keywords with article counts
    cursor.execute('''
        SELECT k.keyword, k.cluster, k.priority_tier, k.search_volume, k.difficulty,
               COUNT(kam.article_id) as coverage
        FROM keywords k
        LEFT JOIN keyword_article_map kam ON k.id = kam.keyword_id
        GROUP BY k.id
        ORDER BY k.priority_tier, k.cluster, k.keyword
    ''')

    keywords = cursor.fetchall()
    conn.close()

    if not keywords:
        print("\nNo keywords in database.\n")
        return

    print(f"\n{'=' * 90}")
    print(f"{'KEYWORDS':^90}")
    print(f"{'=' * 90}")
    print(f"{'Keyword':<35} {'Cluster':<18} {'Tier':<8} {'Vol':>6} {'Diff':>5} {'Cov':>4}")
    print("-" * 90)

    current_tier = None
    for kw, cluster, tier, vol, diff, cov in keywords:
        if tier != current_tier:
            if current_tier is not None:
                print("-" * 90)
            current_tier = tier

        vol_str = str(vol) if vol else "-"
        diff_str = str(diff) if diff else "-"
        cov_color = "\033[92m" if cov > 0 else "\033[91m"

        print(f"{kw:<35} {cluster:<18} {tier:<8} {vol_str:>6} {diff_str:>5} {cov_color}{cov:>4}{RESET}")

    print()


def show_clusters(args):
    """Show cluster summary with coverage."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT k.cluster,
               COUNT(DISTINCT k.id) as total_keywords,
               COUNT(DISTINCT CASE WHEN k.priority_tier = 'tier_1' THEN k.id END) as tier1,
               COUNT(DISTINCT CASE WHEN k.priority_tier = 'tier_2' THEN k.id END) as tier2,
               COUNT(DISTINCT CASE WHEN k.priority_tier = 'tier_3' THEN k.id END) as tier3,
               COUNT(DISTINCT kam.article_id) as articles_covering
        FROM keywords k
        LEFT JOIN keyword_article_map kam ON k.id = kam.keyword_id
        GROUP BY k.cluster
        ORDER BY k.cluster
    ''')

    clusters = cursor.fetchall()
    conn.close()

    print(f"\n{'=' * 70}")
    print(f"{'KEYWORD CLUSTERS':^70}")
    print(f"{'=' * 70}")
    print(f"{'Cluster':<20} {'Keywords':>10} {'Tier 1':>8} {'Tier 2':>8} {'Tier 3':>8} {'Articles':>10}")
    print("-" * 70)

    for cluster, total, t1, t2, t3, articles in clusters:
        print(f"{cluster:<20} {total:>10} {t1:>8} {t2:>8} {t3:>8} {articles:>10}")

    print()


def show_gaps(args):
    """Show keywords with no article coverage."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT k.keyword, k.cluster, k.priority_tier, k.search_volume
        FROM keywords k
        LEFT JOIN keyword_article_map kam ON k.id = kam.keyword_id
        WHERE kam.id IS NULL
        ORDER BY
            CASE k.priority_tier
                WHEN 'tier_1' THEN 1
                WHEN 'tier_2' THEN 2
                WHEN 'tier_3' THEN 3
                ELSE 4
            END,
            k.cluster
    ''')

    gaps = cursor.fetchall()
    conn.close()

    if not gaps:
        print("\n✅ All keywords have article coverage!\n")
        return

    print(f"\n{'=' * 70}")
    print(f"{'KEYWORD GAPS (No Article Coverage)':^70}")
    print(f"{'=' * 70}")
    print(f"{'Keyword':<35} {'Cluster':<18} {'Tier':<8} {'Vol':>8}")
    print("-" * 70)

    current_tier = None
    for kw, cluster, tier, vol in gaps:
        if tier != current_tier:
            if current_tier is not None:
                print("-" * 70)
            current_tier = tier
            print(f"\033[93m{tier.upper()}\033[0m")

        vol_str = str(vol) if vol else "-"
        print(f"  {kw:<33} {cluster:<18} {tier:<8} {vol_str:>8}")

    print(f"\n⚠️  {len(gaps)} keywords without coverage")
    print()


def link_keyword(args):
    """Link a keyword to an article."""
    conn = get_connection()
    cursor = conn.cursor()

    # Find keyword
    cursor.execute('SELECT id FROM keywords WHERE keyword = ?', (args.keyword,))
    kw_row = cursor.fetchone()
    if not kw_row:
        print(f"Error: Keyword '{args.keyword}' not found.")
        conn.close()
        return

    # Find article
    cursor.execute('SELECT id FROM articles WHERE slug = ?', (args.slug,))
    art_row = cursor.fetchone()
    if not art_row:
        print(f"Error: Article '{args.slug}' not found.")
        conn.close()
        return

    # Create mapping
    try:
        cursor.execute('''
            INSERT INTO keyword_article_map (keyword_id, article_id, is_primary)
            VALUES (?, ?, ?)
        ''', (kw_row[0], art_row[0], args.primary))
        conn.commit()
        primary_str = " (primary)" if args.primary else ""
        print(f"\n✅ Linked '{args.keyword}' to '{args.slug}'{primary_str}\n")
    except sqlite3.IntegrityError:
        print(f"Error: '{args.keyword}' is already linked to '{args.slug}'.")

    conn.close()


def main():
    parser = argparse.ArgumentParser(
        description="Content Pipeline CLI - Track articles through 8 agent stages"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Status command
    status_parser = subparsers.add_parser("status", help="Show pipeline status summary")
    status_parser.set_defaults(func=status)

    # List command
    list_parser = subparsers.add_parser("list", help="List all articles")
    list_parser.set_defaults(func=list_articles)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add new article to pipeline")
    add_parser.add_argument("slug", help="URL-friendly identifier (e.g., 'for-founders')")
    add_parser.add_argument("--title", "-t", help="Article title")
    add_parser.add_argument("--cluster", "-c", help="Keyword cluster (e.g., 'ai_founders')")
    add_parser.set_defaults(func=add_article)

    # Advance command
    advance_parser = subparsers.add_parser("advance", help="Advance article to next stage")
    advance_parser.add_argument("slug", help="Article slug")
    advance_parser.set_defaults(func=advance_article)

    # Scores command
    scores_parser = subparsers.add_parser("scores", help="Set quality scores for article")
    scores_parser.add_argument("slug", help="Article slug")
    scores_parser.add_argument("--aio", type=int, help="AIO score (0-35)")
    scores_parser.add_argument("--eeat", type=int, help="E-E-A-T score (0-20)")
    scores_parser.add_argument("--voice", type=int, help="Voice score (0-25)")
    scores_parser.add_argument("--engagement", type=int, help="Engagement score (0-35)")
    scores_parser.add_argument("--citability", type=int, help="Citability percentage (0-100)")
    scores_parser.set_defaults(func=set_scores)

    # Show command
    show_parser = subparsers.add_parser("show", help="Show detailed article info")
    show_parser.add_argument("slug", help="Article slug")
    show_parser.set_defaults(func=show_article)

    # Keywords command
    keywords_parser = subparsers.add_parser("keywords", help="List all keywords with coverage")
    keywords_parser.set_defaults(func=list_keywords)

    # Clusters command
    clusters_parser = subparsers.add_parser("clusters", help="Show keyword cluster summary")
    clusters_parser.set_defaults(func=show_clusters)

    # Gaps command
    gaps_parser = subparsers.add_parser("gaps", help="Show keywords without article coverage")
    gaps_parser.set_defaults(func=show_gaps)

    # Link-keyword command
    link_parser = subparsers.add_parser("link-keyword", help="Link a keyword to an article")
    link_parser.add_argument("keyword", help="Keyword to link")
    link_parser.add_argument("slug", help="Article slug")
    link_parser.add_argument("--primary", "-p", action="store_true", help="Mark as primary keyword")
    link_parser.set_defaults(func=link_keyword)

    args = parser.parse_args()

    if args.command:
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
