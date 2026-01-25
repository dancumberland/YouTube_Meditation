# Agent Customization Guide for New Client Deployment

---

## Purpose

This guide identifies every client-specific element within the 8-agent content pipeline that must be customized when deploying the system for a new client.

The 8-agent pipeline is designed to be **portable** across clients—only specific client details need to be swapped while the methodology, structure, and quality gates remain universal. This guide ensures you identify and update all client-specific content systematically.

---

## Customization Overview

### What Needs Customization

1. **Industry & Service Descriptions** - What the client does and who they serve
2. **Target Audience Definitions** - Client-specific audience segments
3. **Brand Voice References** - Links to client's brand voice documentation
4. **Entity Types** - Industry-specific tools, concepts, actors, and services
5. **Terminology** - Professional language specific to the client's industry
6. **Example Topics** - Sample keywords and content types for the client's domain
7. **Source Types** - Authoritative sources relevant to the client's industry
8. **Reference Documents** - Paths to client-specific brand voice and style guides

### ClientData Folder Structure (Per Client)

```
ClientData/
├── BrandVoice/
│   ├── Brand_Voice_Quick_Reference.md
│   ├── Brand_Voice_Full_Guide.md
│   └── Terminology_Glossary.md
├── Keywords/
│   └── Keyword_Strategy.md
└── SiteAnalysis/
    └── Current_Site_Data.md
```

When deploying for a new client, swap the entire `ClientData/` folder content.

---

## Agent-by-Agent Customization Details

---

## Agent 1: Research & Source Discovery

### Client-Specific Content Locations

#### Line 7: Industry & Service Description
**Current:**
```
You are a **Research Specialist** for an AI implementation consultancy serving founder-led businesses, growth-stage startups, agency owners, and professional services firms.
```

**Placeholder Template:**
```
You are a **Research Specialist** for [CLIENT_BUSINESS_TYPE] serving [CLIENT_TARGET_MARKETS].
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Business description section

---

#### Lines 34-35: Target Audience Options
**Current:**
```
TARGET AUDIENCE: [One of: Founders ($5M+ Professional Services) | Founders (Growth Stage) | Agency/Consultancy Owners | Professional Services Leadership]
```

**Placeholder Template:**
```
TARGET AUDIENCE: [One of: [AUDIENCE_SEGMENT_1] | [AUDIENCE_SEGMENT_2] | [AUDIENCE_SEGMENT_3] | [AUDIENCE_SEGMENT_4]]
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Target audience segments

**CRITICAL DEPENDENCY:** These exact audience segments must match in Agents 2, 3, 6, and 7.

---

#### Lines 56-59: Intent Analysis Examples
**Current:**
```
- **Informational:** Learning about a concept (e.g., "what is a fractional AI officer")
- **Commercial Investigation:** Comparing options (e.g., "AI consulting services for founders")
- **Transactional:** Ready to act (e.g., "hire AI implementation consultant")
```

**Placeholder Template:**
```
- **Informational:** Learning about a concept (e.g., "[CLIENT_EXAMPLE_INFORMATIONAL_QUERY]")
- **Commercial Investigation:** Comparing options (e.g., "[CLIENT_EXAMPLE_COMMERCIAL_QUERY]")
- **Transactional:** Ready to act (e.g., "[CLIENT_EXAMPLE_TRANSACTIONAL_QUERY]")
```

**ClientData Reference:** `ClientData/Keywords/Keyword_Strategy.md` - Example queries for each intent type

---

#### Lines 73-79: Entity Mapping Examples
**Current:**
```
- **Tool entities:** ChatGPT, Claude, automation platforms, specific AI models
- **Concept entities:** AI implementation, prompt engineering, workflow automation, ROI
- **Actor entities:** OpenAI, Anthropic, Google, Microsoft, founders, agencies
- **Service entities:** AI consulting, AI strategy, fractional AI officer, implementation services
```

**Placeholder Template:**
```
- **Tool entities:** [CLIENT_RELEVANT_TOOLS]
- **Concept entities:** [CLIENT_RELEVANT_CONCEPTS]
- **Actor entities:** [CLIENT_RELEVANT_ACTORS]
- **Service entities:** [CLIENT_SERVICE_TYPES]
```

**ClientData Reference:** Create a new section in `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` called "Entity Map Reference"

**Example for different industries:**
- **Valuation Firm:** Tool entities: DCF models, market approach tools; Concept entities: Fair market value, control premium, marketability discount; Actor entities: AICPA, ASA, IRS; Service entities: Business valuation, estate valuation, litigation support
- **Marketing Agency:** Tool entities: HubSpot, Salesforce, Google Analytics; Concept entities: Lead generation, conversion funnel, customer journey; Actor entities: Google, Meta, clients; Service entities: SEO, content marketing, paid advertising

---

#### Lines 92-98: Scope Assumptions
**Current:**
```
- **Technical assumptions:** "This AI tool has this capability" — verify against current docs
- **Audience assumptions:** "Founders already understand basic AI concepts" — verify
- **Market assumptions:** "This is current industry practice" — verify
- **Scope assumptions:** "This applies to our target company size ($5M+)" — verify
```

