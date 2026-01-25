# [Client Name] Content Pipeline - Agent System
**Version 3.5 - December 2025**

---

## Overview

This document serves as the table of contents and orchestration guide for the 8-agent content production pipeline. Each agent has its own dedicated prompt file in the `/Agents/` directory.

**Pipeline Philosophy:**
- Inspired by deep research methodologies (Scope → Plan → Retrieve → Triangulate → Critique → Synthesize → Package)
- **Dual optimization**: Traditional SEO + AI Search Optimization (AIO) for visibility in both search engines and AI-powered search tools
- Every claim must be verifiable - sources are tracked from Agent 1 through Agent 8
- Quality gates prevent errors from compounding downstream
- Feedback loops enable iterative improvement with human escalation after 2 iterations
- Human-in-the-loop (HITL) checkpoints at critical junctures
- Structured handoff metadata ensures no context is lost between agents
- Brand voice is a thread running through all stages, not a bolt-on at the end
- Entity-based content structure enables AI citation and extraction
- **Proprietary content integration**: Case studies, frameworks, and testimonials are suggested where they fit naturally—but SKIP is valid when there's no natural connection

---

## Pipeline Architecture

```
                              INPUTS
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │  Keywords, Audience, Content Type, References, Competitors, SEO Data        │
  │                                                                             │
  │  📋 PRE-FLIGHT CHECKLIST (Required before Agent 1)                          │
  └─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │  AGENT 1: Research & Source Discovery                                       │
  │  File: /Agents/01_agent_research.md                                         │
  │  Purpose: Deep research to gather verified, citable sources                 │
  │  Output: Research Brief with verified sources, regulatory citations         │
  │  Quality Gate: ≥3 verified sources, entity map complete                     │
  └─────────────────────────────────────────────────────────────────────────────┘
                                    │ Handoff Metadata
                                    ▼
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │  AGENT 2: Content Strategy & Brief                                          │
  │  File: /Agents/02_agent_brief.md                                            │
  │  Purpose: Create detailed writing blueprint with SEO and structure          │
  │  Output: Section-by-section brief with keyword placement, source assignments│
  │  Quality Gate: Differentiation statement, complexity score                  │
  └─────────────────────────────────────────────────────────────────────────────┘
                                    │ Handoff Metadata
                                    ▼
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │  AGENT 3: Draft Creation                                                    │
  │  File: /Agents/03_agent_draft.md                                            │
  │  Purpose: Write complete article following brief and brand voice            │
  │  Output: First draft with citations, internal links, proper formatting      │
  │  Quality Gate: Word count in range, sources integrated                      │
  └─────────────────────────────────────────────────────────────────────────────┘
                                    │ Handoff Metadata
                                    ▼
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │  AGENT 4: Factual & Source Verification                                     │
  │  File: /Agents/04_agent_verification.md                                     │
  │  Purpose: Verify all claims and sources are accurate and real               │
  │  Output: Verification report, flagged issues, corrected draft               │
  │  Quality Gate: AI Citability ≥60%, all claims verified                      │
  └─────────────────────────────────────────────────────────────────────────────┘
                                    │ Handoff Metadata
                                    ▼
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │  AGENT 5: Technical & Regulatory Accuracy                                   │
  │  File: /Agents/05_agent_technical.md                                        │
  │  Purpose: Ensure technical content meets professional standards             │
  │  Output: Technical review, corrections, SME flags                           │
  │  Quality Gate: E-E-A-T score ≥12/20, technical accuracy verified            │
  │                                                                             │
  │  ⚠️  MANDATORY HITL CHECKPOINT - Human approval required before proceeding  │
  └─────────────────────────────────────────────────────────────────────────────┘
                                    │ Handoff Metadata + HITL Approval
                                    ▼
              ┌─────────────────────┴─────────────────────┐
              │           PARALLEL EXECUTION              │
              ▼                                           ▼
  ┌───────────────────────────────┐     ┌───────────────────────────────┐
  │  AGENT 6: Brand Voice & Tone  │     │  AGENT 7: Engagement & Story  │
  │  File: 06_agent_brandvoice.md │     │  File: 07_agent_engagement.md │
  │  Purpose: Brand alignment     │     │  Purpose: Reader engagement   │
  │  Quality Gate: Voice ≥15/25   │     │  Quality Gate: Engage ≥21/35  │
  │  Output: Voice-reviewed draft │     │  Output: Engagement review    │
  └───────────────────────────────┘     └───────────────────────────────┘
              │                                           │
              └─────────────────────┬─────────────────────┘
                                    │ Merge Point
                                    ▼
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │  AGENT 8: SEO & AIO Finalization                                            │
  │  File: /Agents/08_agent_finalization.md                                     │
  │  Purpose: Merge parallel outputs, final optimization for search + AI        │
  │  Output: Final article, metadata, AIO score, publication checklist          │
  │  Quality Gate: AIO score ≥18/30, all merge conflicts resolved               │
  │                                                                             │
  │  📋 RECOMMENDED HITL CHECKPOINT - Final human review before publication     │
  └─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │                              OUTPUTS                                        │
  │  Publication-ready article, metadata, internal links, verification report   │
  │                                                                             │
  │  📄 ARTICLE MANIFEST - Complete state tracking for the article              │
  └─────────────────────────────────────────────────────────────────────────────┘
```

