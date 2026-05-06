import sys
import requests
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET

def verify_url(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        html = response.text
        soup = BeautifulSoup(html, 'html.parser')
        
        print(f"\nVerifying: {url}")
        
        # Check Title
        title = soup.find('title')
        if title and title.text.strip():
            print("✅ Title found")
        else:
            print("❌ Title missing")
            
        # Check Meta Description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc and meta_desc.get('content', '').strip():
            print("✅ Meta description found")
        else:
            print("❌ Meta description missing")
            
        # Check H1
        h1 = soup.find('h1')
        if h1 and h1.text.strip():
            print("✅ H1 found")
        else:
            print("❌ H1 missing")
            
        # Check Schema.org JSON-LD
        schemas = soup.find_all('script', type='application/ld+json')
        if schemas:
            print(f"✅ Schema.org JSON-LD found ({len(schemas)} blocks)")
        else:
            print("❌ Schema.org JSON-LD missing")
            
    except Exception as e:
        print(f"❌ Error fetching {url}: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python verify_ssr.py <url_or_sitemap>")
        sys.exit(1)
        
    target = sys.argv[1]
    
    if target.endswith('.xml'):
        try:
            response = requests.get(target, timeout=10)
            response.raise_for_status()
            root = ET.fromstring(response.content)
            urls = [elem.text for elem in root.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
            print(f"Found {len(urls)} URLs in sitemap.")
            for url in urls[:10]: # Limit to 10 for quick check
                verify_url(url)
        except Exception as e:
            print(f"Error parsing sitemap: {e}")
    else:
        verify_url(target)

if __name__ == "__main__":
    main()
