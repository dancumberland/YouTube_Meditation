# Pipeline Troubleshooting Guide

**Purpose:** Diagnose and resolve common pipeline issues quickly.

---

## Quick Diagnosis

### Symptom → Likely Cause → Solution

| Symptom | Likely Cause | Solution |
|---------|--------------|----------|
| Agent output is empty or minimal | Missing inputs | Check Pre-Flight Checklist |
| Agent keeps returning to previous agent | Quality gate failing | Check specific gate criteria |
| Iteration count hit 2 | Complex issue requiring human judgment | Escalate to HITL |
| Parallel agents (6/7) have conflicting edits | Different optimization priorities | Use merge conflict resolution in Agent 8 |
| AI Citability score too low | Sources not authoritative enough | Return to Agent 1 for better sources |
| Voice score too low | Content too technical/jargon-heavy | Return to Agent 3 with voice guidance |
| AIO score too low | Structure issues | Check paragraph length, answer-first |
| HITL approval stuck | Reviewer unavailable | Escalate or reassign reviewer |
| Article stuck at same agent | Unclear feedback loop | Check iteration count; may need HITL |

---

## Agent-Specific Troubleshooting

### Agent 1: Research & Source Discovery

#### Problem: Not enough sources found

**Symptoms:**
- Less than 3 verified sources
- Research brief is thin

**Causes & Solutions:**

| Cause | Solution |
|-------|----------|
| Topic too narrow | Broaden search scope; consider related topics |
| Topic too new | Use primary sources (regulations, official announcements) |
| Sources exist but not found | Try different search queries; check industry databases |
| Niche topic | Accept fewer sources but verify high quality; flag for SME |

#### Problem: Sources not authoritative enough

**Symptoms:**
- AI Citability score will be low downstream
- Sources are blogs, news summaries, Wikipedia

**Solutions:**
1. Trace secondary sources to their primary sources
2. Find official regulatory documents (IRS, FASB, SEC)
3. Use industry organization publications (AICPA, CFA Institute)
4. If authoritative sources don't exist, flag as "emerging topic" with appropriate caveats

#### Problem: Conflicting sources

**Symptoms:**
- Different sources say different things
- Can't triangulate facts

**Solutions:**
1. Prioritize primary sources over secondary
2. Prioritize more recent sources
3. Prioritize more authoritative sources
4. Document the conflict and present both views
5. Flag for SME review if technical disagreement

---

### Agent 2: Content Strategy & Brief

#### Problem: Brief is too vague

**Symptoms:**
- Agent 3 output doesn't match expectations
- Structure unclear

**Solutions:**
1. Add more specific section descriptions
2. Include example content for each section
3. Specify word count per section
4. Add more detailed source assignments

#### Problem: Differentiation statement weak

**Symptoms:**
- Content will be generic
- No competitive advantage

**Solutions:**
1. Return to competitor analysis
2. Identify specific gaps in competitor content
3. Find unique angle from [Client Name]'s expertise
4. Consult with SME for practitioner insights

#### Problem: AIO plan missing elements

**Symptoms:**
- Downstream agents can't optimize for AI search
- Entity mapping incomplete

**Solutions:**
1. Complete entity integration table
2. Map questions to specific sections
3. Define quotable statement targets per section
4. Specify citation density requirements

---

### Agent 3: Draft Creation

#### Problem: Draft doesn't follow brief

**Symptoms:**
- Structure differs from brief
- Missing sections
- Wrong focus

**Solutions:**
1. Provide brief again with explicit section-by-section instructions
2. Check if brief was unclear (may need Agent 2 revision)
3. Break draft into smaller sections with specific prompts

#### Problem: Paragraphs too long

**Symptoms:**
- Walls of text
- Paragraphs exceed 150 words

**Solutions:**
1. Explicitly instruct to limit paragraphs to 3-4 sentences
2. Request visual breaks (lists, tables) every 3 paragraphs
3. Provide examples of correct paragraph length

#### Problem: Not answer-first

**Symptoms:**
- Sections start with background instead of answers
- Throat-clearing language

**Solutions:**
1. Provide answer-first examples
2. Explicitly state: "Start each section with the direct answer in sentences 1-2"
3. Identify specific sections that need restructuring

#### Problem: Sources not integrated

**Symptoms:**
- Claims without citations
- Sources listed but not used inline

**Solutions:**
1. Require inline citation format
2. Map specific sources to specific claims
3. Provide citation format examples

---

### Agent 4: Factual & Source Verification

#### Problem: AI Citability score below 60%

**Symptoms:**
- Many claims can't be traced to authoritative sources
- Secondary sources cited instead of primary