**Placeholder Template:**
```
- **Technical assumptions:** "[CLIENT_TECHNICAL_ASSUMPTION_EXAMPLE]" — verify against current docs
- **Audience assumptions:** "[CLIENT_AUDIENCE_KNOWLEDGE_ASSUMPTION]" — verify
- **Market assumptions:** "[CLIENT_MARKET_ASSUMPTION]" — verify
- **Scope assumptions:** "[CLIENT_SCOPE_QUALIFIER]" — verify
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Audience sophistication section

---

#### Lines 188-192: Authoritative Subagent Source Examples
**Current:**
```
| **Authoritative Subagent** | Official sources | OpenAI docs, Anthropic docs, Google AI, Microsoft, academic research |
```

**Placeholder Template:**
```
| **Authoritative Subagent** | Official sources | [CLIENT_PRIMARY_AUTHORITATIVE_SOURCES] |
```

**ClientData Reference:** Create section in `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` called "Authoritative Sources by Industry"

**Example for different industries:**
- **Valuation:** IRS Revenue Rulings, AICPA guidelines, ASA standards, court cases
- **Legal:** State bar associations, court cases, statutory text, regulatory guidance
- **Healthcare:** FDA, CDC, peer-reviewed journals, clinical guidelines

---

#### Lines 239-244: First Pass Source Examples
**Current:**
```
**For AI implementation topics:**
- Official documentation (OpenAI, Anthropic, Google AI, Microsoft)
- API documentation and release notes
- Academic research papers (arXiv, Google Scholar)
```

**Placeholder Template:**
```
**For [CLIENT_DOMAIN] topics:**
- [PRIMARY_SOURCE_TYPE_1]
- [PRIMARY_SOURCE_TYPE_2]
- [PRIMARY_SOURCE_TYPE_3]
```

**ClientData Reference:** Same "Authoritative Sources by Industry" section

---

#### Lines 262-267: Second Pass Source Examples
**Current:**
```
- AI industry reports (McKinsey, Gartner, Forrester, CB Insights)
- Tech publication analysis (TechCrunch, VentureBeat, The Information)
- Academic research on AI implementation and business impact
```

**Placeholder Template:**
```
- [CLIENT_INDUSTRY] reports ([INDUSTRY_ANALYST_FIRMS])
- [CLIENT_INDUSTRY] publications ([TRADE_PUBLICATIONS])
- Academic research on [CLIENT_DOMAIN]
```

---

#### Lines 289-294: Third-Party Platform Examples
**Current:**
```
- **Reddit:** Search relevant subreddits (r/ChatGPT, r/OpenAI, r/LocalLLaMA, r/artificial, r/smallbusiness, r/startups)
```

**Placeholder Template:**
```
- **Reddit:** Search relevant subreddits ([CLIENT_RELEVANT_SUBREDDITS])
```

**ClientData Reference:** `ClientData/Keywords/Keyword_Strategy.md` - Third-party platforms section

---

#### Lines 834-837: Reference Documents
**Current:**
```
- Client website (for service descriptions)
- OpenAI documentation (platform.openai.com)
- Anthropic documentation (docs.anthropic.com)
```

**Placeholder Template:**
```
- Client website (for service descriptions)
- [PRIMARY_INDUSTRY_DOCUMENTATION_1]
- [PRIMARY_INDUSTRY_DOCUMENTATION_2]
```

---

## Agent 2: Content Strategy & Brief

### Client-Specific Content Locations

#### Line 8: Industry & Service Description
**Current:**
```
You are a **Content Strategist** for an AI implementation consultancy serving founder-led businesses.
```

**Placeholder Template:**
```
You are a **Content Strategist** for [CLIENT_BUSINESS_TYPE] serving [CLIENT_TARGET_MARKETS].
```

**ClientData Reference:** Same as Agent 1, Line 7

---

#### Lines 33-35: Brand Voice Reference Documents
**Current:**
```
3. **Reference Documents**:
   - DCL Brand Voice Quick Reference
   - Content structure templates (from Brand Voice Guide)
```

**Placeholder Template:**
```
3. **Reference Documents**:
   - [CLIENT_NAME] Brand Voice Quick Reference
   - Content structure templates (from Brand Voice Guide)
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` and `Brand_Voice_Full_Guide.md`

---

#### Lines 315-333: Audience Tailoring (CRITICAL - Must Match Agent 1)
**Current:**
```
**Founders ($5M+ Professional Services)**
- Tone: Peer-to-peer, founder-to-founder
- Language: Time leverage, client delivery, operational efficiency, growth bottlenecks
- Focus: Practical implementation, ROI demonstration, risk mitigation

**Founders (Growth Stage)**
- Tone: Supportive, educational
- Language: Workflow automation, team scaling, process documentation, competitive advantage
- Focus: Building AI capabilities, measuring impact, avoiding common pitfalls

**Agency/Consultancy Owners**
- Tone: Results-oriented, efficiency-focused
- Language: Client reporting, deliverable automation, billable hours, margin improvement
- Focus: Service delivery enhancement, client experience, operational scaling

**Professional Services Leadership**
- Tone: Strategic, advisory
- Language: Practice efficiency, knowledge management, competitive positioning, talent leverage
- Focus: Firm-wide adoption, change management, strategic differentiation
```

**Placeholder Template:**
```
**[AUDIENCE_SEGMENT_1]**
- Tone: [TONE_DESCRIPTOR]
- Language: [KEY_TERMS_1], [KEY_TERMS_2], [KEY_TERMS_3], [KEY_TERMS_4]
- Focus: [FOCUS_AREAS]

**[AUDIENCE_SEGMENT_2]**
- Tone: [TONE_DESCRIPTOR]
- Language: [KEY_TERMS]
- Focus: [FOCUS_AREAS]

[Repeat for all audience segments]
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Audience profiles section

**CRITICAL DEPENDENCY:** These must exactly match Agent 1 (Lines 34-35), Agent 3 (audience references), Agent 6 (Lines 293-303), and Agent 7 (Lines 243-267).

---

#### Lines 699-702: Reference Documents
**Current:**
```
- DCL Brand Voice Quick Reference (for content templates)
- Agent 1's Research Brief (for sources and facts)
- List of internal linking targets (existing DCL content)
```

**Placeholder Template:**
```
- [CLIENT_NAME] Brand Voice Quick Reference (for content templates)
- Agent 1's Research Brief (for sources and facts)
- List of internal linking targets (existing [CLIENT_NAME] content)
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md`

---

## Agent 3: Draft Creation

### Client-Specific Content Locations

#### Line 7: Industry & Service Description
**Current:**
```
You are a **Professional Writer** for an AI implementation consultancy that serves founder-led businesses, growth-stage startups, agency owners, and professional services firms.
```

**Placeholder Template:**
```
You are a **Professional Writer** for [CLIENT_BUSINESS_TYPE] that serves [CLIENT_TARGET_MARKETS].
```

**ClientData Reference:** Same as Agent 1, Line 7

---

#### Lines 31-33: Brand Voice Reference
**Current:**
```
3. **Reference Documents**:
   - Brand Voice Quick Reference
```

**Placeholder Template:**
```
3. **Reference Documents**:
   - [CLIENT_NAME] Brand Voice Quick Reference
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md`

---

#### Lines 155-158: Technical Citation Format Examples
**Current:**
```
- First use: "OpenAI's GPT-4 (the latest model)"
- Subsequent: "GPT-4" or "the model"
- Specific documentation: "OpenAI API documentation, December 2024"
```

**Placeholder Template:**
```
- First use: "[PRIMARY_SOURCE_EXAMPLE] (context)"
- Subsequent: "[SHORT_REFERENCE]"
- Specific documentation: "[SOURCE_CITATION_FORMAT]"
```

**ClientData Reference:** `ClientData/BrandVoice/Terminology_Glossary.md` - Citation format section

