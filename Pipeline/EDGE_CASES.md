# Edge Case Protocol

**Purpose:** Define handling procedures for articles that don't fit the standard 8-agent flow.

---

## Edge Case Types

| Type | Description | Frequency |
|------|-------------|-----------|
| **Rush Processing** | Article needed faster than standard timeline | Occasional |
| **Content Update** | Updating existing published content | Common |
| **Format Exception** | Content type not in standard formats | Rare |
| **Partial Pipeline** | Only some agents needed | Occasional |
| **Pipeline Abort** | Article cancelled mid-pipeline | Rare |
| **Merge/Split** | Combining or splitting articles | Rare |
| **External Content** | Content not created by pipeline | Occasional |

---

## Rush Processing Protocol

### When to Use
- Business-critical deadline that cannot be moved
- Regulatory change requiring immediate response
- Competitive situation requiring fast response

### Rush Tiers

| Tier | Timeline | Agents Modified | Approval Required |
|------|----------|-----------------|-------------------|
| **Rush-1** | 50% faster | Agents 6 & 7 combined | Manager |
| **Rush-2** | 75% faster | Agents 4, 5, 6, 7 consolidated | Director |
| **Emergency** | Same day | Minimal viable pipeline | Executive |

### Rush-1 Flow (50% Faster)

```
Agent 1 → Agent 2 → Agent 3 → Agent 4 → Agent 5 (HITL) → Agent 6+7 Combined → Agent 8 → Publish
```

**Modifications:**
- Agents 6 and 7 run as single combined review (not parallel)
- HITL checkpoint at Agent 5 still mandatory
- All quality thresholds remain the same

### Rush-2 Flow (75% Faster)

```
Agent 1 → Agent 2 → Agent 3 → Consolidated Review (4+5+6+7) → Agent 8 → Publish
```

**Modifications:**
- Agents 4, 5, 6, 7 consolidated into single comprehensive review
- HITL mandatory at consolidated review
- Quality thresholds reduced by 20% (document exceptions)
- Must flag "Rush-2" in Article Manifest

### Emergency Flow (Same Day)

```
Agent 1 (abbreviated) → Agent 3 → HITL Review → Agent 8 (abbreviated) → Publish
```

**Modifications:**
- Agent 1: Verify minimum viable sources only
- Agent 2: Skip (use simplified brief)
- Agent 3: Write with abbreviated research
- Agents 4-7: Consolidated into single HITL review
- Agent 8: SEO essentials only (meta, keywords)
- **MANDATORY:** Schedule full pipeline review within 2 weeks
- **MANDATORY:** Add "Content Under Review" notice if publishing unreviewed technical content

### Rush Approval Form

| Field | Value |
|-------|-------|
| Article ID | |
| Rush Tier | Rush-1 / Rush-2 / Emergency |
| Justification | |
| Deadline | |
| Requested By | |
| Approved By | |
| Approval Date | |
| Post-Publish Review Scheduled | |

---

## Content Update Protocol

### When to Use
- Existing published content needs updates
- Regulatory changes affect published content
- Performance data suggests content refresh needed
- Factual corrections required

### Update Types

| Type | Scope | Pipeline Entry |
|------|-------|----------------|
| **Minor Edit** | Typos, broken links, small factual corrections | Direct edit (no pipeline) |
| **Section Update** | One section needs revision | Agent 3 → downstream |
| **Major Refresh** | Multiple sections, new information | Agent 1 → full pipeline |
| **Full Rewrite** | Fundamental restructure needed | Agent 1 → full pipeline (new article) |

### Minor Edit Flow

**Criteria:** Changes don't affect meaning, SEO, or technical accuracy

1. Make edit directly
2. Update "Last Updated" date
3. Log in Article Manifest (if exists) or content log
4. No pipeline processing required

### Section Update Flow

```
Existing Content → Agent 3 (section only) → Agent 4 → Agent 5 → [Agent 6 ∥ Agent 7] → Agent 8 → Republish
```

**Requirements:**
1. Create Article Manifest for update
2. Reference original article
3. Agent 3 receives: existing content + update brief
4. Agents 4-8 review updated sections + verify no downstream impact
5. Update "Last Updated" date
6. Republish to same URL

### Major Refresh Flow

```
Full Pipeline: Agent 1 → Agent 2 → Agent 3 → ... → Agent 8 → Republish
```

**Requirements:**
1. Create new Article Manifest
2. Agent 1: Research what's changed since original
3. Agent 2: Create refresh brief (what to keep, what to update, what to add)
4. Agent 3: Rewrite with preserved structure where appropriate
5. Full downstream processing
6. Republish to same URL with updated date

### Update Decision Matrix

| Trigger | Recommended Action |
|---------|-------------------|
| Typo or broken link | Minor Edit |
| Single outdated statistic | Minor Edit |
| New regulation affects one section | Section Update |
| Multiple outdated sections | Major Refresh |
| Content ranking dropped significantly | Major Refresh |
| Fundamental topic shift | Full Rewrite (new article) |
| Content older than 2 years | Evaluate for Major Refresh |

---

## Format Exception Protocol

### When to Use
- Content type not covered by standard formats
- Experimental content format
- Client-specific format requirements

### Standard Formats (Covered by Pipeline)
- Pillar Guide
- Comparison/Listicle
- Step-by-Step
- Definition + Context
- FAQ Resource
- Video + Transcript

### Exception Formats (Require Protocol)
- Interactive tools/calculators
- Infographics (visual-primary)
- Webinar/event content
- Press releases
- Case studies with client approval requirements
- Multi-part series

### Exception Handling

1. **Identify closest standard format**
   - Map exception to nearest standard format
   - Document differences