**Causes & Solutions:**

| Cause | Solution |
|-------|----------|
| Claims invented by Agent 3 | Return to Agent 3 with specific claims to source or remove |
| Sources not authoritative | Return to Agent 1 for better sources |
| Claims accurate but unsourced | Add source citations |
| Industry knowledge without citation | Either find source or add "based on industry practice" caveat |

#### Problem: Sources don't say what draft claims

**Symptoms:**
- Verification fails
- Source content doesn't match claim

**Solutions:**
1. Correct the claim to match source
2. Find different source that supports claim
3. Remove claim if unsupportable
4. Flag as hallucination for pattern tracking

#### Problem: Regulatory citations incorrect

**Symptoms:**
- Wrong code sections
- Outdated regulations

**Solutions:**
1. Verify against current FASB Codification / IRC
2. Check effective dates
3. Correct citation format (e.g., ASC 820-10-35-54)
4. Flag if interpretation question (may need SME)

---

### Agent 5: Technical & Regulatory Accuracy

#### Problem: Technical errors found

**Symptoms:**
- Methodology described incorrectly
- Regulatory interpretation wrong
- Professional terms misused

**Solutions:**
1. Correct specific errors with authoritative source
2. If complex interpretation, flag for SME review
3. Return to Agent 3 with specific corrections needed
4. Document error pattern for future prevention

#### Problem: Entity relationships incorrect

**Symptoms:**
- Wrong connections between regulations and requirements
- Confused frameworks (e.g., mixing ASC 820 with IRC 409A)

**Solutions:**
1. Map entity relationships explicitly
2. Verify each relationship against authoritative source
3. Create entity relationship diagram if complex
4. Flag for technical HITL review

#### Problem: SME review needed but unavailable

**Symptoms:**
- Technical questions requiring expert
- HITL checkpoint blocked

**Solutions:**
1. Escalate to find alternative SME
2. Document questions clearly for async review
3. If time-sensitive, proceed with caveats and schedule post-publish review
4. Consider if question can be answered with additional research

---

### Agent 6: Brand Voice & Tone Compliance

#### Problem: Voice score below 15/25

**Symptoms:**
- Content sounds generic
- Doesn't match [Client Name] voice

**Causes & Solutions:**

| Cause | Solution |
|-------|----------|
| Too academic | Add "in practical terms" translations |
| Too sales-y | Remove promotional language, focus on education |
| Too casual | Increase professional tone |
| Too jargon-heavy | Add definitions and explanations |
| Missing personality | Add "in our experience" practitioner perspective |

#### Problem: Voice edits broke paragraph structure

**Symptoms:**
- Paragraphs now exceed 150 words
- Answer-first structure lost

**Solutions:**
1. Split expanded paragraphs
2. Restore answer-first openings
3. Maintain visual breaks

#### Problem: Prohibited words remain

**Symptoms:**
- Hype language still present
- Buzzwords not replaced

**Solutions:**
1. Search and replace specific terms
2. Provide replacement suggestions
3. Run prohibited word scan again

---

### Agent 7: Engagement & Narrative Review

#### Problem: Engagement score below 21/35

**Symptoms:**
- Content is dry/boring
- No clear hook
- Missing "so what"

**Solutions:**
1. Strengthen opening hook
2. Add "what this means for you" translations
3. Include concrete examples with numbers
4. Improve transitions between sections
5. Strengthen closing with clear takeaway

#### Problem: Quotability audit fails

**Symptoms:**
- No quotable statements per section
- Statements too long or vague

**Solutions:**
1. Create 1-2 concise quotable statements per H2
2. Ensure statements include specific facts
3. Make statements standalone (no context needed)
4. Example: "409A safe harbor requires independent appraisers to update valuations at least annually or after material events."

#### Problem: Engagement edits conflict with voice

**Symptoms:**
- Agent 6 and 7 made incompatible changes
- Merge will be difficult

**Solutions:**
1. Prioritize changes that serve both goals
2. Voice consistency takes precedence for brand
3. Document conflicts for Agent 8 merge
4. If significant conflict, may need human arbitration

---

### Agent 8: SEO & AIO Finalization

#### Problem: Merge conflicts between Agent 6 and 7

**Symptoms:**
- Same sentences edited differently
- Incompatible changes

**Solutions:**
1. Apply merge conflict resolution rules:
   - Combine if possible
   - Voice takes precedence for brand consistency
   - Preserve engagement elements that don't violate voice
2. Escalate to HITL if can't resolve
3. Document resolution reasoning

#### Problem: AIO score below 18/30