### Feedback Loop Architecture

```
Agent 1 → Agent 2 → Agent 3 → Agent 4 → Agent 5 (HITL) → [Agent 6 ∥ Agent 7] → Agent 8 (HITL) → Publish
                                  ↑                                │
                                  └──────── Feedback Loops ────────┘
                                        (Max 2 iterations, then HITL escalation)
```

---

## Agent Files

| Agent | File | Purpose |
|-------|------|---------|
| Agent 1 | [01_agent_research.md](./Agents/01_agent_research.md) | Research & Source Discovery |
| Agent 2 | [02_agent_brief.md](./Agents/02_agent_brief.md) | Content Strategy & Brief |
| Agent 3 | [03_agent_draft.md](./Agents/03_agent_draft.md) | Draft Creation |
| Agent 4 | [04_agent_verification.md](./Agents/04_agent_verification.md) | Factual & Source Verification |
| Agent 5 | [05_agent_technical.md](./Agents/05_agent_technical.md) | Technical & Regulatory Accuracy |
| Agent 6 | [06_agent_brandvoice.md](./Agents/06_agent_brandvoice.md) | Brand Voice & Tone Compliance |
| Agent 7 | [07_agent_engagement.md](./Agents/07_agent_engagement.md) | Engagement & Narrative Review |
| Agent 8 | [08_agent_finalization.md](./Agents/08_agent_finalization.md) | SEO & AIO Finalization |

---

## Supporting Documents

### Core Documentation

| Document | Location | Purpose |
|----------|----------|---------|
| Flow Specification | [00-FLOW.md](./00-FLOW.md) | Detailed flow with inputs, outputs, rules, quality gates |
| Brand Voice Quick Reference | [../ClientData/BrandVoice/Brand_Voice_Quick_Reference.md](../ClientData/BrandVoice/Brand_Voice_Quick_Reference.md) | Voice guidelines for agents 3, 6, 7 |
| Brand Voice Full Guide | [../ClientData/BrandVoice/Brand_Voice_Guide_Full.md](../ClientData/BrandVoice/Brand_Voice_Guide_Full.md) | Complete brand voice specification |
| Proprietary Content Index | [../ClientData/ProprietaryContent/CONTENT_INDEX.md](../ClientData/ProprietaryContent/CONTENT_INDEX.md) | Case studies, frameworks, testimonials for humanization |
| Keyword Strategy | [../Operations/KEYWORD_STRATEGY.md](../Operations/KEYWORD_STRATEGY.md) | Clusters, hubs, and content priorities |
| Hub Tracking | [../ClientData/Keywords/KeywordTracking/README.md](../ClientData/Keywords/KeywordTracking/README.md) | Hub/pillar linking system (used by Agent 1) |

