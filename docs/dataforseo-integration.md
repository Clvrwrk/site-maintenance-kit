# DataForSEO API Integration Guide

This document covers how to use the DataForSEO API within the site maintenance workflow. DataForSEO provides programmatic access to SERP data, on-page audits, PageSpeed metrics, and AI Optimization data.

---

## Authentication

DataForSEO uses HTTP Basic Authentication. All API calls require your login and password.

```python
import requests
import base64

login = "YOUR_DATAFORSEO_LOGIN"
password = "YOUR_DATAFORSEO_PASSWORD"
credentials = base64.b64encode(f"{login}:{password}".encode()).decode()
headers = {"Authorization": f"Basic {credentials}", "Content-Type": "application/json"}
```

---

## 1. Indexing Check (SERP API)

To check if a specific page is indexed by Google or Bing, use the `site:` operator via the SERP API.

```python
import requests, json, base64

def check_indexed(url, login, password, engine="google"):
    creds = base64.b64encode(f"{login}:{password}".encode()).decode()
    headers = {"Authorization": f"Basic {creds}", "Content-Type": "application/json"}
    
    endpoint = f"https://api.dataforseo.com/v3/serp/{engine}/organic/live/advanced"
    payload = [{"keyword": f"site:{url}", "location_code": 2840, "language_code": "en"}]
    
    response = requests.post(endpoint, headers=headers, json=payload)
    data = response.json()
    
    items = data.get("tasks", [{}])[0].get("result", [{}])[0].get("items", [])
    if items:
        print(f"✅ Page is indexed: {url}")
    else:
        print(f"❌ Page is NOT indexed: {url}")
```

**Note:** Queries using the `site:` operator cost 5x the standard rate due to search engine restrictions.

---

## 2. On-Page Audit (On-Page API)

The On-Page API crawls your site and returns detailed on-page metrics including status codes, meta tags, schema, page speed, and more.

```python
def start_onpage_audit(target_url, login, password):
    creds = base64.b64encode(f"{login}:{password}".encode()).decode()
    headers = {"Authorization": f"Basic {creds}", "Content-Type": "application/json"}
    
    # Step 1: Create a task
    endpoint = "https://api.dataforseo.com/v3/on_page/task_post"
    payload = [{"target": target_url, "max_crawl_pages": 100}]
    response = requests.post(endpoint, headers=headers, json=payload)
    task_id = response.json()["tasks"][0]["id"]
    print(f"Task created: {task_id}")
    return task_id
```

---

## 3. AI Optimization API (LLM Mentions)

DataForSEO's AI Optimization API tracks brand mentions in LLM responses (ChatGPT, Gemini, Perplexity). This is the primary tool for measuring AEO effectiveness.

```python
def check_llm_mentions(domain, login, password):
    creds = base64.b64encode(f"{login}:{password}".encode()).decode()
    headers = {"Authorization": f"Basic {creds}", "Content-Type": "application/json"}
    
    endpoint = "https://api.dataforseo.com/v3/ai_optimization/llm_mentions/search/live"
    payload = [{"target": domain, "location_code": 2840, "language_code": "en"}]
    
    response = requests.post(endpoint, headers=headers, json=payload)
    return response.json()
```

---

## References

- [DataForSEO API v3 Documentation](https://docs.dataforseo.com/v3/)
- [SERP API: Check if a page is indexed](https://dataforseo.com/help-center/check-if-a-page-is-indexed)
- [On-Page API Overview](https://dataforseo.com/apis/on-page-api)
- [AI Optimization API](https://docs.dataforseo.com/v3/) (see "AI Optimization API" section)
