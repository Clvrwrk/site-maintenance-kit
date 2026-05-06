import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def check_blockers(url):
    try:
        print(f"\nChecking indexing blockers for: {url}")
        
        # 1. Check HTTP Status
        response = requests.get(url, timeout=10)
        print(f"HTTP Status: {response.status_code}")
        if response.status_code != 200:
            print("❌ Page does not return 200 OK. It will not be indexed.")
            return
            
        # 2. Check X-Robots-Tag Header
        x_robots = response.headers.get('X-Robots-Tag', '').lower()
        if 'noindex' in x_robots:
            print(f"❌ Blocked by HTTP Header: X-Robots-Tag: {x_robots}")
        else:
            print("✅ No X-Robots-Tag blocking indexing.")
            
        html = response.text
        soup = BeautifulSoup(html, 'html.parser')
        
        # 3. Check Meta Robots
        robots_meta = soup.find('meta', attrs={'name': 'robots'})
        if robots_meta:
            content = robots_meta.get('content', '').lower()
            if 'noindex' in content:
                print(f"❌ Blocked by Meta Tag: <meta name=\"robots\" content=\"{content}\">")
            else:
                print(f"✅ Meta Robots allows indexing: {content}")
        else:
            print("✅ No Meta Robots tag found (defaults to index).")
            
        # 4. Check Canonical
        canonical = soup.find('link', rel='canonical')
        if canonical:
            href = canonical.get('href', '')
            if href.strip('/') != url.strip('/'):
                print(f"⚠️ Canonical points to a different URL: {href}")
                print("   This page will likely not be indexed in favor of the canonical URL.")
            else:
                print("✅ Canonical is self-referencing.")
        else:
            print("⚠️ No canonical tag found.")
            
        # 5. Check robots.txt (Basic check)
        parsed_url = urlparse(url)
        robots_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"
        try:
            r_resp = requests.get(robots_url, timeout=5)
            if r_resp.status_code == 200:
                print(f"ℹ️ robots.txt found at {robots_url}. Please verify manually if {parsed_url.path} is disallowed.")
        except:
            pass
            
    except Exception as e:
        print(f"❌ Error checking {url}: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python check_blockers.py <url>")
        sys.exit(1)
        
    target = sys.argv[1]
    check_blockers(target)

if __name__ == "__main__":
    main()