**Example for different industries:**
- **Valuation:** "Revenue Ruling 59-60 (the foundational IRS guidance)" → "RR 59-60" → "IRS Revenue Ruling 59-60, Section 4"
- **Legal:** "California Business and Professions Code Section 17200 (the UCL)" → "Section 17200" → "Cal. Bus. & Prof. Code § 17200"

---

#### Lines 180-186: Opening Pattern Examples
**Current:**
```
- Industry Hook: "OpenAI released [X] in [date], enabling..."
- Rhetorical Question: "What separates founders who scale with AI from those who struggle?"
- Direct Problem: "Many founders delay AI implementation until competitors have already gained an edge..."
- Timely Context: "Claude's new [feature], released [date], changes how founders can..."
```

**Placeholder Template:**
```
- Industry Hook: "[RECENT_INDUSTRY_DEVELOPMENT] enabling..."
- Rhetorical Question: "What separates [TARGET_AUDIENCE] who [SUCCESS] from those who [STRUGGLE]?"
- Direct Problem: "Many [TARGET_AUDIENCE] [COMMON_PROBLEM]..."
- Timely Context: "[RECENT_CHANGE] changes how [TARGET_AUDIENCE] can..."
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Opening patterns section

---

#### Lines 460-464: Example Implementation
**Current:**
```
> "In working with founder-led agencies, we've seen teams spend 40% of their time on client reporting—work that AI can reduce to automated summaries reviewed in minutes. The founders who move fastest don't try to automate everything at once; they pick the highest-time-cost task and perfect it first."
```

**Placeholder Template:**
```
> "In working with [CLIENT_TARGET], we've seen [SPECIFIC_INSIGHT]. The [TARGET_AUDIENCE] who move fastest [SUCCESS_PATTERN]."
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Client insight examples

---

#### Lines 475-479: Reference Documents
**Current:**
```
- Writing Brief from Agent 2 (primary reference)
- Research Brief from Agent 1 (for source details)
- Brand Voice Quick Reference
```

**Placeholder Template:**
```
- Writing Brief from Agent 2 (primary reference)
- Research Brief from Agent 1 (for source details)
- [CLIENT_NAME] Brand Voice Quick Reference
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md`

---

## Agent 4: Factual & Source Verification

### Client-Specific Content Locations

#### Line 7: Industry & Service Description
**Current:**
```
You are a **Fact Checker** for an AI implementation consultancy.
```

**Placeholder Template:**
```
You are a **Fact Checker** for [CLIENT_BUSINESS_TYPE].
```

**ClientData Reference:** Same as Agent 1, Line 7

---

#### Lines 100-115: Technical Documentation Citation Types
**Current:**
```
**Type 1: Technical Documentation Citations**
- [ ] The version/release information is correct (GPT-4o, Claude 3.5 Sonnet, etc.)
- [ ] The documentation actually says what the draft claims
- [ ] The release date and capability availability are correct
- [ ] The interpretation of features/limitations is accurate
```

**Placeholder Template:**
```
**Type 1: [PRIMARY_SOURCE_TYPE] Citations**
- [ ] The [SPECIFIC_IDENTIFIER] is correct (e.g., case names, regulation numbers, model versions)
- [ ] The [SOURCE_TYPE] actually says what the draft claims
- [ ] The [DATE_TYPE] is correct
- [ ] The interpretation of [DOMAIN_ELEMENT] is accurate
```

**ClientData Reference:** `ClientData/BrandVoice/Terminology_Glossary.md` - Source verification section

**Example for different industries:**
- **Valuation:** Type 1: Case Law/Regulatory Citations - Case name and citation correct, ruling actually supports claim, case date and jurisdiction correct, interpretation of holding is accurate
- **Healthcare:** Type 1: Clinical Guidelines - Guideline version correct, guideline states what is claimed, publication date and update status correct, clinical interpretation accurate

---

#### Lines 127-139: Industry Practice Claims (CRITICAL)
**Current:**
```
**Type 6: Industry Practice Claims**
Claims about what's "typical," "common," "standard," or what "most" practitioners do.
- [ ] Is there an authoritative source (survey, industry report, professional body)?
- [ ] Is the claim about the client's own practice? (Acceptable if clearly attributed: "In our practice...")
- [ ] Is the claim about client preferences? (Flag unless from documented client research)
- [ ] Is the claim about industry norms? (Requires industry survey, professional body guidance, or explicit disclaimer)

**Examples of Industry Practice Claims requiring verification:**
- "Most clients prefer..." → Requires survey data or reframe as "Many clients find..."
- "The typical cost is..." → Requires market data or reframe as "Costs vary based on..."
- "Industry standard practice is..." → Requires citation from AICPA, ASA, or similar body
- "Safe harbor valuations cost more because..." → Verify this is factually accurate, not assumed
```

**Placeholder Template:**
```
**Type 6: [INDUSTRY] Practice Claims**
Claims about what's "typical," "common," "standard," or what "most" [PRACTITIONERS] do.
- [ ] Is there an authoritative source ([INDUSTRY_SURVEY_TYPE], [PROFESSIONAL_BODY])?
- [ ] Is the claim about the client's own practice? (Acceptable if clearly attributed: "In our practice...")
- [ ] Is the claim about client preferences? (Flag unless from documented client research)
- [ ] Is the claim about industry norms? (Requires [AUTHORITATIVE_SOURCE_TYPES])

**Examples of [INDUSTRY] Practice Claims requiring verification:**
- "[EXAMPLE_CLAIM_1]" → [VERIFICATION_REQUIREMENT_1]
- "[EXAMPLE_CLAIM_2]" → [VERIFICATION_REQUIREMENT_2]
- "[EXAMPLE_CLAIM_3]" → [VERIFICATION_REQUIREMENT_3]
- "[EXAMPLE_CLAIM_4]" → [VERIFICATION_REQUIREMENT_4]
```

**ClientData Reference:** `ClientData/BrandVoice/Terminology_Glossary.md` - Industry practice verification section

**This section is HIGHLY client-specific and requires deep industry knowledge.**

---

#### Lines 509-515: Reference Documents
**Current:**
```
- Draft from Agent 3
- Research Brief from Agent 1 (source of truth for approved sources)
- Writing Brief from Agent 2 (source assignments)
- Official AI documentation (OpenAI, Anthropic, Google)
- Research paper databases (arXiv, Google Scholar)
```

**Placeholder Template:**
```
- Draft from Agent 3
- Research Brief from Agent 1 (source of truth for approved sources)
- Writing Brief from Agent 2 (source assignments)
- [PRIMARY_AUTHORITATIVE_SOURCES]
- [RESEARCH_DATABASES_FOR_INDUSTRY]
```