**Symptoms:**
- Multiple AIO criteria scoring low
- Content not optimized for AI extraction

**Causes & Solutions by Criterion:**

| Criterion | If Low | Solution |
|-----------|--------|----------|
| Answer Directness | Sections don't lead with answers | Restructure opening sentences |
| Entity Clarity | Entities undefined or relationships unclear | Add definitions, clarify connections |
| Citation Verifiability | Claims not traceable | Return to Agent 4 |
| Quotability | No extractable statements | Return to Agent 7 |
| Structure for Extraction | Paragraphs too long, no visual breaks | Break up text, add lists/tables |
| Freshness Signals | No dates, outdated examples | Add publication date, current context |

#### Problem: SEO elements incomplete

**Symptoms:**
- Missing meta title/description
- Keyword placement gaps
- Missing internal links

**Solutions:**
1. Complete SEO checklist item by item
2. Verify keyword in required positions
3. Check internal links are working
4. Verify header hierarchy

---

## Feedback Loop Issues

### Problem: Stuck in feedback loop

**Symptoms:**
- Article keeps cycling between same agents
- Same issues recurring
- Iteration count approaching 2

**Solutions:**
1. Review feedback specificity—are instructions clear?
2. Check if issue is actually fixable (may need HITL)
3. Consider if inputs were wrong (return to Pre-Flight)
4. Escalate to HITL before iteration count hits 2

### Problem: Iteration count hit 2

**Action Required:** Mandatory HITL escalation

**Process:**
1. Compile all feedback loop history
2. Document specific blocking issue
3. Assign human reviewer
4. Human makes decision and documents reasoning
5. Resume pipeline with human guidance

---

## HITL Checkpoint Issues

### Problem: HITL reviewer unavailable

**Solutions:**
1. Identify backup reviewer
2. Escalate to management for reviewer assignment
3. If timeline critical, document and proceed with risk (not recommended for technical content)
4. Queue for next available reviewer

### Problem: HITL feedback unclear

**Solutions:**
1. Request clarification before proceeding
2. Document interpretation if proceeding
3. Schedule follow-up review
4. Create clearer feedback templates

---

## System-Level Issues

### Problem: Quality declining over time

**Symptoms:**
- Scores trending down across articles
- More feedback loops needed
- More HITL escalations

**Solutions:**
1. Audit recent article outputs
2. Identify pattern (which agents, which criteria)
3. Review agent prompts for drift
4. Check if inputs quality has declined
5. Retrain or update agent prompts
6. Consider if content strategy needs adjustment

### Problem: Pipeline too slow

**Symptoms:**
- Articles taking longer than expected
- Bottlenecks at specific agents

**Solutions:**
1. Identify bottleneck agent
2. Check if HITL checkpoints are causing delays
3. Consider parallel processing where possible
4. Review if quality gates too strict
5. Consider Rush Protocol for time-sensitive content

### Problem: Inconsistent outputs

**Symptoms:**
- Similar inputs producing very different outputs
- Quality varies significantly

**Solutions:**
1. Audit agent prompts for ambiguity
2. Add more specific examples to prompts
3. Standardize input formats
4. Add calibration examples
5. Consider more structured output templates

---

## Error Recovery

### If pipeline fails mid-process

1. **Document failure point**
   - Which agent?
   - What error?
   - What was input?

2. **Preserve state**
   - Save all outputs to date
   - Update Article Manifest with failure notes
   - Don't discard partial work

3. **Diagnose root cause**
   - Use this troubleshooting guide
   - Check inputs
   - Check agent prompt
   - Check for system issues

4. **Recovery options**
   - Fix issue and resume from failure point
   - Return to earlier agent with corrections
   - Escalate to HITL
   - Abort with documentation (last resort)

5. **Post-mortem**
   - What caused failure?
   - How to prevent recurrence?
   - Update documentation if needed

---

## Escalation Path

```
Agent Self-Resolution
        │
        ▼ (if unresolved)
Feedback Loop (max 2 iterations)
        │
        ▼ (if still unresolved)
HITL Escalation
        │
        ▼ (if HITL can't resolve)
Manager Escalation
        │
        ▼ (if process issue identified)
Pipeline Improvement Review
```

---

## Contact & Resources

| Issue Type | Contact |
|------------|---------|
| Technical content questions | SME (see Article Manifest) |
| Pipeline process questions | Pipeline Owner |
| System/tool issues | Technical Support |
| Quality concerns | Quality Lead |
| Escalations | Manager |

---

*Troubleshooting Guide Version: 1.0 | Compatible with Pipeline v3.1*
