# Technical SEO Checklist

This checklist covers infrastructure and technical requirements that support content discoverability in both traditional search and AI-powered search systems.

---

## 1. AI Crawler Access

AI search systems (Perplexity, ChatGPT, Google AI Overviews, Claude) use crawlers to index content. Verify these crawlers are not blocked.

### robots.txt Verification

| Crawler | User-Agent | Status | Action Required |
|---------|------------|--------|-----------------|
| GPTBot | GPTBot | ✅ Allowed / ❌ Blocked | [None / Update robots.txt] |
| PerplexityBot | PerplexityBot | ✅ Allowed / ❌ Blocked | [None / Update robots.txt] |
| OAI-SearchBot | OAI-SearchBot | ✅ Allowed / ❌ Blocked | [None / Update robots.txt] |
| ClaudeBot | ClaudeBot | ✅ Allowed / ❌ Blocked | [None / Update robots.txt] |
| Googlebot | Googlebot | ✅ Allowed / ❌ Blocked | [None / Update robots.txt] |
| Bingbot | Bingbot | ✅ Allowed / ❌ Blocked | [None / Update robots.txt] |

**How to Check:**
```bash
curl -s https://[domain]/robots.txt | grep -i "user-agent\|disallow\|allow"
```

**Recommended robots.txt Configuration:**
```
User-agent: *
Allow: /

# Explicitly allow AI crawlers
User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

# Block only sensitive paths
Disallow: /admin/
Disallow: /private/
Disallow: /api/
```

**Common Issues:**
- ❌ Blanket `Disallow: /` blocking all crawlers
- ❌ Plugin-generated robots.txt blocking AI crawlers
- ❌ Hosting provider default blocking crawlers

---

## 2. Indexability

Each page must be indexable by search engines.

### Page-Level Checks

| Check | Status | How to Verify |
|-------|--------|---------------|
| Not noindex | ✅/❌ | Check `<meta name="robots" content="noindex">` |
| Not blocked by robots.txt | ✅/❌ | Check robots.txt for path blocks |
| Canonical URL correct | ✅/❌ | Check `<link rel="canonical">` is self-referencing |
| Included in sitemap | ✅/❌ | Check sitemap.xml for URL |
| HTTP status 200 | ✅/❌ | No 3xx, 4xx, or 5xx errors |

### Canonical URL Requirements

**Correct:** Self-referencing canonical
```html
<!-- On page https://example.com/blog/article-slug -->
<link rel="canonical" href="https://example.com/blog/article-slug">
```

**Issues to Avoid:**
- ❌ Missing canonical tag
- ❌ Canonical pointing to different page (unless intentional consolidation)
- ❌ HTTP vs HTTPS mismatch
- ❌ Trailing slash inconsistency
- ❌ www vs non-www mismatch

### Sitemap Verification

| Check | Status |
|-------|--------|
| Sitemap exists at /sitemap.xml | ✅/❌ |
| Sitemap is valid XML | ✅/❌ |
| All published articles included | ✅/❌ |
| Sitemap submitted to Google Search Console | ✅/❌ |
| Sitemap updated on new publish | ✅/❌ |

---

## 3. Infrastructure

Core technical requirements for SEO and user experience.

### HTTPS & Security

| Check | Status | How to Verify |
|-------|--------|---------------|
| HTTPS enforced | ✅/❌ | HTTP redirects to HTTPS |
| Valid SSL certificate | ✅/❌ | No browser warnings |
| HSTS header present | ✅/❌ | `Strict-Transport-Security` header |
| No mixed content | ✅/❌ | All resources load over HTTPS |

### Mobile Friendliness

| Check | Status | How to Verify |
|-------|--------|---------------|
| Responsive design | ✅/❌ | Test at 375px width |
| Viewport meta tag | ✅/❌ | `<meta name="viewport" content="width=device-width, initial-scale=1">` |
| Touch targets adequate | ✅/❌ | Buttons/links ≥48px |
| No horizontal scroll | ✅/❌ | Content fits viewport |
| Text readable without zoom | ✅/❌ | Base font ≥16px |

