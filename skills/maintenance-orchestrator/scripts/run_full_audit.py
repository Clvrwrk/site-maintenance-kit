#!/usr/bin/env python3
"""
Global Site Maintenance Audit
Runs all checks: Sitemap, Indexing, SSR, Schema/SEO, PageSpeed
Usage: python run_full_audit.py <url> [pagespeed_api_key]
"""

import sys
import os
import requests
from bs4 import BeautifulSoup
import json
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

def separator(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print('='*60)

def check_sitemap(base_url):
    separator("PHASE 1: SITEMAP VALIDATION")
    sitemap_url = base_url.rstrip('/') + '/sitemap.xml'
    try:
        r = requests.get(sitemap_url, timeout=10)
        if r.status_code == 200:
            root = ET.fromstring(r.content)
            ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
            urls = root.findall('.//sm:loc', ns)
            print(f"✅ Sitemap found at {sitemap_url}")
            print(f"   Contains {len(urls)} URLs.")
        else:
            print(f"❌ Sitemap not found at {sitemap_url} (HTTP {r.status_code})")
    except Exception as e:
        print(f"❌ Error checking sitemap: {e}")

def check_indexing_blockers(url):
    separator("PHASE 2: PAGE INDEXING HEALTH CHECK")
    try:
        r = requests.get(url, timeout=10)
        print(f"HTTP Status: {r.status_code}")
        if r.status_code != 200:
            print("❌ Page does not return 200 OK.")
            return
        x_robots = r.headers.get('X-Robots-Tag', '').lower()
        if 'noindex' in x_robots:
            print(f"❌ Blocked by X-Robots-Tag: {x_robots}")
        else:
            print("✅ No X-Robots-Tag blocking.")
        soup = BeautifulSoup(r.text, 'html.parser')
        robots_meta = soup.find('meta', attrs={'name': 'robots'})
        if robots_meta:
            content = robots_meta.get('content', '').lower()
            if 'noindex' in content:
                print(f"❌ Blocked by Meta Robots: {content}")
            else:
                print(f"✅ Meta Robots allows indexing: {content}")
        else:
            print("✅ No Meta Robots tag (defaults to index).")
        canonical = soup.find('link', rel='canonical')
        if canonical:
            href = canonical.get('href', '')
            if href.strip('/') == url.strip('/'):
                print("✅ Canonical is self-referencing.")
            else:
                print(f"⚠️ Canonical points elsewhere: {href}")
        else:
            print("⚠️ No canonical tag found.")
    except Exception as e:
        print(f"❌ Error: {e}")

def check_ssr(url):
    separator("PHASE 3: SSR VERIFICATION")
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, 'html.parser')
        title = soup.find('title')
        print(f"{'✅' if title and title.text.strip() else '❌'} Title: {'Found' if title and title.text.strip() else 'Missing'}")
        h1 = soup.find('h1')
        print(f"{'✅' if h1 and h1.text.strip() else '❌'} H1: {'Found' if h1 and h1.text.strip() else 'Missing'}")
        schemas = soup.find_all('script', type='application/ld+json')
        print(f"{'✅' if schemas else '❌'} Schema JSON-LD: {len(schemas)} blocks found")
    except Exception as e:
        print(f"❌ Error: {e}")

def check_seo(url):
    separator("PHASE 4: SCHEMA.ORG, TECHNICAL SEO & AEO")
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, 'html.parser')
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        print(f"{'✅' if meta_desc and meta_desc.get('content') else '❌'} Meta Description: {'Found' if meta_desc and meta_desc.get('content') else 'Missing'}")
        schemas = soup.find_all('script', type='application/ld+json')
        if schemas:
            print(f"✅ Schema.org JSON-LD: {len(schemas)} blocks")
            for i, s in enumerate(schemas):
                try:
                    d = json.loads(s.string)
                    t = d.get('@type', 'Unknown')
                    print(f"   - Block {i+1}: @type = {t}")
                except:
                    print(f"   - Block {i+1}: ❌ Invalid JSON")
        else:
            print("❌ No Schema.org JSON-LD found.")
    except Exception as e:
        print(f"❌ Error: {e}")

def check_pagespeed(url, api_key=None):
    separator("PHASE 5: PAGESPEED 95+ AUDIT")
    api_url = f"https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&strategy=mobile"
    if api_key:
        api_url += f"&key={api_key}"
    try:
        print("Running Lighthouse (mobile)... this takes ~15 seconds.")
        r = requests.get(api_url, timeout=60)
        if r.status_code == 429:
            print("⚠️ Rate limited. Provide a PageSpeed API key for higher limits.")
            return
        r.raise_for_status()
        data = r.json()
        lh = data.get('lighthouseResult', {})
        score = lh.get('categories', {}).get('performance', {}).get('score', 0) * 100
        audits = lh.get('audits', {})
        lcp = audits.get('largest-contentful-paint', {}).get('displayValue', 'N/A')
        cls = audits.get('cumulative-layout-shift', {}).get('displayValue', 'N/A')
        tbt = audits.get('total-blocking-time', {}).get('displayValue', 'N/A')
        print(f"{'✅' if score >= 95 else '❌'} Performance Score: {score:.0f}/100 (Target: 95+)")
        print(f"   LCP: {lcp}  |  CLS: {cls}  |  TBT: {tbt}")
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_full_audit.py <url> [pagespeed_api_key]")
        sys.exit(1)
    url = sys.argv[1]
    api_key = sys.argv[2] if len(sys.argv) > 2 else None
    parsed = urlparse(url)
    base_url = f"{parsed.scheme}://{parsed.netloc}"
    
    print(f"\n{'#'*60}")
    print(f"  GLOBAL SITE MAINTENANCE AUDIT")
    print(f"  Target: {url}")
    print(f"{'#'*60}")
    
    check_sitemap(base_url)
    check_indexing_blockers(url)
    check_ssr(url)
    check_seo(url)
    check_pagespeed(url, api_key)
    
    print(f"\n{'='*60}")
    print("  AUDIT COMPLETE")
    print('='*60)

if __name__ == "__main__":
    main()
