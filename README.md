# Site Maintenance Kit

A standalone, installable maintenance repository containing modular Manus skills and audit scripts for comprehensive website health verification. Designed to be cloned into any project and used as a global standard across all repositories.

---

## What This Kit Does

This kit provides five specialized skills that work together as a complete maintenance system. Each skill is independently usable, and the **Maintenance Orchestrator** ties them all together into a single audit command.

| Skill | Purpose |
|-------|---------|
| `ssr-verification` | Verifies Full Server-Side Rendering for all crawlers and LLMs |
| `schema-seo-aeo` | Audits Schema.org, Technical SEO, and Answer Engine Optimization |
| `page-indexing-health` | Checks that every critical page is indexable and unblocked |
| `sitemap-validation` | Validates XML sitemaps for Google, Bing, and DuckDuckGo |
| `pagespeed-95` | Audits Core Web Vitals and PageSpeed score against the 95+ target |
| `maintenance-orchestrator` | Master workflow that runs all five checks in the correct order |

---

## Quick Start

### 1. Install in a Project

Clone this repository into the root of any project:

```bash
git clone https://github.com/YOUR_USERNAME/site-maintenance-kit.git .maintenance
```

Or add it as a Git submodule for automatic updates:

```bash
git submodule add https://github.com/YOUR_USERNAME/site-maintenance-kit.git .maintenance
```

### 2. Install Python Dependencies

```bash
pip install requests beautifulsoup4
```

### 3. Run a Full Audit

```bash
python .maintenance/skills/maintenance-orchestrator/scripts/run_full_audit.py https://yoursite.com
```

With a PageSpeed API key (recommended for production use):

```bash
python .maintenance/skills/maintenance-orchestrator/scripts/run_full_audit.py https://yoursite.com YOUR_PSI_API_KEY
```

---

## Individual Skill Scripts

Each skill also has its own standalone script for targeted checks:

```bash
# Validate sitemap
python .maintenance/skills/sitemap-validation/scripts/validate_sitemap.py https://yoursite.com/sitemap.xml

# Check indexing blockers on a page
python .maintenance/skills/page-indexing-health/scripts/check_blockers.py https://yoursite.com/page

# Verify SSR on a page
python .maintenance/skills/ssr-verification/scripts/verify_ssr.py https://yoursite.com/page

# Audit Schema.org and Technical SEO
python .maintenance/skills/schema-seo-aeo/scripts/audit_seo.py https://yoursite.com/page

# Run PageSpeed audit
python .maintenance/skills/pagespeed-95/scripts/audit_pagespeed.py https://yoursite.com/page YOUR_PSI_API_KEY
```

---

## Installing Skills into Manus

To use these skills within a Manus project session, copy the `skills/` directory contents into your Manus skills folder:

```bash
cp -r .maintenance/skills/* ~/skills/
```

The following skills will then be available to Manus automatically:
- `ssr-verification`
- `schema-seo-aeo`
- `page-indexing-health`
- `sitemap-validation`
- `pagespeed-95`
- `maintenance-orchestrator`

---

## API Keys & Credentials

### PageSpeed Insights API Key
- **Required for:** Batch auditing multiple pages without rate limiting.
- **How to get:** [Google Cloud Console](https://console.cloud.google.com/) > APIs & Services > Enable "PageSpeed Insights API" > Create Credentials > API Key.
- **Cost:** Free up to 25,000 requests/day.

### DataForSEO API
- **Required for:** Automated indexing checks, keyword data, and advanced SERP analysis.
- **How to get:** [DataForSEO.com](https://dataforseo.com/) > Register > API Credentials.
- **Usage:** See `docs/dataforseo-integration.md` for full integration guide.

### Google Search Console API
- **Required for:** Querying real index status and coverage reports programmatically.
- **How to get:** Google Cloud Console > Enable "Google Search Console API" > Create OAuth2 credentials.

---

## Maintenance Schedule

For production sites, run the full audit on the following schedule:

| Check | Frequency |
|-------|-----------|
| Sitemap Validation | After every deployment |
| Page Indexing Health | Weekly |
| SSR Verification | After every deployment |
| Schema.org / AEO Audit | Monthly or after content changes |
| PageSpeed 95+ Audit | After every deployment |

---

## Repository Structure

```
site-maintenance-kit/
├── README.md
├── skills/
│   ├── ssr-verification/
│   │   ├── SKILL.md
│   │   └── scripts/verify_ssr.py
│   ├── schema-seo-aeo/
│   │   ├── SKILL.md
│   │   └── scripts/audit_seo.py
│   ├── page-indexing-health/
│   │   ├── SKILL.md
│   │   └── scripts/check_blockers.py
│   ├── sitemap-validation/
│   │   ├── SKILL.md
│   │   └── scripts/validate_sitemap.py
│   ├── pagespeed-95/
│   │   ├── SKILL.md
│   │   └── scripts/audit_pagespeed.py
│   └── maintenance-orchestrator/
│       ├── SKILL.md
│       └── scripts/run_full_audit.py
├── docs/
│   ├── dataforseo-integration.md
│   └── google-apis-setup.md
└── templates/
    └── maintenance-checklist.md
```