2. **Create format-specific brief addendum**
   - What's different about this format?
   - Which agents need modified instructions?
   - What additional inputs are required?

3. **Get approval for modified flow**
   - Document which agents are modified
   - Get sign-off before starting

4. **Execute modified pipeline**
   - Follow standard flow with documented modifications
   - Flag any issues discovered

5. **Post-process review**
   - Should this format be added to standards?
   - Document lessons learned

### Format Exception Form

| Field | Value |
|-------|-------|
| Article ID | |
| Requested Format | |
| Closest Standard Format | |
| Key Differences | |
| Agent Modifications Required | |
| Approved By | |
| Lessons Learned (post-completion) | |

---

## Partial Pipeline Protocol

### When to Use
- External content needs only verification
- Existing draft needs only finalization
- Specific quality concern needs targeted review

### Partial Pipeline Types

| Type | Entry Point | Agents Run |
|------|-------------|------------|
| **Verification Only** | Agent 4 | 4 → 5 |
| **Voice/Engagement Only** | Agent 6 | 6 ∥ 7 → 8 |
| **SEO Only** | Agent 8 | 8 only |
| **Technical Review Only** | Agent 5 | 5 only |

### Requirements for Partial Pipeline

1. **Content must meet entry point prerequisites**
   - Verification Only: Needs complete draft with sources
   - Voice/Engagement Only: Needs technically verified content
   - SEO Only: Needs publication-ready content
   - Technical Only: Needs sourced draft

2. **Document why full pipeline not needed**
   - What prior work has been done?
   - Why is that work trusted?

3. **Create abbreviated manifest**
   - Mark skipped agents as "N/A - Partial Pipeline"
   - Document entry point and justification

### Partial Pipeline Approval

| Partial Type | Approval Level |
|--------------|----------------|
| Verification Only | Self (with documentation) |
| Voice/Engagement Only | Self (with documentation) |
| SEO Only | Self (with documentation) |
| Technical Review Only | Manager (higher risk) |

---

## Pipeline Abort Protocol

### When to Use
- Article cancelled before completion
- Topic no longer relevant
- Resource constraints force prioritization
- Duplicate content discovered

### Abort Process

1. **Document abort reason**
   - Why is article being cancelled?
   - At what stage?
   - Is content salvageable for future?

2. **Preserve work completed**
   - Save all agent outputs to date
   - Note in Article Manifest: "ABORTED - [reason]"
   - Archive, don't delete

3. **Clean up resources**
   - Release any SME holds
   - Cancel scheduled reviews
   - Update any tracking systems

4. **Post-mortem (if pattern)**
   - If multiple aborts, investigate root cause
   - Are we starting articles we shouldn't?
   - Pre-flight checklist adequate?

### Abort Form

| Field | Value |
|-------|-------|
| Article ID | |
| Abort Stage | Agent [X] |
| Abort Reason | |
| Work Completed | |
| Salvageable for Future? | Yes / No / Partial |
| Archive Location | |
| Aborted By | |
| Date | |

---

## Merge/Split Protocol

### Article Merge (Combining Two Articles)

**When to use:**
- Keyword cannibalization discovered
- Related articles should be single comprehensive piece
- Consolidating thin content

**Process:**
1. Identify primary article (keeps URL) and secondary article (redirects)
2. Create merge brief: what from each article to keep
3. Enter pipeline at Agent 2 with merged inputs
4. Run full pipeline
5. Publish merged article to primary URL
6. 301 redirect secondary URL to primary

### Article Split (One Article Becomes Multiple)

**When to use:**
- Article too long/comprehensive
- Article covers distinct sub-topics that deserve own pages
- SEO strategy calls for topic clusters

**Process:**
1. Create split plan: how to divide content
2. Identify which piece keeps original URL
3. Create separate Article Manifest for each new piece
4. Enter each at appropriate pipeline stage:
   - If mostly reusing content: Agent 3
   - If significant new research needed: Agent 1
5. Interlink the split articles
6. Redirect or update original as appropriate

---

## External Content Protocol

### When to Use
- Content created outside the pipeline (e.g., guest posts, acquired content)
- Content from previous systems/processes
- Migrated content from other platforms

### External Content Validation

Before external content can be published under [Client Name] brand:

| Check | Required | Status |
|-------|----------|--------|
| Source/author verified | Yes | |
| No plagiarism (run check) | Yes | |
| Factual accuracy verified | Yes | |
| Technical accuracy verified | Yes | |
| Brand voice acceptable | Yes | |
| SEO elements present | Yes | |
| Legal/rights cleared | Yes | |

### External Content Flow Options

| Content Quality | Recommended Flow |
|-----------------|------------------|
| High quality, minor adjustments needed | Agent 6 → 7 → 8 |
| Medium quality, needs verification | Agent 4 → 5 → 6 → 7 → 8 |
| Low quality, needs significant work | Full pipeline (Agent 1 if research needed) |
| Quality unknown | Full pipeline |

---

## Decision Tree Summary

```
New Content Request
        │
        ▼
┌─ Is this a standard format? ─┐
│                              │
Yes                            No
│                              │
▼                              ▼
Standard                    Format Exception
Pipeline                    Protocol
        │
        ▼
┌─ Is there a deadline constraint? ─┐
│                                   │
No                                  Yes
│                                   │
▼                                   ▼
Standard                         Rush
Timeline                         Protocol
        │
        ▼
┌─ Is this new or existing content? ─┐
│                                    │
New                                  Existing
│                                    │
▼                                    ▼
Standard                          Update
Pipeline                          Protocol
        │
        ▼
Pre-Flight → Full Pipeline → Publication
```

---

*Edge Case Protocol Version: 1.0 | Compatible with Pipeline v3.1*
