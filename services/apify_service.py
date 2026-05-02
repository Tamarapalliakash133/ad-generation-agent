import os
from apify_client import ApifyClient
from dotenv import load_dotenv

load_dotenv()

def fetch_recent_ads():
    token = os.getenv("APIFY_API_TOKEN")
    client = ApifyClient(token)

    run_input = {
        "startUrls": [
            {"url": "https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&q=trading"}
        ],
        "maxItems": 15
    }

    run = client.actor("apify/facebook-ads-scraper").call(run_input=run_input)

    ads_data = []

    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        ads_data.append({
            "text": item.get("adText", ""),
            "headline": item.get("headline", ""),
            "cta": item.get("callToAction", "")
        })

    return ads_data