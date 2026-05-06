---
name: schema-seo-aeo
description: Guidelines and scripts for implementing Schema.org structured data, Technical SEO, and Answer Engine Optimization (AEO) to maximize visibility in Google Search and LLM-based search engines (ChatGPT, Perplexity). Use this skill whenever building or auditing any page for SEO, structured data, or AI search visibility.
license: Complete terms in LICENSE.txt
---

# Schema.org, Technical SEO & AEO Skill

This skill provides the framework for optimizing a website for both traditional search engines (Google, Bing) and modern Answer Engines (ChatGPT, Perplexity, Google AI Overviews).

## 1. Technical SEO Fundamentals

Before optimizing for AI, the technical foundation must be flawless.
- **Meta Tags:** Every page must have a unique `<title>` and `<meta name="description">`.
- **Robots Meta:** Use `<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">` to allow maximum extraction by search engines.
- **Canonical Tags:** Every page must have a self-referencing `<link rel="canonical" href="...">` to prevent duplicate content issues.

## 2. Schema.org Structured Data (Entity Graph)

AI search engines rely heavily on structured data to understand entities and their relationships. Instead of isolated schema blocks, build an interconnected Entity Graph using `@id`.

### Core Entities Required:
1. **Organization:** Defines the brand.
2. **WebSite:** Defines the site structure and search action.
3. **WebPage:** Defines the specific page, linking to the Organization via `publisher`.
4. **Article / Service / Product:** Defines the primary content of the page.
5. **FAQPage:** Critical for AEO. Explicitly answers user questions.

### Implementation Rules:
- Always use **JSON-LD** format.
- Inject JSON-LD in the `<head>` of the document via Server-Side Rendering (SSR).
- Validate using the Google Rich Results Test at https://search.google.com/test/rich-results

## 3. Answer Engine Optimization (AEO) Best Practices

LLMs use Retrieval-Augmented Generation (RAG) to answer queries. To be cited, your content must be easily extractable and highly relevant.

1. **Direct Answers:** Answer the target question directly in the first paragraph under the heading.
2. **Information Density:** Use tables, bullet points, and bold text to structure data. LLMs extract structured text more accurately than long prose.
3. **Brand Positioning:** Consistently state what your brand does using the formula: [Brand] is a [Category] that helps [Audience] solve [Problem].
4. **Comprehensive FAQs:** Anticipate follow-up questions and answer them on the page.

## 4. Automated Audit Script

Use the provided script to audit a page for Technical SEO and Schema.org presence.

Usage:
  python /home/ubuntu/skills/schema-seo-aeo/scripts/audit_seo.py <url>

## References
- Google Search: Intro to Structured Data: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- Google Search: Robots Meta Tag: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