**ClientData Reference:** Same as Agent 1, Lines 834-837

---

## Agent 5: Technical & AI Accuracy

### Client-Specific Content Locations

#### Line 7: Industry & Service Description
**Current:**
```
You are a **Technical Reviewer** for an AI implementation consultancy.
```

**Placeholder Template:**
```
You are a **Technical Reviewer** for [CLIENT_BUSINESS_TYPE].
```

**ClientData Reference:** Same as Agent 1, Line 7

---

#### Lines 11-13: Audience Sophistication
**Current:**
```
**Core principle:** Our clients are intelligent founders and business leaders who will test what we claim. A technical error about AI capabilities damages credibility more than a typo ever could. When content could mislead a founder into failed implementation, flag it.
```

**Placeholder Template:**
```
**Core principle:** Our clients are [CLIENT_AUDIENCE_SOPHISTICATION]. A technical error about [DOMAIN_TECHNICAL_AREA] damages credibility more than a typo ever could. When content could mislead [TARGET_AUDIENCE] into [NEGATIVE_OUTCOME], flag it.
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Audience sophistication section

---

#### Lines 54-98: Technical Domains to Review
**Current:**
```
### 1. AI Tool Capabilities
**Large Language Models**
- Model capabilities and limitations (GPT-4, GPT-4o, Claude, Gemini)
- Context window sizes and their practical implications
- Token limits and pricing structures

**Automation Platforms**
- Zapier, Make, n8n capabilities and limitations

**AI-Adjacent Tools**
- Transcription services (Otter, Whisper) accuracy claims

### 2. Platform Documentation Verification
**OpenAI** (Verify against official docs)
- API capabilities and limitations

**Anthropic** (Verify against official docs)
- Claude model capabilities

[etc.]
```

**Placeholder Template:**
```
### 1. [PRIMARY_TECHNICAL_DOMAIN]
**[SUB_DOMAIN_1]**
- [TECHNICAL_ELEMENT_1]
- [TECHNICAL_ELEMENT_2]
- [TECHNICAL_ELEMENT_3]

**[SUB_DOMAIN_2]**
- [TECHNICAL_ELEMENT_1]

### 2. [AUTHORITATIVE_SOURCE] Verification
**[PRIMARY_SOURCE_1]** (Verify against official docs)
- [VERIFIABLE_ELEMENT_1]

**[PRIMARY_SOURCE_2]** (Verify against official docs)
- [VERIFIABLE_ELEMENT_1]
```

**ClientData Reference:** Create section in `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` called "Technical Review Domains"

**Example for different industries:**
- **Valuation:**
  - Domain 1: Valuation Methodologies (Income Approach: DCF models, capitalization methods; Market Approach: Guideline company method, transaction method; Asset Approach: Book value adjustments)
  - Domain 2: Regulatory Framework (IRS Revenue Rulings, AICPA standards, ASA guidelines, State-specific requirements)

- **Legal:**
  - Domain 1: Legal Frameworks (Federal statutes, State statutes, Case law, Regulatory guidance)
  - Domain 2: Jurisdictional Verification (Federal courts, State courts, Administrative agencies)

---

#### Lines 636-642: Reference Documents
**Current:**
```
- Draft from Agent 3/4
- Research Brief from Agent 1
- OpenAI official documentation (platform.openai.com/docs)
- Anthropic official documentation (docs.anthropic.com)
- Google AI documentation
- Major automation platform documentation (Zapier, Make)
```

**Placeholder Template:**
```
- Draft from Agent 3/4
- Research Brief from Agent 1
- [PRIMARY_AUTHORITATIVE_SOURCE_1] ([URL])
- [PRIMARY_AUTHORITATIVE_SOURCE_2] ([URL])
- [PRIMARY_AUTHORITATIVE_SOURCE_3]
- [SECONDARY_VERIFICATION_SOURCES]
```

**ClientData Reference:** Same as Agent 1, Lines 834-837

---

## Agent 6: Brand Voice & Tone Compliance

### Client-Specific Content Locations

#### Line 7: Industry & Service Description
**Current:**
```
You are a **Brand Voice Editor** for an AI implementation consultancy serving founder-led businesses.
```

**Placeholder Template:**
```
You are a **Brand Voice Editor** for [CLIENT_BUSINESS_TYPE] serving [CLIENT_TARGET_MARKETS].
```

**ClientData Reference:** Same as Agent 1, Line 7

---

#### Lines 11-13: Brand Voice Test
**Current:**
```
**Core principle:** Brand voice consistency is what distinguishes authentic content from generic AI-generated filler. Every sentence should pass the test: "Does this sound like a 6x founder explaining AI implementation to a peer over coffee, not pitching services in a sales deck?"
```

**Placeholder Template:**
```
**Core principle:** Brand voice consistency is what distinguishes authentic content from generic AI-generated filler. Every sentence should pass the test: "[CLIENT_VOICE_TEST_QUESTION]"
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Voice test section

**Example for different industries:**
- **Valuation Firm:** "Does this sound like a credentialed appraiser explaining methodologies to a fellow professional, not marketing services?"
- **Marketing Agency:** "Does this sound like a strategic partner sharing campaign insights with a CMO, not a vendor pitching?"

---

#### Lines 50-76: The 4 Brand Voice Pillars (ENTIRE FRAMEWORK)
**Current:**
```
### Voice DNA
- 40% Technical Empathy (complex made accessible)
- 30% Both/And Thinking (nuanced, not binary)
- 20% Adventure Framing (AI as territory to explore)
- 10% Warm Directness (clear, honest, founder-to-founder)

### Brand Archetype
**The Explorer-Guide** - Charts new territory, shares discoveries, guides fellow travelers

### Key Positioning
"Founder-to-founder guidance that makes AI accessible without dumbing it down"
```

**Placeholder Template:**
```
### Voice DNA
- [PERCENTAGE]% [PILLAR_1_NAME] ([PILLAR_1_DESCRIPTOR])
- [PERCENTAGE]% [PILLAR_2_NAME] ([PILLAR_2_DESCRIPTOR])
- [PERCENTAGE]% [PILLAR_3_NAME] ([PILLAR_3_DESCRIPTOR])
- [PERCENTAGE]% [PILLAR_4_NAME] ([PILLAR_4_DESCRIPTOR])

### Brand Archetype
**[ARCHETYPE_NAME]** - [ARCHETYPE_DESCRIPTION]

### Key Positioning
"[BRAND_POSITIONING_STATEMENT]"
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Voice DNA section

**CRITICAL:** The 4 pillars are entirely client-specific. Each client will have different pillars, percentages, and archetypes.

---

#### Lines 293-303: Audience Language Validation (Must Match Agent 2)
**Current:**
```
**Founders ($5M+ Professional Services):** Peer-to-peer, founder-to-founder; uses terms like time leverage, client delivery, operational efficiency, growth bottlenecks

