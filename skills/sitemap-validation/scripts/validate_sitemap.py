import sys
import requests
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

def validate_sitemap(sitemap_url):
    try:
        print(f"\nFetching sitemap: {sitemap_url}")
        response = requests.get(sitemap_url, timeout=15)
        response.raise_for_status()
        
        try:
            root = ET.fromstring(response.content)
        except ET.ParseError as e:
            print(f"❌ Invalid XML: {e}")
            return
            
        # Handle both sitemap index and regular sitemap
        namespaces = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        
        if root.tag.endswith('sitemapindex'):
            sitemaps = root.findall('.//sm:loc', namespaces)
            print(f"✅ Valid Sitemap Index found with {len(sitemaps)} child sitemaps.")
            for sm in sitemaps[:5]:
                print(f"  - {sm.text}")
            if len(sitemaps) > 5:
                print(f"  ... and {len(sitemaps) - 5} more.")
            return
            
        urls = root.findall('.//sm:loc', namespaces)
        print(f"✅ Valid XML Sitemap found with {len(urls)} URLs.")
        
        if len(urls) > 50000:
            print("❌ Sitemap exceeds 50,000 URL limit.")
            
        print("\nValidating URL health (checking first 20 URLs)...")
        
        healthy = 0
        errors = 0
        
        for i, url_elem in enumerate(urls[:20]):
            url = url_elem.text
            try:
                # Use HEAD request for speed
                r = requests.head(url, timeout=5, allow_redirects=False)
                if r.status_code == 200:
                    print(f"✅ 200 OK: {url}")
                    healthy += 1
                elif r.status_code in [301, 302, 307, 308]:
                    print(f"❌ {r.status_code} Redirect: {url} -> {r.headers.get('Location')}")
                    errors += 1
                else:
                    print(f"❌ {r.status_code} Error: {url}")
                    errors += 1
            except Exception as e:
                print(f"❌ Request failed for {url}: {e}")
                errors += 1
                
        print(f"\nSummary for first 20 URLs: {healthy} Healthy, {errors} Errors/Redirects")
        if errors > 0:
            print("⚠️ Warning: Sitemap contains unclean URLs. This wastes crawl budget.")
            
    except Exception as e:
        print(f"❌ Error fetching sitemap: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python validate_sitemap.py <sitemap_url>")
        sys.exit(1)
        
    target = sys.argv[1]
    validate_sitemap(target)

if __name__ == "__main__":
    main()
