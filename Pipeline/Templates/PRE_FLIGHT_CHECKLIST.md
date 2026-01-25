# Pre-Flight Checklist

**Purpose:** Validate all inputs before starting Agent 1. Catching problems here saves significant rework downstream.

**When to use:** Before every article enters the pipeline. No exceptions.

---

## Instructions

1. Complete this checklist for each new article
2. All REQUIRED items must pass (✅) before proceeding
3. RECOMMENDED items should pass; document exceptions
4. If any REQUIRED item fails, resolve before starting Agent 1
5. Attach completed checklist to Article Manifest

---

## Article Identity Validation

### Basic Information

| Check | Status | Notes |
|-------|--------|-------|
| Article ID assigned (format: ART-YYYYMMDD-###) | ⬜ | |
| Working title defined | ⬜ | |
| Target publish date set | ⬜ | |
| Priority level assigned (Standard/Rush/Update) | ⬜ | |

---

## Required Inputs Validation

### Primary Keyword

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** Primary keyword specified | ⬜ | |
| Keyword has search volume data | ⬜ | Volume: |
| Keyword difficulty assessed | ⬜ | Difficulty: |
| Keyword aligns with business goals | ⬜ | |
| No existing content targeting same keyword (cannibalization check) | ⬜ | |

**If keyword fails cannibalization check:** Either differentiate angle or update existing content instead.

### Secondary Keywords

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** 2-5 secondary keywords specified | ⬜ | Count: |
| Secondary keywords are semantically related | ⬜ | |
| Secondary keywords have search data | ⬜ | |
| No overlap with other planned content | ⬜ | |

### Target Audience

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** Target audience specified | ⬜ | |
| Audience is one of approved segments | ⬜ | |
| Audience matches keyword intent | ⬜ | |

**Approved Audiences:**
- Fund Managers
- Founders/Startups
- Estate Planners
- CFOs/Controllers
- Crypto/Blockchain

### Content Type & Format

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** Content type specified | ⬜ | |
| **REQUIRED:** Content format specified | ⬜ | |
| Format matches search intent | ⬜ | |
| Format appropriate for keyword (e.g., listicle for comparison queries) | ⬜ | |

**Content Types:** Regulatory Update, Practical Guide, Thought Leadership, Case Study

**Content Formats:** Pillar Guide, Comparison/Listicle, Step-by-Step, Definition + Context, FAQ Resource, Video + Transcript

### Word Count Target

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** Word count range specified | ⬜ | Range: |
| Word count appropriate for content type | ⬜ | |
| Word count competitive with top-ranking content | ⬜ | |

**Word Count Guidelines:**
- Pillar Guide: 2,500-4,000 words
- Comparison/Listicle: 1,500-2,500 words
- Step-by-Step: 1,500-2,500 words
- Definition + Context: 1,000-1,500 words
- FAQ Resource: 1,500-2,000 words
- Video + Transcript: 1,000-2,000 words (transcript)

### Reference URLs

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** 2-5 reference URLs provided | ⬜ | Count: |
| Reference URLs are accessible | ⬜ | |
| Reference URLs are high-quality examples | ⬜ | |
| Reference URLs are relevant to topic | ⬜ | |

### Internal Linking Targets

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** 3-5 internal link targets identified | ⬜ | Count: |
| Target pages exist and are live | ⬜ | |
| Target pages are topically relevant | ⬜ | |
| Target URLs are correct | ⬜ | |

### SEO Data

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** Search volume provided | ⬜ | Volume: |
| **REQUIRED:** Keyword difficulty provided | ⬜ | Difficulty: |
| Related queries/questions identified | ⬜ | |
| SERP features identified (featured snippets, PAA, etc.) | ⬜ | |

### Brand Voice Reference

| Check | Status | Notes |
|-------|--------|-------|
| **REQUIRED:** Brand Voice Quick Reference accessible | ⬜ | |
| Audience-specific tone notes reviewed | ⬜ | |

---

## Recommended Inputs Validation

### Competitor Analysis

| Check | Status | Notes |
|-------|--------|-------|
| **RECOMMENDED:** Competitor URLs provided | ⬜ | Count: |
| Top 3-5 ranking competitors identified | ⬜ | |
| Competitor content gaps noted | ⬜ | |
| Differentiation opportunity identified | ⬜ | |

### SME Resources

| Check | Status | Notes |
|-------|--------|-------|
| **RECOMMENDED:** SME contact identified (for technical topics) | ⬜ | |
| SME availability confirmed for review window | ⬜ | |
| Technical complexity assessed | ⬜ | Score: /10 |

### Specific Angle/Hook

| Check | Status | Notes |
|-------|--------|-------|
| **RECOMMENDED:** Unique angle identified | ⬜ | |
| Angle differentiates from competitors | ⬜ | |
| Angle aligns with brand positioning | ⬜ | |

---

## Risk Assessment

### Content Risks

| Risk Factor | Level | Mitigation |
|-------------|-------|------------|
| Technical complexity | Low / Med / High | |
| Regulatory sensitivity | Low / Med / High | |
| Competitive saturation | Low / Med / High | |
| Time sensitivity (will content date quickly?) | Low / Med / High | |

### Resource Risks

| Risk Factor | Level | Mitigation |
|-------------|-------|------------|
| SME availability | Low / Med / High | |
| Timeline pressure | Low / Med / High | |
| Source availability | Low / Med / High | |

### Recommended Actions Based on Risk

| Total High Risks | Recommendation |
|------------------|----------------|
| 0 | Proceed normally |
| 1-2 | Proceed with monitoring |
| 3+ | Escalate to HITL before starting |

---

## Deep Research Triage

Some articles make claims that require hypothesis-driven verification before writing. This section identifies when to invoke the `deep-research-v2` skill as a pre-pipeline step.

### Trigger Questions

Answer these before proceeding to Agent 1:

| Question | Yes/No | If Yes → Action |
|----------|--------|-----------------|
| Does the article make a **quantitative claim**? (e.g., "70% of workers are disengaged", "X% find meaning through...") | ⬜ | Flag claim for verification |
| Does the article assert a **best practice** as fact? (e.g., "The right way to find your calling is X") | ⬜ | Identify competing approaches |
| Are there **multiple valid frameworks** for this topic with no clear winner? (e.g., passion vs skill debate) | ⬜ | Map the alternatives |
| Will we cite **research or statistics** from secondary sources? | ⬜ | Trace to primary source |
| Does the angle **contradict conventional wisdom**? (e.g., "Don't follow your passion") | ⬜ | Gather counter-evidence |

### Triage Decision

| Triggers Flagged | Decision |
|------------------|----------|
| 0 | Proceed to Agent 1 normally |
| 1-2 | Note specific claims for Agent 4 (Factcheck) to scrutinize |
| 3+ | **Run deep-research-v2 skill before Agent 1** |

### If Deep Research Required

Before starting the pipeline:

1. Invoke: `/deep-research-v2` with the contested claim or framework question
2. Document findings in `00_deep_research_{slug}.md` in the article folder
3. Update brief inputs with verified claims and confidence levels
4. Proceed to Agent 1 with grounded assertions

### Claims Flagged for This Article

| Claim/Assertion | Source Needed | Verified? |
|-----------------|---------------|-----------|
| | | ⬜ |
| | | ⬜ |
| | | ⬜ |

---

## Special Handling Flags

| Flag | Applies? | Notes |
|------|----------|-------|
| **Rush Processing** | ⬜ | Requires approval; see Edge Case Protocol |
| **Content Update** (vs. new content) | ⬜ | Use Update Flow; see Edge Case Protocol |
| **Sensitive Topic** | ⬜ | May require legal/compliance review |
| **High-Value Keyword** | ⬜ | Extra HITL attention recommended |
| **Experimental Format** | ⬜ | May need format-specific guidance |

---

## Pre-Flight Decision

### Checklist Summary

| Category | Required Passed | Required Total | Status |
|----------|-----------------|----------------|--------|
| Article Identity | /4 | 4 | |
| Primary Keyword | /5 | 5 | |
| Secondary Keywords | /4 | 4 | |
| Target Audience | /3 | 3 | |
| Content Type & Format | /4 | 4 | |
| Word Count | /3 | 3 | |
| Reference URLs | /4 | 4 | |
| Internal Links | /4 | 4 | |
| SEO Data | /4 | 4 | |
| Brand Voice | /2 | 2 | |
| **TOTAL REQUIRED** | /37 | 37 | |

### Decision

| Decision | Criteria |
|----------|----------|
| ✅ **CLEARED FOR LAUNCH** | All 37 required checks pass |
| ⚠️ **CONDITIONAL LAUNCH** | 35-36 required pass; document exceptions |
| ❌ **HOLD** | <35 required pass; resolve before proceeding |

### Sign-Off

| Field | Value |
|-------|-------|
| **Pre-Flight Completed By** | |
| **Date** | |
| **Decision** | CLEARED / CONDITIONAL / HOLD |
| **Exceptions (if conditional)** | |
| **Approved By (if conditional)** | |

---

## Next Steps

**If CLEARED:**
1. Create Article Manifest from template
2. Attach this completed checklist to manifest
3. Proceed to Agent 1: Research

**If CONDITIONAL:**
1. Document exceptions in Article Manifest
2. Get approval signature
3. Proceed with documented risks

**If HOLD:**
1. Identify blocking issues
2. Assign owner for resolution
3. Set follow-up date
4. Re-run Pre-Flight when resolved

---

*Pre-Flight Checklist Version: 1.1 | Compatible with Pipeline v4.6*