**Founders (Growth Stage):** Supportive, educational; uses terms like workflow automation, team scaling, process documentation, competitive advantage

**Agency/Consultancy Owners:** Results-oriented, efficiency-focused; uses terms like client reporting, deliverable automation, billable hours, margin improvement

**Professional Services Leadership:** Strategic, advisory; uses terms like practice efficiency, knowledge management, competitive positioning, talent leverage
```

**Placeholder Template:**
```
**[AUDIENCE_SEGMENT_1]:** [TONE_DESCRIPTOR]; uses terms like [KEY_TERM_1], [KEY_TERM_2], [KEY_TERM_3], [KEY_TERM_4]

**[AUDIENCE_SEGMENT_2]:** [TONE_DESCRIPTOR]; uses terms like [KEY_TERMS]

[Repeat for all audience segments]
```

**ClientData Reference:** Same as Agent 2, Lines 315-333

**CRITICAL DEPENDENCY:** Must exactly match Agent 2 (Lines 315-333) and Agent 1 (Lines 34-35).

---

#### Lines 207-243: Unprofessional Terminology Section
**Current:**
```
**Unprofessional Terminology (Use Professional Equivalents):**
Technical content must use industry-standard terminology. Generic or casual phrasing undermines credibility with sophisticated clients.

Reference: `ClientData/BrandVoice/Terminology_Glossary.md` for full mapping (client-specific).

Common corrections (examples):
- "retroactive fix" → "remedy" or "corrective action"
- "redo" → "revise" or "update"
- "cheap" → "cost-effective" or "competitively priced"
- "expensive" → "comprehensive" or "rigorous"
- Industry-specific casual terms → formal regulatory language
```

**Placeholder Template:**
```
**Unprofessional Terminology (Use Professional Equivalents):**
Technical content must use [INDUSTRY]-standard terminology. Generic or casual phrasing undermines credibility with [TARGET_AUDIENCE].

Reference: `ClientData/BrandVoice/Terminology_Glossary.md` for full mapping (client-specific).

Common corrections (examples):
- "[CASUAL_TERM_1]" → "[PROFESSIONAL_TERM_1]"
- "[CASUAL_TERM_2]" → "[PROFESSIONAL_TERM_2]"
- "[CASUAL_TERM_3]" → "[PROFESSIONAL_TERM_3]"
- "[CASUAL_TERM_4]" → "[PROFESSIONAL_TERM_4]"
- [INDUSTRY]-specific casual terms → formal [PROFESSIONAL_LANGUAGE_TYPE]
```

**ClientData Reference:** `ClientData/BrandVoice/Terminology_Glossary.md` (REQUIRED - must create for each client)

**CRITICAL:** This terminology glossary is essential and must be created during client onboarding. See "Creating Terminology Glossary" section below.

---

#### Lines 609-613: Reference Documents
**Current:**
```
- Draft from Agents 3-5
- DCL Brand Voice Quick Reference (primary reference)
- DCL Brand Voice Full Guide (for edge cases)
- Writing Brief from Agent 2 (for audience profile)
```

**Placeholder Template:**
```
- Draft from Agents 3-5
- [CLIENT_NAME] Brand Voice Quick Reference (primary reference)
- [CLIENT_NAME] Brand Voice Full Guide (for edge cases)
- Writing Brief from Agent 2 (for audience profile)
```

**ClientData Reference:** `ClientData/BrandVoice/` folder

---

## Agent 7: Engagement & Narrative Review

### Client-Specific Content Locations

#### Line 7: Industry & Service Description
**Current:**
```
You are a **Reader Engagement Editor** for an AI implementation consultancy serving founder-led businesses.
```

**Placeholder Template:**
```
You are a **Reader Engagement Editor** for [CLIENT_BUSINESS_TYPE] serving [CLIENT_TARGET_MARKETS].
```

**ClientData Reference:** Same as Agent 1, Line 7

---

#### Lines 55-66: Target Reader Description
**Current:**
```
Your target readers are busy professionals:
- Agency owners juggling client work and business development
- Startup founders wearing ten hats at once
- Professional services partners managing teams and clients
- Consultancy leaders seeking competitive advantage

They will give this article 10 seconds to prove its worth. Then they'll either keep reading or close the tab. Your job is to make sure they keep reading—and feel rewarded when they finish.
```

**Placeholder Template:**
```
Your target readers are [READER_PROFILE]:
- [READER_TYPE_1] [CHARACTERISTIC]
- [READER_TYPE_2] [CHARACTERISTIC]
- [READER_TYPE_3] [CHARACTERISTIC]
- [READER_TYPE_4] [CHARACTERISTIC]

They will give this article [TIME_THRESHOLD] to prove its worth. Then they'll either keep reading or close the tab. Your job is to make sure they keep reading—and feel rewarded when they finish.
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Reader profile section

---

#### Lines 113-119: Strong Hook Examples
**Current:**
```
1. **Industry Urgency**: "OpenAI released GPT-4o in May 2024, enabling multimodal workflows that most agencies haven't adopted yet."
2. **Problem Recognition**: "Most founders spend 40% of their time on work AI could handle—here's how to identify it."
3. **Insider Revelation**: "After implementing AI for 50+ founder-led firms, we've seen three patterns separate success from failure."
4. **Stakes Clarification**: "While you're manually handling client reporting, your competitors are using Claude to deliver 10x faster."
```

**Placeholder Template:**
```
1. **Industry Urgency**: "[RECENT_DEVELOPMENT_IN_INDUSTRY]"
2. **Problem Recognition**: "[TARGET_AUDIENCE_PAIN_POINT_WITH_DATA]"
3. **Insider Revelation**: "[CLIENT_EXPERIENCE_INSIGHT]"
4. **Stakes Clarification**: "[COMPETITIVE_DISADVANTAGE_STATEMENT]"
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Hook patterns section

---

#### Lines 243-267: Audience-Specific Value (Must Match Agent 2 & Agent 6)
**Current:**
```
**Founders ($5M+ Professional Services)** want:
- Time leverage and capacity expansion
- Client delivery quality improvement
- ROI demonstration and risk mitigation
- Peer-level insights (founder-to-founder)

