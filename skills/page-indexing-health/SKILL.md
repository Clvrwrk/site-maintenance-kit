---
name: page-indexing-health
description: Workflow and scripts for verifying that all critical pages are indexed by Google, Bing, and other search engines, and identifying indexing blockers.
license: Complete terms in LICENSE.txt
---

# Page Indexing Health Check Skill

This skill provides the methodology to verify that every page you want indexed is actually indexed by search engines, and to diagnose why certain pages might be blocked.

## 1. Indexing Verification Methods

### Method A: Google Search Console (Recommended)
The most accurate way to check indexing status is via Google Search Console (GSC).
1. Navigate to GSC > Pages.
2. Review the "Why pages aren't indexed" report.
3. Common issues to fix:
   - "Crawled - currently not indexed" (Often a quality or crawl budget issue)
   - "Discovered - currently not indexed" (Often a crawl budget or server overload issue)
   - "Duplicate without user-selected canonical" (Fix canonical tags)

### Method B: Site Search (Quick Check)
For a quick manual check, use the `site:` operator in Google or Bing.
- Search `site:example.com/specific-page-url`
- If the page appears, it is indexed.

### Method C: DataForSEO API (Automated)
If you have DataForSEO credentials, you can automate indexing checks across thousands of URLs.
- Use the SERP API with the keyword `site:example.com/url`.
- If results are returned, the page is indexed.

## 2. Identifying Indexing Blockers

If a page is not indexed, check the following:

1. **Robots.txt:** Ensure the URL path is not disallowed in `/robots.txt`.
2. **Noindex Tag:** Check the page source for `<meta name="robots" content="noindex">` or an `X-Robots-Tag: noindex` HTTP header.
3. **Canonicalization:** Ensure the page does not have a canonical tag pointing to a different URL.
4. **Server Errors:** Ensure the page returns a 200 OK status code (not 404, 500, etc.).
5. **Internal Linking:** Orphan pages (pages with no internal links pointing to them) are rarely indexed. Ensure the page is linked from the sitemap and other pages.

## 3. Automated Indexing Blocker Check Script

Use the provided script to check a URL for common indexing blockers (noindex, canonical, robots.txt).

**Usage:**
```bash
python /home/ubuntu/skills/page-indexing-health/scripts/check_blockers.py <url>
```

## References
- [Google Search: Block Search indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [Google Search: Intro to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