**Mobile-Friendly Test:** https://search.google.com/test/mobile-friendly

### Core Web Vitals

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| LCP (Largest Contentful Paint) | ≤2.5s | [X.Xs] | ✅/❌ |
| INP (Interaction to Next Paint) | ≤200ms | [Xms] | ✅/❌ |
| CLS (Cumulative Layout Shift) | ≤0.1 | [X.XX] | ✅/❌ |

**How to Check:**
- PageSpeed Insights: https://pagespeed.web.dev/
- Chrome DevTools → Lighthouse
- Google Search Console → Core Web Vitals

---

## 4. Semantic HTML Requirements

Proper HTML semantics improve accessibility and help AI systems understand content structure.

### Document Structure

| Element | Purpose | Implementation |
|---------|---------|----------------|
| `<article>` | Wraps the main article content | Required for all blog posts |
| `<main>` | Contains primary page content | One per page, wraps article |
| `<section>` | Groups related content | Use for major content divisions |
| `<header>` | Page/article header | Masthead, article title |
| `<footer>` | Page/article footer | Author info, related links |
| `<nav>` | Navigation sections | TOC, menus |
| `<aside>` | Supplementary content | Sidebar, callouts |

### Article Wrapper Template

```html
<main>
  <article>
    <header>
      <h1>[Article Title]</h1>
      <p class="meta">[Author] | [Date]</p>
    </header>

    <section id="introduction">
      [Answer Box / Intro content]
    </section>

    <nav aria-label="Table of Contents">
      [TOC if applicable]
    </nav>

    <section id="section-1">
      <h2>[Section Title]</h2>
      [Content]
    </section>

    <!-- Additional sections -->

    <footer>
      [Author bio, related articles]
    </footer>
  </article>
</main>
```

### Table Semantic Requirements

All tables must use proper semantic markup:

```html
<table>
  <caption>Description of table contents</caption>
  <thead>
    <tr>
      <th scope="col">Column Header 1</th>
      <th scope="col">Column Header 2</th>
      <th scope="col">Column Header 3</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Data cell</td>
      <td>Data cell</td>
      <td>Data cell</td>
    </tr>
  </tbody>
</table>
```

| Element | Requirement |
|---------|-------------|
| `<caption>` | Describes table purpose (helps AI extraction) |
| `<thead>` | Wraps header row |
| `<th scope="col">` | For column headers |
| `<th scope="row">` | For row headers (first column when applicable) |
| `<tbody>` | Wraps data rows |

### Snippet Control

Use `data-nosnippet` attribute to exclude non-content elements from AI/search snippets:

```html
<nav data-nosnippet>
  [Navigation - excluded from snippets]
</nav>

<aside data-nosnippet>
  [Sidebar content - excluded from snippets]
</aside>

<footer data-nosnippet>
  [Footer - excluded from snippets]
</footer>
```

**Elements to Exclude:**
- Site navigation
- Footer navigation
- Sidebar widgets
- Cookie notices
- Newsletter signup forms
- Promotional banners
- Related posts widgets

---

## 5. Schema Verification

Structured data helps search engines and AI systems understand content.

### Required Schema: Article