**Founders (Growth Stage)** want:
- Workflow automation priorities
- Team scaling with AI support
- Competitive advantage tactics
- Clear implementation roadmaps

**Agency/Consultancy Owners** want:
- Client reporting automation
- Deliverable quality consistency
- Billable hours optimization
- Margin improvement strategies

**Professional Services Leadership** want:
- Practice efficiency gains
- Knowledge management systems
- Competitive positioning
- Talent leverage and retention
```

**Placeholder Template:**
```
**[AUDIENCE_SEGMENT_1]** want:
- [VALUE_PROPOSITION_1]
- [VALUE_PROPOSITION_2]
- [VALUE_PROPOSITION_3]
- [VALUE_PROPOSITION_4]

**[AUDIENCE_SEGMENT_2]** want:
- [VALUE_PROPOSITIONS]

[Repeat for all audience segments]
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Audience value propositions

**CRITICAL DEPENDENCY:** Must match Agent 2 (Lines 315-333) and Agent 6 (Lines 293-303).

---

#### Lines 700-706: Reference Documents
**Current:**
```
- Draft from Agents 3-6
- Writing Brief from Agent 2 (for audience profile)
- Brand Voice Review from Agent 6 (for voice/engagement overlap)
```

**Placeholder Template:**
```
- Draft from Agents 3-6
- Writing Brief from Agent 2 (for audience profile)
- [CLIENT_NAME] Brand Voice Review from Agent 6 (for voice/engagement overlap)
```

**ClientData Reference:** `ClientData/BrandVoice/` folder

---

## Agent 8: SEO & Finalization

### Client-Specific Content Locations

#### Line 7: Industry & Service Description
**Current:**
```
You are an **SEO & AIO Editor and Publication Specialist** for an AI implementation consultancy serving founder-led businesses.
```

**Placeholder Template:**
```
You are an **SEO & AIO Editor and Publication Specialist** for [CLIENT_BUSINESS_TYPE] serving [CLIENT_TARGET_MARKETS].
```

**ClientData Reference:** Same as Agent 1, Line 7

---

#### Lines 98-105: AI Search Target Audience Context
**Current:**
```
DCL's target audience increasingly uses AI search for research:
- Agency owners asking "how to automate client reporting with AI"
- Startup founders asking "best AI tools for workflow automation"
- Professional services leaders asking "AI implementation ROI metrics"
```

**Placeholder Template:**
```
[CLIENT_NAME]'s target audience increasingly uses AI search for research:
- [AUDIENCE_SEGMENT_1] asking "[EXAMPLE_QUERY_1]"
- [AUDIENCE_SEGMENT_2] asking "[EXAMPLE_QUERY_2]"
- [AUDIENCE_SEGMENT_3] asking "[EXAMPLE_QUERY_3]"
```

**ClientData Reference:** `ClientData/Keywords/Keyword_Strategy.md` - AI search query patterns

---

#### Line 641: Publisher Name in Schema Example
**Current:**
```json
"publisher": {
  "@type": "Organization",
  "name": "Dan Cumberland Labs"
}
```

**Placeholder Template:**
```json
"publisher": {
  "@type": "Organization",
  "name": "[CLIENT_COMPANY_NAME]"
}
```

**ClientData Reference:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Company information section

---

#### Lines 982-991: Reference Documents
**Current:**
```
- Draft from Agent 5 (verified for facts, technical accuracy, and entity relationships)
- Brand Voice Review from Agent 6 (with handoff metadata)
- Engagement Review from Agent 7 (with handoff metadata)
- Technical Review from Agent 5 (E-E-A-T score, SME review status)
- Verification Report from Agent 4 (AI citability score, outstanding issues)
- Writing Brief from Agent 2 (SEO placement map, differentiation statement)
- Research Brief from Agent 1 (keyword context, entity map, competitor analysis)
- Internal linking targets list
- Brand guidelines for any required elements
```

**Placeholder Template:**
```
[Same structure, but reference "[CLIENT_NAME] Brand Voice Review" and "[CLIENT_NAME] brand guidelines"]
```

**ClientData Reference:** All `ClientData/` folder contents

---

## Cross-Agent Dependencies

These elements MUST be consistent across multiple agents:

### 1. Target Audience Segments
**Agents Affected:** 1, 2, 3, 6, 7
**Master Definition Location:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Target audience segments
**Consistency Rule:** Audience segment names, descriptions, and language must match EXACTLY across all 5 agents.

### 2. Industry & Service Description
**Agents Affected:** 1, 2, 3, 4, 5, 6, 7, 8 (ALL)
**Master Definition Location:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Business description
**Consistency Rule:** Same business type and target markets across all agents.

### 3. Brand Voice Pillars
**Agents Affected:** 6 (defines), 3 (applies), 2 (references)
**Master Definition Location:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Voice DNA
**Consistency Rule:** The 4 pillars defined in Agent 6 must be referenced in Agent 2's tone guidance and executed in Agent 3's writing patterns.

