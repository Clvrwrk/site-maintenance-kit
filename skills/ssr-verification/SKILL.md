---
name: ssr-verification
description: Workflow and scripts for verifying Full Server-Side Rendering (SSR) across all pages of a web application. Use this skill to ensure search engine crawlers and LLMs receive fully rendered HTML without requiring JavaScript execution.
license: Complete terms in LICENSE.txt
---

# SSR Verification Skill

This skill provides the methodology and tools to verify that a website is fully Server-Side Rendered (SSR). Full SSR is critical for SEO and Answer Engine Optimization (AEO) because it ensures that search engine crawlers (Googlebot, Bingbot) and LLM scrapers (ChatGPT, Perplexity) can immediately access the content without needing to execute JavaScript.

## Why SSR Verification Matters

While Googlebot can render JavaScript, it does so in a two-pass process (crawling first, rendering later), which can delay indexing. Other crawlers and LLM scrapers often do not execute JavaScript at all. If your content relies on client-side rendering (CSR), it may be invisible to these systems.

## Verification Workflow

### Step 1: Disable JavaScript in Browser
The simplest manual test is to disable JavaScript in your browser and load the page.
1. Open Chrome DevTools (F12).
2. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac) to open the Command Menu.
3. Type `Disable JavaScript` and press Enter.
4. Reload the page.
5. **Verification:** All critical content, navigation, and structured data must be visible and functional.

### Step 2: View Page Source
Do not use "Inspect Element" (which shows the DOM after JS execution). Instead, use "View Page Source" (`Ctrl+U` or `Cmd+U`).
1. Search for critical content (e.g., main headings, article text).
2. Search for SEO metadata (`<title>`, `<meta name="description">`).
3. Search for Schema.org structured data (`<script type="application/ld+json">`).
4. **Verification:** All these elements must be present in the raw HTML source.

### Step 3: Automated Verification Script
Use the provided Python script to programmatically verify SSR for a list of URLs. The script fetches the raw HTML (without executing JS) and checks for the presence of critical elements.

**Usage:**
```bash
python /home/ubuntu/skills/ssr-verification/scripts/verify_ssr.py <url_or_sitemap>
```

## Common SSR Failures & Fixes

| Failure | Cause | Fix |
|---------|-------|-----|
| Blank page on load | App is entirely Client-Side Rendered (CSR) | Implement SSR framework (Next.js, Nuxt, Astro) or pre-rendering. |
| Missing content | Data fetching happens in `useEffect` or `onMounted` | Move data fetching to server-side functions (e.g., `getServerSideProps`, `Astro.props`). |
| Missing Schema | Schema injected via client-side script | Render JSON-LD directly in the HTML `<head>` on the server. |
| Flash of Unstyled Content (FOUC) | Critical CSS loaded asynchronously | Inline critical CSS in the `<head>`. |

## References
- [Google Search: Understand the JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