Every article must have Article schema with `dateModified`:

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "[Article Title]",
  "description": "[Meta description]",
  "datePublished": "YYYY-MM-DD",
  "dateModified": "YYYY-MM-DD",
  "author": {
    "@type": "Person",
    "name": "[Author Name]",
    "sameAs": [
      "https://www.linkedin.com/in/[author-linkedin]",
      "https://twitter.com/[author-twitter]"
    ]
  },
  "publisher": {
    "@type": "Organization",
    "name": "[Organization Name]",
    "logo": {
      "@type": "ImageObject",
      "url": "https://[domain]/logo.png"
    },
    "sameAs": [
      "https://www.linkedin.com/company/[company-linkedin]",
      "https://twitter.com/[company-twitter]",
      "https://www.facebook.com/[company-facebook]"
    ]
  },
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://[domain]/blog/[article-slug]"
  }
}
```

### Schema: Person (Author)

Must include `sameAs` links to social profiles:

```json
{
  "@type": "Person",
  "name": "[Author Name]",
  "jobTitle": "[Title]",
  "url": "https://[domain]/about/[author-slug]",
  "sameAs": [
    "https://www.linkedin.com/in/[author-linkedin]",
    "https://twitter.com/[author-twitter]"
  ]
}
```

### Schema: Organization

Must include `sameAs` links to company profiles:

```json
{
  "@type": "Organization",
  "name": "[Organization Name]",
  "url": "https://[domain]",
  "logo": "https://[domain]/logo.png",
  "sameAs": [
    "https://www.linkedin.com/company/[company-linkedin]",
    "https://twitter.com/[company-twitter]",
    "https://www.facebook.com/[company-facebook]",
    "https://www.youtube.com/[company-youtube]"
  ]
}
```

### Conditional Schema: FAQ

When article contains FAQ section:

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[Question text]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Answer text]"
      }
    }
  ]
}
```

### Schema Validation

| Check | Tool | Status |
|-------|------|--------|
| Schema syntax valid | Google Rich Results Test | ✅/❌ |
| No errors or warnings | Schema.org Validator | ✅/❌ |
| dateModified present | Manual check | ✅/❌ |
| sameAs links valid | Link checker | ✅/❌ |

**Validation Tools:**
- Google Rich Results Test: https://search.google.com/test/rich-results
- Schema.org Validator: https://validator.schema.org/

---

## Pre-Publish Technical Checklist

Use this checklist before publishing any new article:

### Crawler Access
- [ ] AI crawlers (GPTBot, PerplexityBot, OAI-SearchBot, ClaudeBot) not blocked in robots.txt

### Indexability
- [ ] Page is not noindex
- [ ] Page is not blocked by robots.txt
- [ ] Canonical URL is self-referencing
- [ ] Page will be added to sitemap on publish

### Infrastructure
- [ ] HTTPS enforced
- [ ] Mobile friendly
- [ ] Core Web Vitals passing (LCP ≤2.5s, INP ≤200ms, CLS ≤0.1)

### Semantic HTML
- [ ] Article wrapped in `<article>` tag
- [ ] Main content in `<main>` tag
- [ ] Sections use `<section>` tags with IDs
- [ ] Tables have `<thead>`, `<th scope>`, and `<caption>`
- [ ] Navigation/footer/sidebar have `data-nosnippet`

### Schema Markup
- [ ] Article schema with `dateModified`
- [ ] Person schema with `sameAs` links for author
- [ ] Organization schema with `sameAs` links
- [ ] FAQ schema (if FAQ section exists)

---

## Quarterly Audit Checklist

Perform these checks quarterly:

### Crawler Access Audit
- [ ] Verify robots.txt hasn't been modified to block crawlers
- [ ] Check server logs for AI crawler activity
- [ ] Confirm no new plugins/updates blocking crawlers

### Indexability Audit
- [ ] Review Google Search Console for indexing issues
- [ ] Check for pages excluded from index
- [ ] Verify sitemap is complete and up-to-date

### Performance Audit
- [ ] Run PageSpeed Insights on key pages
- [ ] Review Core Web Vitals in Search Console
- [ ] Check mobile usability report

### Schema Audit
- [ ] Validate schema on sample articles
- [ ] Verify all author/organization sameAs links are current
- [ ] Check for schema errors in Search Console

---

## Tools Reference

| Purpose | Tool | URL |
|---------|------|-----|
| robots.txt check | Google Robots Testing Tool | https://search.google.com/test/robots-testing-tool |
| Mobile friendly test | Google Mobile-Friendly Test | https://search.google.com/test/mobile-friendly |
| Page speed | PageSpeed Insights | https://pagespeed.web.dev/ |
| Schema validation | Google Rich Results Test | https://search.google.com/test/rich-results |
| Schema validation | Schema.org Validator | https://validator.schema.org/ |
| Indexing status | Google Search Console | https://search.google.com/search-console |
| AI visibility | Perplexity Labs | Check domain citations |
