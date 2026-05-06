---
name: sitemap-validation
description: Workflow and scripts for validating XML sitemaps to ensure full exposure to Google, Bing, DuckDuckGo, and Firefox crawl bots.
license: Complete terms in LICENSE.txt
---

# Sitemap Validation & Search Engine Coverage Skill

This skill provides the methodology to validate XML sitemaps and ensure they are properly configured to maximize crawl efficiency and search engine exposure.

## 1. Sitemap Requirements

A valid XML sitemap must meet the following criteria:
- **Format:** Must be valid XML following the `http://www.sitemaps.org/schemas/sitemap/0.9` schema.
- **Encoding:** Must be UTF-8 encoded.
- **Size Limits:** Maximum 50,000 URLs and 50MB uncompressed per sitemap file.
- **URLs:** Must contain absolute URLs (including `https://`).
- **Clean URLs:** Must only contain indexable URLs (200 OK, no canonicalized URLs, no noindex tags).

## 2. Validation Workflow

### Step 1: XML Validation
Ensure the sitemap is well-formed XML. Broken XML will cause search engines to reject the entire file.

### Step 2: URL Health Check
A sitemap should only contain "clean" URLs. Including broken or redirected URLs wastes crawl budget.
- Verify all URLs return a 200 OK status.
- Verify no URLs redirect (301/302).
- Verify no URLs return 404 Not Found or 500 Server Error.

### Step 3: Search Engine Submission
To ensure full exposure, the sitemap must be discoverable by all major bots (Googlebot, Bingbot, DuckDuckBot).
1. **Robots.txt:** Add the sitemap directive to the bottom of your `robots.txt` file:
   `Sitemap: https://example.com/sitemap.xml`
2. **Google Search Console:** Submit the sitemap URL in the GSC Sitemaps report.
3. **Bing Webmaster Tools:** Submit the sitemap URL in Bing Webmaster Tools (this also covers Yahoo and DuckDuckGo).

## 3. Automated Sitemap Validation Script

Use the provided script to parse an XML sitemap and validate the health of its URLs.

**Usage:**
```bash
python /home/ubuntu/skills/sitemap-validation/scripts/validate_sitemap.py <sitemap_url>
```

## References
- [Google Search: Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Sitemaps.org Protocol](https://www.sitemaps.org/protocol.html)
