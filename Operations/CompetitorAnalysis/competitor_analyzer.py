#!/usr/bin/env python3
# ABOUTME: Competitor analysis orchestrator for dual-track SEO + AIO analysis.
# ABOUTME: Processes DataForSEO results and generates gap analysis reports.

"""
Competitor Analysis System

This script processes DataForSEO MCP output and generates dual-track analysis reports.
The actual DataForSEO calls are made via MCP tools in Claude Code, then results
are saved to api_exports/ for processing here.

Usage:
    python competitor_analyzer.py [command]

Commands:
    report      Generate full dual-track analysis report
    gaps        Show keyword gaps only
    aio         Show AIO-specific analysis only
    seo         Show SEO-specific analysis only
"""

import json
import csv
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

# Paths relative to this script
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
CLIENT_DATA = PROJECT_ROOT / "ClientData" / "CompetitorAnalysis"
CONFIG_FILE = CLIENT_DATA / "config.json"
API_EXPORTS = CLIENT_DATA / "api_exports"
ANALYSIS_OUTPUT = CLIENT_DATA / "analysis_output"


def load_config() -> Dict:
    """Load client configuration."""
    with open(CONFIG_FILE) as f:
        return json.load(f)


def load_api_export(filename: str) -> Optional[Dict]:
    """Load a saved API export."""
    filepath = API_EXPORTS / filename
    if filepath.exists():
        with open(filepath) as f:
            return json.load(f)
    return None


def save_api_export(data: Dict, filename: str) -> None:
    """Save API response for later processing."""
    API_EXPORTS.mkdir(parents=True, exist_ok=True)
    with open(API_EXPORTS / filename, 'w') as f:
        json.dump(data, f, indent=2)


def calculate_priority_score(
    seo_volume: int,
    keyword_difficulty: float,
    competitor_rank: int,
    our_rank: Optional[int]
) -> float:
    """
    Calculate priority score for a keyword based on SEO metrics.

    Formula:
    Priority = (SEO_Volume × 0.5) + (Gap_Score × 0.3) + (Opportunity × 0.2)

    Where:
    - SEO_Volume: Normalized (0-100) traditional search volume
    - Gap_Score: How far behind competitors (0-100)
    - Opportunity: Inverse of difficulty (100 - difficulty)
    """
    # Normalize search volume (assuming max 10000)
    seo_norm = min(seo_volume / 100, 100)

    # Gap score: higher if competitor ranks well and we don't
    if our_rank is None:
        gap_score = 100 if competitor_rank <= 10 else 50
    else:
        gap_score = max(0, (our_rank - competitor_rank) * 5)

    # Opportunity: easier keywords are more attractive
    opportunity = 100 - keyword_difficulty

    return (seo_norm * 0.5) + (gap_score * 0.3) + (opportunity * 0.2)


def classify_gap_type(
    has_seo_gap: bool,
    keyword_type: str
) -> str:
    """
    Classify the type of gap.

    Returns:
    - "seo-gap": Competitor ranks well in SEO, we don't
    - "opportunity": Keyword available with low competition
    """
    return "seo-gap" if has_seo_gap else "opportunity"


def generate_gap_report(gaps: List[Dict]) -> str:
    """Generate markdown gap analysis report."""
    report = f"""# Competitor Keyword Gap Analysis

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Executive Summary

- **Total Keywords Analyzed**: {len(gaps)}
- **SEO Gaps**: {len([g for g in gaps if g.get('gap_type') == 'seo-gap'])}
- **Opportunities**: {len([g for g in gaps if g.get('gap_type') == 'opportunity'])}

## Priority Keywords

| Keyword | Priority | SEO Vol | Difficulty | Gap Type | Competitor |
|---------|----------|---------|------------|----------|------------|
"""

    # Sort by priority score
    sorted_gaps = sorted(gaps, key=lambda x: x.get('priority_score', 0), reverse=True)

    for gap in sorted_gaps[:25]:  # Top 25
        report += f"| {gap.get('keyword', '')} | {gap.get('priority_score', 0):.0f} | "
        report += f"{gap.get('seo_volume', 0)} | {gap.get('difficulty', 0)}% | "
        report += f"{gap.get('gap_type', '')} | {gap.get('best_competitor', '')} |\n"

    report += """

## Gap Type Definitions

- **seo-gap**: Competitor ranks well in Google, we don't
- **opportunity**: Keyword available with low competition

## Recommended Actions

1. Prioritize high-scoring keyword gaps identified in analysis
2. Focus on keywords with significant search volume and low competitor coverage
3. Build content for gaps in competitive service keywords
"""

    return report


def process_ranked_keywords(data: Dict, competitor: str) -> List[Dict]:
    """Process dataforseo_labs_google_ranked_keywords response."""
    keywords = []

    if not data or 'tasks' not in data:
        return keywords

    for task in data.get('tasks', []):
        for result in task.get('result', []):
            for item in result.get('items', []):
                kw_data = item.get('keyword_data', {})
                kw_info = kw_data.get('keyword_info', {})
                serp_element = item.get('ranked_serp_element', {}).get('serp_item', {})

                keywords.append({
                    'keyword': kw_data.get('keyword', ''),
                    'seo_volume': kw_info.get('search_volume', 0),
                    'difficulty': kw_info.get('keyword_difficulty', 0),
                    'cpc': kw_info.get('cpc', 0),
                    'competition': kw_info.get('competition', 0),
                    'competitor': competitor,
                    'competitor_rank': serp_element.get('rank_group', 100),
                    'competitor_url': serp_element.get('url', '')
                })

    return keywords


def main():
    """Main entry point."""
    import sys

    config = load_config()
    print(f"Loaded config for: {config['client']['name']}")
    print(f"Domain: {config['client']['domain']}")
    print(f"Competitors: {', '.join(c['name'] for c in config['competitors'])}")
    print(f"\nTarget Keywords: {', '.join(config['client']['target_keywords'])}")

    # Check for existing exports
    exports = list(API_EXPORTS.glob('*.json')) if API_EXPORTS.exists() else []
    if exports:
        print(f"\nFound {len(exports)} API exports")
        for exp in exports:
            print(f"  - {exp.name}")
    else:
        print("\nNo API exports found. Run DataForSEO MCP tools to generate data.")
        print("\nRecommended DataForSEO SEO Labs calls:")
        print("  1. dataforseo_labs_google_domain_rank_overview - Get current rankings")
        print("  2. dataforseo_labs_google_competitors_domain - Find competing domains")
        print("  3. dataforseo_labs_google_ranked_keywords - Get competitor keyword rankings")
        print("  4. dataforseo_labs_google_keyword_overview - Get keyword metrics")


if __name__ == "__main__":
    main()
