# Content Queue

**Single Source of Truth for Content Production**

---

## File: CONTENT_QUEUE.tsv

This TSV file is the authoritative list of keywords to target. All content production should draw from this queue.

### Columns

| Column | Description |
|--------|-------------|
| KEYWORD | Target keyword/topic for the article |
| VOLUME | Monthly search volume (from DataforSEO) |
| DIFFICULTY | Keyword difficulty score (0-100) |
| TOPIC | Content cluster/category |
| DUPLICATE_STATUS | OK, WARN, BLOCK, or NEEDS_RESEARCH |
| PRODUCTION_STATUS | queued, in_progress, published, skip, pending |
| PUBLISHED_URL | URL once published |
| NOTES | Additional context |

### Status Meanings

**DUPLICATE_STATUS:**
- `OK` - No existing content covers this keyword. Safe to produce.
- `WARN` - Similar content exists. Review before producing.
- `BLOCK` - Already covered by existing content. Skip.
- `NEEDS_RESEARCH` - Keyword needs SEMrush/Ahrefs research before production.

**PRODUCTION_STATUS:**
- `queued` - Ready to produce (DUPLICATE_STATUS = OK)
- `review` - Needs review before production (DUPLICATE_STATUS = WARN)
- `in_progress` - Currently being written
- `published` - Live on site (update PUBLISHED_URL)
- `skip` - Will not produce (DUPLICATE_STATUS = BLOCK)
- `pending` - Waiting for keyword research

---

## Queue Summary (as of 2026-01-10)

| Status | Count |
|--------|-------|
| OK (ready to produce) | 100 |
| WARN (needs review) | 35 |
| BLOCK (skip) | 11 |
| NEEDS_RESEARCH (enneagram) | 14 |
| **Total** | **160** |

---

## Topics in Queue

| Topic | Count | Notes |
|-------|-------|-------|
| building a personal brand online | 22 | Website/social media focus |
| defining your purpose | 40 | Core TMM topic |
| brand manifesto | 17 | Mission statements, manifestos |
| personal values | 18 | Values assessment, core values |
| overcoming imposter syndrome | 4 | High volume opportunity |
| personal branding for entrepreneurs | 12 | Personal brand focus |
| authentic voice | 4 | Authenticity topics |
| creative confidence | 4 | Creativity topics |
| self-discovery | 4 | Self-discovery journey |
| personal brand storytelling | 1 | Storytelling angle |
| enneagram | 14 | **NEEDS KEYWORD RESEARCH** |

---

## How to Use This Queue

### Before Starting Any Article

1. Open `CONTENT_QUEUE.tsv`
2. Find a keyword with `PRODUCTION_STATUS = queued`
3. Run duplicate checker to verify: `python Operations/Tools/duplicate_checker.py "Keyword" "slug" "keyword"`
4. Update `PRODUCTION_STATUS` to `in_progress`
5. Proceed with pipeline (PIPELINE_PROTOCOL.md)

### After Publishing

1. Update `PRODUCTION_STATUS` to `published`
2. Add the URL to `PUBLISHED_URL` column
3. Commit changes to git

### Priority Order

Work through the queue in this priority:
1. **High volume + OK status** - Biggest opportunity
2. **Core TMM topics** (defining your purpose, personal values) - Brand alignment
3. **WARN status** - After reviewing existing content

---

## Enneagram Pillar (Needs Research)

The enneagram topic cluster has 14 placeholder entries that need keyword research before production:

- enneagram type 1-9 (individual type pages)
- enneagram test
- enneagram wings
- enneagram in relationships
- enneagram at work
- enneagram overview pillar (main hub page)

**Action Required:** Run keyword research using DataforSEO MCP for enneagram topics before producing this cluster.

---

## When Queue is Exhausted

When all `queued` and approved `review` items are published:

1. Archive current CONTENT_QUEUE.tsv (rename with date)
2. Run fresh keyword research using DataforSEO MCP
3. Run `duplicate_checker.py` on new keywords
4. Create new CONTENT_QUEUE.tsv
5. Update this README with new summary

---

## Related Files

- `PIPELINE_PROTOCOL.md` - Full production process
- `Operations/Tools/duplicate_checker.py` - Verify keywords before production
- `Operations/Tools/pre_publish_validator.py` - Validate before publishing
