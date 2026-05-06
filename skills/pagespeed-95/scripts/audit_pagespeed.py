import sys
import requests
import json
import time

def audit_pagespeed(url, api_key=None):
    print(f"\nRunning PageSpeed Insights Audit for: {url}")
    print("This may take 10-20 seconds...")
    
    api_url = f"https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&strategy=mobile"
    if api_key:
        api_url += f"&key={api_key}"
        
    try:
        response = requests.get(api_url, timeout=60)
        
        if response.status_code == 429:
            print("❌ Rate limit exceeded. Please provide an API key or wait.")
            return
            
        response.raise_for_status()
        data = response.json()
        
        lighthouse = data.get('lighthouseResult', {})
        categories = lighthouse.get('categories', {})
        performance = categories.get('performance', {}).get('score', 0) * 100
        
        audits = lighthouse.get('audits', {})
        lcp = audits.get('largest-contentful-paint', {}).get('displayValue', 'N/A')
        cls = audits.get('cumulative-layout-shift', {}).get('displayValue', 'N/A')
        tbt = audits.get('total-blocking-time', {}).get('displayValue', 'N/A')
        
        print(f"\n📊 Performance Score: {performance:.0f}/100")
        if performance >= 95:
            print("✅ PASS: Score is 95 or higher.")
        else:
            print("❌ FAIL: Score is below 95.")
            
        print(f"\nCore Web Vitals (Lab Data - Mobile):")
        print(f"- LCP (Largest Contentful Paint): {lcp}")
        print(f"- CLS (Cumulative Layout Shift): {cls}")
        print(f"- TBT (Total Blocking Time): {tbt}")
        
        print("\nTop Opportunities for Improvement:")
        opportunities = []
        for audit_id, audit in audits.items():
            if audit.get('details', {}).get('type') == 'opportunity' and audit.get('score', 1) < 0.9:
                savings = audit.get('details', {}).get('overallSavingsMs', 0)
                if savings > 0:
                    opportunities.append((audit.get('title'), savings))
                    
        opportunities.sort(key=lambda x: x[1], reverse=True)
        for title, savings in opportunities[:3]:
            print(f"- {title} (Estimated Savings: {savings}ms)")
            
        if not opportunities:
            print("- No major opportunities found.")
            
    except Exception as e:
        print(f"❌ Error running PageSpeed Insights: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python audit_pagespeed.py <url> [api_key]")
        sys.exit(1)
        
    target = sys.argv[1]
    api_key = sys.argv[2] if len(sys.argv) > 2 else None
    
    audit_pagespeed(target, api_key)

if __name__ == "__main__":
    main()