### Operational Documents

| Document | Location | Purpose |
|----------|----------|---------|
| Pre-Flight Checklist | [Templates/PRE_FLIGHT_CHECKLIST.md](./Templates/PRE_FLIGHT_CHECKLIST.md) | Input validation before pipeline entry |
| Article Manifest | [Templates/ARTICLE_MANIFEST.md](./Templates/ARTICLE_MANIFEST.md) | State tracking document for each article |
| HITL Claims Review | [Templates/HITL_CLAIMS_REVIEW.md](./Templates/HITL_CLAIMS_REVIEW.md) | Batch fact-checking via Google Sheets |
| Edge Case Protocol | [EDGE_CASES.md](./EDGE_CASES.md) | Handling rush, updates, exceptions |
| Troubleshooting Guide | [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) | Diagnose and resolve common issues |
| Example Walkthrough | [Examples/EXAMPLE_WALKTHROUGH.md](./Examples/EXAMPLE_WALKTHROUGH.md) | Complete worked example |

---

## Agent Prompt Structure Standard

Each agent prompt file follows this structure:

```markdown
# Agent [N]: [Name]

## Role
[Clear statement of the agent's identity and purpose]

## Context
[What this agent receives as input and what it's expected to produce]

## Instructions
### Phase 0: Upstream Validation
[Validate handoff from previous agent]

### Phase 1-N: Core Work
[Step-by-step tasks the agent must perform]

## Output Format
[Exact format and structure of the output]

## Handoff Metadata
[JSON envelope for next agent]

## Quality Gate
[Criteria that must be met before passing to next agent]

## Feedback Loop Decision
[When to return to previous agents]

## Examples
[Good and bad examples where helpful]

## Reference Documents
[Documents the agent should have access to]
```

---

## Execution Protocol

### For Individual Article Processing

1. **Pre-Flight**: Complete [PRE_FLIGHT_CHECKLIST.md](./Templates/PRE_FLIGHT_CHECKLIST.md) - all required inputs validated
2. **Create Manifest**: Copy [ARTICLE_MANIFEST.md](./Templates/ARTICLE_MANIFEST.md) template for this article
3. **Run Agents 1-5**: Sequential execution, verify quality gates and handoff metadata
4. **HITL Checkpoint**: Mandatory human review after Agent 5 (technical accuracy)
5. **Run Agents 6 & 7**: Parallel execution after HITL approval
6. **Run Agent 8**: Merge parallel outputs, finalize for publication
7. **Final HITL Review**: Recommended human review before publication
8. **Publish**: Archive completed manifest

### For Batch Processing (10-20 articles)

1. Complete Pre-Flight for all articles
2. Run all articles through Agent 1 in parallel
3. Quality check: Verify handoff metadata complete
4. Run all articles through Agent 2 in parallel
5. Continue agent-by-agent (not article-by-article) for quality control
6. HITL checkpoint after Agent 5 for entire batch
7. Run Agent 6 and 7 in parallel for batch
8. Run Agent 8 for batch
9. Final human review of batch before publication

---

## Feedback Loop Protocol

When an article fails a quality gate:

### Iteration Rules

1. Agents may return work to upstream agents for revision
2. Maximum 2 iterations on any single issue
3. If issue persists after 2 iterations → **mandatory HITL escalation**
4. All feedback must include specific, actionable requirements
5. Downstream agents must re-run after upstream changes

### Feedback Loop Triggers

| Agent | Returns To | Trigger |
|-------|------------|---------|
| Agent 4 | Agent 1 | Sources not authoritative enough |
| Agent 4 | Agent 3 | Claims can't be verified |
| Agent 5 | Agent 1 | Technical research gaps |
| Agent 5 | Agent 3 | Technical errors in writing |
| Agent 6 | Agent 3 | Fundamental voice issues |
| Agent 7 | Agent 3 | Structural engagement issues |
| Agent 8 | Agent 6/7 | Merge conflicts unresolvable |
| Agent 8 | Agent 4 | AIO citability issues |

---

## Quality Gates Summary