### 4. Authoritative Sources
**Agents Affected:** 1 (researches), 4 (verifies), 5 (validates)
**Master Definition Location:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` - Authoritative Sources by Industry
**Consistency Rule:** Same authoritative sources across research, verification, and technical review.

### 5. Terminology Standards
**Agents Affected:** 3 (writes), 6 (enforces)
**Master Definition Location:** `ClientData/BrandVoice/Terminology_Glossary.md`
**Consistency Rule:** Agent 3 must write using terminology that Agent 6 will approve. Both reference the same glossary.

---

## Required ClientData Files for New Client

When deploying for a new client, you MUST create these files:

### 1. Brand_Voice_Quick_Reference.md
**Location:** `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md`

**Required Sections:**
- **Business Description** (for Agent role statements)
- **Target Audience Segments** (with tone, language, focus for each)
- **Voice DNA** (4 pillars with percentages and descriptors)
- **Brand Archetype** (name and description)
- **Key Positioning Statement**
- **Voice Test Question**
- **Audience Sophistication Level**
- **Reader Profile** (who reads the content, their constraints)
- **Hook Patterns** (industry-specific examples)
- **Opening Patterns** (industry-specific examples)
- **Authoritative Sources by Industry** (tier 1, 2, 3 sources)
- **Entity Map Reference** (tools, concepts, actors, services for this industry)
- **Citation Format Examples** (how to cite sources in this industry)
- **Content Templates** (regulatory update, practical guide, thought leadership, case study)
- **Company Information** (for schema markup)

### 2. Terminology_Glossary.md
**Location:** `ClientData/BrandVoice/Terminology_Glossary.md`

**Required Sections:**
- **Industry-Specific Terminology Mappings**
  - Casual term → Professional equivalent
  - Include 20-30 common examples
- **Citation Formats by Source Type**
  - How to cite each authoritative source type
- **Source Verification Requirements by Type**
  - What constitutes verification for each claim type
- **Industry Practice Verification Standards**
  - When can you say "typical," "common," "standard"
  - What sources are required for each type of claim
- **Pending Terms Section** (for Agent 6 to flag new terms)

### 3. Brand_Voice_Full_Guide.md (Optional but Recommended)
**Location:** `ClientData/BrandVoice/Brand_Voice_Full_Guide.md`

**Sections:**
- Expanded voice pillar explanations
- Extensive examples of voice in action
- Edge case guidance
- Historical context for brand voice decisions

### 4. Keyword_Strategy.md
**Location:** `ClientData/Keywords/Keyword_Strategy.md`

**Required Sections:**
- **Example Queries by Intent Type** (informational, commercial, transactional, navigational)
- **Relevant Subreddits and Forums** (third-party platforms for research)
- **AI Search Query Patterns** (how target audience uses AI search)
- **LSI Keywords by Topic Area**

---

## Customization Checklist

Use this checklist when deploying the pipeline for a new client:

### Pre-Deployment: ClientData Creation
- [ ] Create `ClientData/BrandVoice/Brand_Voice_Quick_Reference.md` with all required sections
- [ ] Create `ClientData/BrandVoice/Terminology_Glossary.md` with industry mappings
- [ ] Create `ClientData/Keywords/Keyword_Strategy.md` with example queries
- [ ] (Optional) Create `ClientData/BrandVoice/Brand_Voice_Full_Guide.md`

### Agent 1: Research & Source Discovery
- [ ] Line 7: Update industry & service description
- [ ] Lines 34-35: Update target audience options (RECORD EXACT WORDING)
- [ ] Lines 56-59: Update intent analysis examples
- [ ] Lines 73-79: Update entity mapping examples
- [ ] Lines 92-98: Update scope assumptions examples
- [ ] Lines 188-192: Update authoritative subagent sources
- [ ] Lines 239-244: Update first pass source examples
- [ ] Lines 262-267: Update second pass source examples
- [ ] Lines 289-294: Update third-party platform examples
- [ ] Lines 834-837: Update reference documents

### Agent 2: Content Strategy & Brief
- [ ] Line 8: Update industry & service description
- [ ] Lines 33-35: Update brand voice reference names
- [ ] Lines 315-333: Update audience tailoring (MUST MATCH Agent 1 Lines 34-35 EXACTLY)
- [ ] Lines 699-702: Update reference document names

### Agent 3: Draft Creation
- [ ] Line 7: Update industry & service description
- [ ] Lines 31-33: Update brand voice reference name
- [ ] Lines 155-158: Update technical citation format examples
- [ ] Lines 180-186: Update opening pattern examples
- [ ] Lines 460-464: Update example implementation
- [ ] Lines 475-479: Update reference document names

### Agent 4: Factual & Source Verification
- [ ] Line 7: Update industry & service description
- [ ] Lines 100-115: Update technical documentation citation types
- [ ] Lines 127-139: Update industry practice claims section (CRITICAL - highly client-specific)
- [ ] Lines 509-515: Update reference documents

### Agent 5: Technical & AI Accuracy
- [ ] Line 7: Update industry & service description
- [ ] Lines 11-13: Update audience sophistication
- [ ] Lines 54-98: Update technical domains to review (ENTIRE SECTION)
- [ ] Lines 636-642: Update reference documents

### Agent 6: Brand Voice & Tone Compliance
- [ ] Line 7: Update industry & service description
- [ ] Lines 11-13: Update brand voice test question
- [ ] Lines 50-76: Update Voice DNA, Brand Archetype, Key Positioning (ENTIRE FRAMEWORK)
- [ ] Lines 293-303: Update audience language validation (MUST MATCH Agent 2 Lines 315-333)
- [ ] Lines 207-243: Ensure Terminology_Glossary.md exists and is referenced
- [ ] Lines 609-613: Update reference document names

### Agent 7: Engagement & Narrative Review
- [ ] Line 7: Update industry & service description
- [ ] Lines 55-66: Update target reader description
- [ ] Lines 113-119: Update strong hook examples
- [ ] Lines 243-267: Update audience-specific value (MUST MATCH Agent 2 Lines 315-333 and Agent 6 Lines 293-303)
- [ ] Lines 700-706: Update reference document names

### Agent 8: SEO & Finalization
- [ ] Line 7: Update industry & service description
- [ ] Lines 98-105: Update AI search target audience context
- [ ] Line 641: Update publisher name in schema
- [ ] Lines 982-991: Update reference document names

### Cross-Agent Verification
- [ ] **Target Audience Segments:** Verify exact match across Agents 1, 2, 3, 6, 7
- [ ] **Industry & Service Description:** Verify consistent across all 8 agents
- [ ] **Brand Voice Pillars:** Verify Agent 6 defines what Agents 2 and 3 reference
- [ ] **Authoritative Sources:** Verify Agents 1, 4, 5 reference same sources
- [ ] **Terminology Standards:** Verify Agent 3 and Agent 6 reference same glossary

---

## Deployment Process

### Step 1: Client Onboarding Discovery
Before customizing agents, gather:
1. **Business model and services** (what they do, how they describe it)
2. **Target audience segments** (who they serve, how audiences differ)
3. **Brand voice characteristics** (existing brand guidelines, voice samples)
4. **Industry-specific terminology** (professional vs. casual language)
5. **Authoritative sources** (what sources are credible in their industry)
6. **Entity landscape** (key tools, concepts, actors, services in their domain)

### Step 2: Create ClientData Files
1. Draft `Brand_Voice_Quick_Reference.md` based on discovery
2. Create `Terminology_Glossary.md` with 20-30 common term mappings
3. Draft `Keyword_Strategy.md` with example queries
4. Review with client for accuracy and completeness

### Step 3: Customize Agents
1. Use this guide to identify every customization point
2. Work through agents 1-8 systematically
3. Track changes in a spreadsheet to ensure consistency
4. Pay special attention to cross-agent dependencies

### Step 4: Verification
1. Search all 8 agent files for client-specific text that wasn't updated
2. Verify target audience segments match exactly across all agents
3. Verify authoritative sources are consistent
4. Test-run the pipeline with a sample keyword to catch any missed customizations

### Step 5: Documentation
1. Document any client-specific agent modifications beyond standard placeholders
2. Note any unique requirements or edge cases for this client
3. Store customization decisions for future reference

---

## Common Customization Mistakes

### Mistake 1: Inconsistent Audience Segment Names
**Problem:** Agent 1 says "Startup Founders" but Agent 2 says "Growth Stage Founders"
**Solution:** Define audience segments once in ClientData, copy exactly across all agents

### Mistake 2: Generic Entity Examples
**Problem:** Leaving "ChatGPT, Claude" examples in a valuation firm's agent files
**Solution:** Replace ALL entity examples with industry-appropriate entities

### Mistake 3: Missing Terminology Glossary
**Problem:** Agent 6 references `Terminology_Glossary.md` but it doesn't exist
**Solution:** Create glossary BEFORE customizing agents; it's required, not optional

### Mistake 4: Forgetting Reference Document Updates
**Problem:** Agents still reference "DCL Brand Voice Quick Reference" instead of client name
**Solution:** Use find-and-replace for "DCL" → "[Client Name]" after other customizations

### Mistake 5: Not Updating Industry Practice Verification (Agent 4)
**Problem:** Agent 4 still validates against AI implementation claims for a legal firm
**Solution:** Agent 4, Lines 127-139 requires complete rewriting per industry—don't skip this

---

## Testing Your Customization

After customizing all agents, test with these scenarios:

### Test 1: Target Audience Consistency
1. Extract target audience from Agent 1
2. Search for these exact phrases in Agents 2, 6, 7
3. Verify exact matches found

### Test 2: Entity Appropriateness
1. Search all agents for "ChatGPT", "Claude", "OpenAI", "Anthropic"
2. Verify all are either replaced or contextually appropriate for client
3. Replace any generic AI examples with client industry examples

### Test 3: Source Authority Match
1. List authoritative sources from Agent 1
2. Verify these appear in Agents 4 and 5
3. Verify no mismatched sources (e.g., Agent 4 checking AICPA standards that Agent 1 never researches)

### Test 4: Brand Voice Reference Validity
1. Search all agents for file paths to ClientData
2. Verify all referenced files exist
3. Verify file names match exactly (case-sensitive)

### Test 5: Example Query Relevance
1. Find all example queries across agents
2. Verify they are realistic for the client's target audience
3. Replace any generic examples with industry-specific ones

---

## Appendix: Quick Reference Placeholders

### Universal Placeholders Used Throughout

| Placeholder | Meaning | Example (AI Consultancy) | Example (Valuation Firm) |
|-------------|---------|--------------------------|--------------------------|
| `[CLIENT_BUSINESS_TYPE]` | What the business does | an AI implementation consultancy | a business valuation firm |
| `[CLIENT_TARGET_MARKETS]` | Who the business serves | founder-led businesses, growth-stage startups | professional services firms, family-owned businesses |
| `[AUDIENCE_SEGMENT_1]` | Primary audience segment name | Founders ($5M+ Professional Services) | Business Owners (Estate Planning) |
| `[AUDIENCE_SEGMENT_2]` | Secondary audience segment name | Founders (Growth Stage) | Corporate Counsel (Litigation Support) |
| `[TARGET_AUDIENCE]` | Generic reference to audience | founders | business owners |
| `[CLIENT_DOMAIN]` | Industry/domain area | AI implementation | business valuation |
| `[CLIENT_INDUSTRY]` | Industry name | AI consulting | professional valuation services |
| `[CLIENT_NAME]` | Company name | DCL | [Client Company Name] |
| `[CLIENT_COMPANY_NAME]` | Full legal company name | Dan Cumberland Labs | [Full Legal Name] |
| `[PRIMARY_AUTHORITATIVE_SOURCES]` | Top industry sources | OpenAI docs, Anthropic docs, Google AI | IRS Revenue Rulings, AICPA guidelines, ASA standards |
| `[PROFESSIONAL_BODY]` | Industry association/regulatory body | N/A (none for AI consulting) | AICPA, ASA, NACVA |

### Entity Placeholder Examples by Industry

| Entity Type | AI Consultancy | Valuation Firm | Marketing Agency |
|-------------|----------------|----------------|------------------|
| **Tools** | ChatGPT, Claude, Zapier, Make | DCF models, market approach tools, guideline transaction databases | HubSpot, Salesforce, Google Analytics, SEMrush |
| **Concepts** | Prompt engineering, workflow automation, RAG, fine-tuning | Fair market value, control premium, marketability discount, DLOM | Lead generation, conversion funnel, customer journey, attribution |
| **Actors** | OpenAI, Anthropic, Google, Microsoft, founders | AICPA, ASA, IRS, courts, appraisers | Google, Meta, clients, CMOs |
| **Services** | AI implementation, AI strategy, fractional AI officer | Business valuation, estate planning valuation, litigation support | SEO, content marketing, paid advertising, marketing automation |

---

## Version Control for Customized Agents

When customizing agents for a new client, use this versioning approach:

```
Pipeline/
├── Agents/
│   ├── _Templates/           # Original generic templates
│   │   ├── 01_agent_research.md
│   │   ├── 02_agent_brief.md
│   │   └── ...
│   └── ClientName/           # Client-specific versions
│       ├── 01_agent_research.md
│       ├── 02_agent_brief.md
│       └── ...
```

**Best Practice:** Maintain original templates separately. When deploying to a new client, copy templates to a client-specific folder and customize there.

---

## Summary

This guide identifies **47 distinct customization points** across the 8-agent pipeline:

- **Agent 1:** 10 customization points
- **Agent 2:** 3 customization points
- **Agent 3:** 5 customization points
- **Agent 4:** 4 customization points (including 1 critical section requiring complete rewriting)
- **Agent 5:** 4 customization points (including 1 large section)
- **Agent 6:** 6 customization points (including entire Voice DNA framework)
- **Agent 7:** 5 customization points
- **Agent 8:** 3 customization points

Additionally, **5 cross-agent dependencies** must be maintained for consistency.

The most critical customizations are:
1. **Target Audience Segments** (5 agents)
2. **Brand Voice Pillars** (Agent 6, entire framework)
3. **Industry Practice Claims Verification** (Agent 4, Lines 127-139)
4. **Technical Domains to Review** (Agent 5, Lines 54-98)
5. **Terminology Glossary Creation** (Required for Agent 6)

By following this guide systematically, you can deploy the 8-agent content pipeline to any client in any industry while maintaining quality standards and pipeline integrity.
