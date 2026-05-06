import sys
import requests
from bs4 import BeautifulSoup
import json

def audit_url(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        html = response.text
        soup = BeautifulSoup(html, 'html.parser')
        
        print(f"\nAuditing SEO for: {url}")
        
        # Check Title
        title = soup.find('title')
        if title and title.text.strip():
            print(f"✅ Title: {title.text.strip()}")
        else:
            print("❌ Title missing")
            
        # Check Meta Description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc and meta_desc.get('content', '').strip():
            print(f"✅ Meta Description: {meta_desc.get('content').strip()[:50]}...")
        else:
            print("❌ Meta description missing")
            
        # Check Canonical
        canonical = soup.find('link', rel='canonical')
        if canonical and canonical.get('href'):
            print(f"✅ Canonical: {canonical.get('href')}")
        else:
            print("❌ Canonical missing")
            
        # Check Robots Meta
        robots = soup.find('meta', attrs={'name': 'robots'})
        if robots and robots.get('content'):
            print(f"✅ Robots Meta: {robots.get('content')}")
        else:
            print("⚠️ Robots Meta missing (defaults to index, follow)")
            
        # Check Schema.org JSON-LD
        schemas = soup.find_all('script', type='application/ld+json')
        if schemas:
            print(f"✅ Schema.org JSON-LD found ({len(schemas)} blocks)")
            for i, schema in enumerate(schemas):
                try:
                    data = json.loads(schema.string)
                    schema_type = data.get('@type', 'Unknown')
                    if isinstance(schema_type, list):
                        schema_type = ', '.join(schema_type)
                    print(f"  - Block {i+1}: @type = {schema_type}")
                except json.JSONDecodeError:
                    print(f"  - Block {i+1}: ❌ Invalid JSON")
        else:
            print("❌ Schema.org JSON-LD missing")
            
    except Exception as e:
        print(f"❌ Error fetching {url}: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python audit_seo.py <url>")
        sys.exit(1)
        
    target = sys.argv[1]
    audit_url(target)

if __name__ == "__main__":
    main()
