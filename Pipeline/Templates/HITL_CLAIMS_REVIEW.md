# HITL Claims Review Process

Bulk fact-checking workflow using Google Sheets for efficient human review of article batches.

---

## Overview

Instead of reviewing full articles one-by-one, this process extracts all verifiable claims from a batch of articles into a single Google Sheet. Humans review claims in spreadsheet format (yes/no/edit), then corrections feed back into the pipeline.

**Why this approach:**
- Faster than reading full articles (20-30 min for 5-10 articles vs. 2+ hours)
- Focused attention on facts, not prose
- Easy to delegate specific claim types to subject matter experts
- Clear audit trail of what was verified and by whom

---

## Workflow

```
Agents 1-5 (batch)
       │
       ▼
┌─────────────────────┐
│  Extract Claims     │  ← System extracts all claims from batch
│  to Google Sheet    │
└─────────────────────┘
       │
       ▼
┌─────────────────────┐
│  Human Reviews      │  ← Reviewer fills in decisions + corrections
│  Claims in Sheet    │
└─────────────────────┘
       │
       ▼
┌─────────────────────┐
│  Pull Corrections   │  ← System reads sheet, applies to articles
│  Back to Pipeline   │
└─────────────────────┘
       │
       ▼
Agents 6-8 (with corrections applied)
       │
       ▼
┌─────────────────────┐
│  Final Human Read   │  ← Quick review of completed articles
│  (Pre-Publish)      │
└─────────────────────┘
       │
       ▼
    Publish
```

---

## Claims Sheet Structure

### Sheet 1: Claims Review

| Column | Description | Who Fills |
|--------|-------------|-----------|
| `article_id` | Unique identifier for the article | System |
| `claim_type` | Category of claim (see below) | System |
| `claim` | The actual statement to verify | System |
| `source_cited` | What source the article references | System |
| `confidence` | high / medium / low | System |
| `reviewer_decision` | yes / no / edit | Human |
| `correction_notes` | Correction text if decision is "edit" | Human |

### Claim Types

| Type | Description | Examples |
|------|-------------|----------|
| `regulatory` | Laws, regulations, compliance requirements | "IRS requires...", "FASB ASC 820 states..." |
| `statistic` | Numbers, percentages, data points | "83% of startups...", "Average turnaround is..." |
| `methodology` | How things work, processes, approaches | "DCF method calculates...", "Three-tier hierarchy..." |
| `best_practice` | Industry norms, recommended approaches | "Most PE funds...", "Best practice is to..." |
| `quote` | Direct quotes, definitions | "Fair market value is defined as..." |
| `competitive` | Claims about our company vs competitors | "[Client Name] provides faster...", "Unlike competitors..." |

### Sheet 2: Instructions

Include brief instructions for reviewers:
- How to use the decision column
- What each confidence level means
- Who to contact with questions

---

## Review Priority

Human reviewers should focus their attention in this order:

1. **LOW confidence** - These need verification (flagged by system as uncertain)
2. **NEEDS SOURCE** - Claims without proper citation
3. **competitive** claims - Marketing statements need accuracy check
4. **MEDIUM confidence** - Spot check these
5. **HIGH confidence with regulatory source** - Quick scan only

---

## Reviewer Decision Options

| Decision | Meaning | Action |
|----------|---------|--------|
| `yes` | Claim is accurate as written | Proceed unchanged |
| `no` | Claim is inaccurate | Delete or rewrite needed |
| `edit` | Claim needs modification | Use correction_notes column |

### Edit Examples

| Original Claim | Decision | Correction Notes |
|----------------|----------|------------------|
| "Most startups use DCF method" | edit | "DCF and market approach are equally common for early-stage" |
| "IRS requires annual valuations" | edit | "IRS requires valuations every 12 months OR after material events" |
| "83% of tech startups offer equity" | no | [Delete - no reliable source] |

---

## Google Sheets Integration

### Creating the Review Sheet

The system creates a new Google Sheet for each batch:
- Sheet name: `HITL Review - [Batch Name] - [Date]`
- Location: Shared Drive or designated folder
- Permissions: Editable by reviewers

### MCP Tools Used

```
# Create new review sheet
mcp__google-workspace__create_spreadsheet

# Write claims data
mcp__google-workspace__modify_sheet_values

# Read reviewer decisions
mcp__google-workspace__read_sheet_values
```

### Example: Creating a Review Sheet

```python
# 1. Create spreadsheet
create_spreadsheet(
    title="HITL Review - Q1 Batch - 2025-01-15",
    sheet_names=["Claims Review", "Instructions"]
)

# 2. Write headers
modify_sheet_values(
    range="Claims Review!A1:G1",
    values=[["article_id", "claim_type", "claim", "source_cited",
             "confidence", "reviewer_decision", "correction_notes"]]
)

# 3. Write claims data
modify_sheet_values(
    range="Claims Review!A2:G100",
    values=extracted_claims_array
)
```

### Example: Reading Corrections Back

```python
# Read all data including reviewer decisions
corrections = read_sheet_values(
    spreadsheet_id="...",
    range="Claims Review!A:G"
)

# Filter for claims that need action
for row in corrections:
    if row['reviewer_decision'] == 'edit':
        apply_correction(row['article_id'], row['claim'], row['correction_notes'])
    elif row['reviewer_decision'] == 'no':
        flag_for_removal(row['article_id'], row['claim'])
```

---

## Timing Expectations

| Batch Size | Claims (est.) | Review Time |
|------------|---------------|-------------|
| 3 articles | ~30-50 claims | 15-20 min |
| 5 articles | ~50-80 claims | 20-30 min |
| 10 articles | ~100-150 claims | 45-60 min |

Most time is spent on LOW confidence and NEEDS SOURCE claims. HIGH confidence claims with proper regulatory citations can be scanned quickly.

---

## Claim Extraction Guidelines

When extracting claims from articles (Agent 4/5 output), include:

### MUST Extract
- Any statement with a number or percentage
- Any regulatory or compliance claim
- Any methodology description
- Any competitive positioning statement
- Any "best practice" or "typically" statement

### DO NOT Extract
- General knowledge ("The sky is blue")
- Opinions clearly marked as such ("We believe...")
- Hypothetical examples ("For example, if a company...")
- Direct quotes from sources (these are verified separately)

---

## Integration with Pipeline

### Agent 4 (Verification) Output

Agent 4 should output a structured claims array as part of its handoff:

```json
{
  "claims_for_review": [
    {
      "claim": "409A valuations must be updated annually",
      "claim_type": "regulatory",
      "source": "IRC 409A",
      "confidence": "high",
      "location": "paragraph 3"
    }
  ]
}
```

### Agent 5 (Technical) Additions

Agent 5 adds technical accuracy assessment:

```json
{
  "claims_for_review": [
    {
      "claim": "...",
      "confidence": "medium",  // May upgrade or downgrade
      "technical_note": "Needs SME verification for PE context"
    }
  ]
}
```

### Post-Review Processing

After human review, corrections are applied before Agents 6-8:

1. `yes` claims: No changes needed
2. `edit` claims: Update article text with correction
3. `no` claims: Remove or rewrite the claim entirely

---

## Audit Trail

Each review sheet serves as an audit trail showing:
- What claims were in the original articles
- Who reviewed them and when
- What decisions were made
- What corrections were applied

Keep completed review sheets for reference (archive, don't delete).
