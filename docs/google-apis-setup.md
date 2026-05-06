# Google APIs Setup Guide

This document explains how to obtain and configure the Google API credentials needed by the site maintenance kit.

---

## 1. PageSpeed Insights API Key

The PageSpeed Insights API is free and allows up to 25,000 requests per day. Without a key, requests are rate-limited to approximately 1 per minute.

**Steps:**
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project or select an existing one.
3. Navigate to **APIs & Services** > **Library**.
4. Search for "PageSpeed Insights API" and click **Enable**.
5. Navigate to **APIs & Services** > **Credentials**.
6. Click **Create Credentials** > **API Key**.
7. Copy the key and store it securely.

**Usage in scripts:**
```bash
python audit_pagespeed.py https://yoursite.com YOUR_API_KEY
```

---

## 2. Google Search Console API

The Search Console API allows programmatic access to indexing status, coverage reports, and sitemap data.

**Steps:**
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Enable the **Google Search Console API**.
3. Create **OAuth 2.0 Client ID** credentials (Desktop App type).
4. Download the `credentials.json` file.
5. On first run, authenticate via browser to generate `token.json`.

**Python SDK:**
```bash
pip install google-auth google-auth-oauthlib google-api-python-client
```

**Example: List indexed pages:**
```python
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

creds = Credentials.from_authorized_user_file('token.json')
service = build('searchconsole', 'v1', credentials=creds)

response = service.searchanalytics().query(
    siteUrl='https://yoursite.com/',
    body={'startDate': '2025-01-01', 'endDate': '2025-12-31', 'dimensions': ['page']}
).execute()
```

---

## 3. Google Indexing API (Rapid Indexing)

The Indexing API allows you to notify Google immediately when a page is published or updated, bypassing the standard crawl queue.

**Note:** This API is officially only supported for `JobPosting` and `BroadcastEvent` schema types. However, it can be used to request expedited crawling for any page.

**Steps:**
1. Enable the **Indexing API** in Google Cloud Console.
2. Create a **Service Account** with the role "Owner".
3. Download the service account JSON key.
4. Add the service account email as a property owner in Google Search Console.

**Example: Request indexing:**
```python
from googleapiclient.discovery import build
from google.oauth2 import service_account

SCOPES = ["https://www.googleapis.com/auth/indexing"]
credentials = service_account.Credentials.from_service_account_file(
    "service_account.json", scopes=SCOPES
)
service = build('indexing', 'v3', credentials=credentials)

response = service.urlNotifications().publish(
    body={"url": "https://yoursite.com/new-page", "type": "URL_UPDATED"}
).execute()
print(response)
```

---

## References

- [PageSpeed Insights API Docs](https://developers.google.com/speed/docs/insights/v5/about)
- [Search Console API Docs](https://developers.google.com/webmaster-tools/v1/api_reference_index)
- [Google Indexing API Docs](https://developers.google.com/search/apis/indexing-api/v3/quickstart)