| Agent | Metric | Threshold | Feedback Loop Trigger |
|-------|--------|-----------|----------------------|
| Agent 1 | Verified Sources | ≥3 | N/A (first agent) |
| Agent 2 | Differentiation Statement | Required | Return to Agent 1 |
| Agent 3 | Draft Completeness | 100% | Return to Agent 2 |
| Agent 4 | AI Citability Score | ≥60% | Return to Agent 1 or 3 |
| Agent 5 | E-E-A-T Score | ≥12/20 | Return to Agent 1, 3, or 4 |
| Agent 6 | Voice Score | ≥15/25 | Return to Agent 3 |
| Agent 7 | Engagement Score | ≥21/35 | Return to Agent 3 |
| Agent 8 | AIO Score | ≥18/30 | Return to Agent 4, 6, or 7 |

---

## HITL (Human-in-the-Loop) Checkpoints

### Batch Claims Review (Primary HITL)

**Purpose**: Efficient bulk fact-checking across multiple articles

Instead of reviewing full articles one-by-one, claims are extracted into a Google Sheet for bulk review. This approach:
- Takes 20-30 min for 5-10 articles (vs. 2+ hours reading full articles)
- Focuses human attention on facts, not prose
- Enables delegation to subject matter experts by claim type
- Creates audit trail of what was verified

**Process**:
1. After Agent 5 completes for a batch, all factual claims are extracted to Google Sheet
2. Human reviews claims in spreadsheet format (yes/no/edit decisions)
3. Corrections feed back into Agent 6-8 processing
4. Quick final read of completed articles before publication

**Claim Types**: regulatory, statistic, methodology, best_practice, quote, competitive

**Review Priority**:
1. LOW confidence claims (flagged by system)
2. Claims marked NEEDS SOURCE
3. Competitive claims (marketing accuracy)
4. MEDIUM confidence (spot check)

See [Templates/HITL_CLAIMS_REVIEW.md](./Templates/HITL_CLAIMS_REVIEW.md) for complete workflow specification.

### Pre-Publish Review (After Agent 8)

**Purpose**: Final quality check before publication

**Human reviews**:
- Overall article quality
- Merge conflict resolutions
- AIO optimization effectiveness
- Publication readiness

---

## /pipeline Skill (Workflow Automation)

The `/pipeline` skill automates the content workflow between drafting and publishing. It's the primary interface for managing articles in the review process.

### Quick Start

Run `/pipeline` in Claude Code to see the interactive menu:

```
PIPELINE STATUS
===============
[X] items in Drafted (awaiting review)
[X] items in Commented (need processing)
[X] items in Approved (ready to publish)
[X] items needing images

What would you like to do?
1. Process Commented items (read and propose revisions)
2. Create Google Docs for new drafts
3. Check for new comments on Drafted items
4. Generate images for approved articles
5. Publish approved articles
6. Show full status details
```

### Review Statuses

| Status | Meaning | Next Action |
|--------|---------|-------------|
| (empty) | No draft yet | Create draft via pipeline agents |
| Drafted | AI draft exists in Google Doc | Awaiting human review |
| Commented | Has unprocessed comments | Process comments, propose revisions |
| Approved | Human approved | Ready for publication |
| Published | Live on site | Complete |

### Status Flow

Flexible - can skip or go back:
- Drafted → Approved (if no comments needed)
- Commented → Drafted (if major revision needed)
- Approved → Commented (if issues found after approval)

### Learnings System

The skill tracks patterns from Google Doc review comments:
1. Every comment suggesting a change is logged to `Pipeline/LEARNINGS.md`
2. When a pattern appears 3+ times, the skill proposes updating the relevant pipeline agent
3. This creates a continuous improvement loop from human feedback

### Files

| File | Purpose |
|------|---------|
| `~/.claude/skills/pipeline/SKILL.md` | Skill definition and instructions |
| `Pipeline/LEARNINGS.md` | Pattern tracking log from review comments |
| Queue Spreadsheet (Column L) | Review Status tracking |
| Queue Spreadsheet (Column M) | Image Status tracking |

