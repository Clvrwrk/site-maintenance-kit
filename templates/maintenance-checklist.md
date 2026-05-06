# Site Maintenance Checklist

**Site:** ___________________________
**Date:** ___________________________
**Auditor:** ___________________________

---

## Phase 1: Sitemap Validation

- [ ] Sitemap exists at `/sitemap.xml`
- [ ] Sitemap is valid XML (no parse errors)
- [ ] All URLs in sitemap return 200 OK
- [ ] No redirect (301/302) URLs in sitemap
- [ ] Sitemap is referenced in `robots.txt`
- [ ] Sitemap is submitted in Google Search Console
- [ ] Sitemap is submitted in Bing Webmaster Tools

**Notes:**

---

## Phase 2: Page Indexing Health

For each critical page, verify:

| Page URL | HTTP Status | Noindex? | Canonical OK? | Robots.txt Blocked? |
|----------|-------------|----------|---------------|---------------------|
| / (Home) | | | | |
| /about | | | | |
| /services | | | | |
| /contact | | | | |
| *(add more)* | | | | |

**Notes:**

---

## Phase 3: SSR Verification

For each critical page, verify:

| Page URL | Title in Source? | H1 in Source? | Schema in Source? | JS-Disabled View OK? |
|----------|-----------------|---------------|-------------------|----------------------|
| / (Home) | | | | |
| /about | | | | |
| /services | | | | |
| *(add more)* | | | | |

**Notes:**

---

## Phase 4: Schema.org, Technical SEO & AEO

For each critical page, verify:

| Page URL | Meta Title | Meta Desc | Canonical | Schema Types | FAQPage? |
|----------|-----------|-----------|-----------|--------------|----------|
| / (Home) | | | | | |
| /about | | | | | |
| /services | | | | | |
| *(add more)* | | | | | |

**Notes:**

---

## Phase 5: PageSpeed 95+ Audit

For each critical page, verify:

| Page URL | Mobile Score | LCP | CLS | TBT | PASS/FAIL |
|----------|-------------|-----|-----|-----|-----------|
| / (Home) | | | | | |
| /about | | | | | |
| /services | | | | | |
| *(add more)* | | | | | |

**Notes:**

---

## Summary

| Phase | Status | Issues Found |
|-------|--------|--------------|
| 1. Sitemap Validation | PASS / FAIL | |
| 2. Page Indexing Health | PASS / FAIL | |
| 3. SSR Verification | PASS / FAIL | |
| 4. Schema.org / AEO | PASS / FAIL | |
| 5. PageSpeed 95+ | PASS / FAIL | |

**Action Items:**

1.
2.
3.
