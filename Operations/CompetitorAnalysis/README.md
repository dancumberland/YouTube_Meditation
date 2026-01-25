# Competitor Analysis System

SEO competitor analysis using DataForSEO MCP integration.

## Architecture

```
Operations/CompetitorAnalysis/     # REUSABLE (don't modify per client)
├── README.md                      # This file
├── competitor_analyzer.py         # Analysis orchestrator
└── Templates/
    └── analysis_report.md         # Output template

ClientData/CompetitorAnalysis/     # CLIENT-SPECIFIC (swap per client)
├── config.json                    # Client domain, competitors, target keywords
├── api_exports/                   # Raw DataForSEO responses (cached)
└── analysis_output/               # Generated reports
```

## Usage

### 1. Configure Client

Edit `ClientData/CompetitorAnalysis/config.json`:

```json
{
  "client": {
    "name": "Client Name",
    "domain": "clientdomain.com",
    "target_keywords": ["head keyword 1", "head keyword 2"]
  },
  "competitors": [
    {"domain": "competitor1.com", "tier": "direct"},
    {"domain": "competitor2.com", "tier": "indirect"}
  ],
  "analysis_settings": {
    "location": "United States",
    "language_code": "en",
    "keyword_limit": 100
  }
}
```

### 2. Run Analysis

```bash
python Operations/CompetitorAnalysis/competitor_analyzer.py
```

### 3. Output

- `ClientData/CompetitorAnalysis/analysis_output/seo_gaps.csv` - SEO keyword gaps
- `ClientData/CompetitorAnalysis/analysis_output/competitor_report.md` - Gap analysis report

## DataForSEO MCP Tools Used

- `dataforseo_labs_google_domain_rank_overview` - Get current SEO rankings
- `dataforseo_labs_google_competitors_domain` - Find competing domains
- `dataforseo_labs_google_ranked_keywords` - Get competitor keyword rankings
- `dataforseo_labs_google_keyword_overview` - Get keyword metrics

## Key Metrics

### SEO Metrics
- Search Volume (monthly)
- Keyword Difficulty (0-100)
- Current Rank (if any)
- CPC (commercial intent proxy)

## Priority Score Formula

Keywords scored by weighted formula:
```
Priority = (SEO_Volume × 0.5) + (Gap_Score × 0.3) + (Opportunity × 0.2)
```

Where:
- SEO_Volume: Normalized traditional search volume
- Gap_Score: How far behind competitors we are
- Opportunity: Inverse of keyword difficulty (easier = higher priority)