---

## Google Docs Review Workflow

All articles flow through Google Docs for human review and commenting. This enables reviewers to add inline comments rather than reviewing raw markdown files.

### Resources

**Configure these for your client:**

| Resource | ID | Purpose |
|----------|-----|---------|
| **Content Pipeline Folder** | `[Google Drive Folder ID]` | All article Google Docs stored here |
| **Queue Spreadsheet** | `[Google Sheets ID]` | Article tracking and status |

### Workflow

1. **After Agent 3** (Draft Creation):
   - Create Google Doc with draft content
   - Move doc to Content Pipeline folder
   - Add row to Queue spreadsheet with doc link
   - Update manifest with `google_doc_id`

2. **After Agent 8** (Finalization):
   - Update Google Doc with final article content
   - Update spreadsheet status to "Final Ready"

3. **Human Review**:
   - Reviewer reads articles in Google Docs
   - Comments added directly to document
   - Review status updated in spreadsheet

4. **After Approval**:
   - Mark review status "Approved"
   - Proceed to CMS publishing
   - Update spreadsheet with published URL

### Manifest Integration

Each article's `manifest.json` includes:

```json
{
  "google_integration": {
    "doc_id": "Google Doc ID",
    "doc_url": "https://docs.google.com/document/d/{id}/edit",
    "sheet_row": 51,
    "last_synced_at": "2025-12-22T18:00:00Z",
    "sync_status": "synced"
  }
}
```

### MCP Tools Used

The Google Docs workflow uses these MCP tools (available in Claude Code):
- `mcp__google-workspace__create_doc` - Create article doc
- `mcp__google-workspace__modify_doc_text` - Update doc content
- `mcp__google-workspace__update_drive_file` - Move doc to folder
- `mcp__google-workspace__modify_sheet_values` - Update Queue spreadsheet

See [00-FLOW.md](./00-FLOW.md) for complete specification.

---

## Edge Cases

For non-standard situations, refer to [EDGE_CASES.md](./EDGE_CASES.md):

- **Rush Processing**: 3 tiers (Rush-1, Rush-2, Emergency)
- **Content Updates**: Minor Edit, Section Update, Major Refresh, Full Rewrite
- **Format Exceptions**: Non-standard content types
- **Partial Pipeline**: Verification-only, SEO-only, etc.
- **Pipeline Abort**: Cancellation protocol
- **Merge/Split**: Combining or dividing articles

---

## Troubleshooting

For common issues, refer to [TROUBLESHOOTING.md](./TROUBLESHOOTING.md):

- Quick diagnosis table (symptom → cause → solution)
- Agent-specific troubleshooting
- Feedback loop issues
- System-level issues
- Error recovery procedures

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Nov 2025 | Initial pipeline structure |
| 2.0 | Nov 2025 | Added AIO (AI Search Optimization), deep research methodology, entity mapping, consolidated folder structure |
| 3.0 | Dec 2025 | Added feedback loops, HITL checkpoints, upstream validation, structured handoff metadata |
| 3.1 | Dec 2025 | Added parallel Agent 6/7 execution, merge reconciliation in Agent 8, operational documents (Pre-Flight, Manifest, Edge Cases, Troubleshooting, Example) |
| 3.2 | Dec 2025 | Added Batch Claims Review workflow with Google Sheets integration for efficient bulk HITL fact-checking |
| 3.3 | Dec 2025 | Added proprietary content integration: Agent 2 suggests stories/frameworks, Agent 3 decides usage, Agent 7 audits quality |
| 3.4 | Dec 2025 | Added Google Docs review workflow: Draft → Google Doc → Spreadsheet tracking → Human review with comments |
| 3.5 | Dec 2025 | Added /pipeline skill: Interactive workflow automation, review status tracking (Drafted/Commented/Approved/Published), image status tracking, learnings system for continuous improvement |
| 3.6 | Jan 2026 | Added hub-aware internal linking: Agent 1 now uses hub_sync.py for pillar-spoke link suggestions |
