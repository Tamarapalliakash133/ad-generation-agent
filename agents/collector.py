import json
from services.apify_service import fetch_recent_ads

def collect_ads_data():
    ads = fetch_recent_ads()

    with open("storage/ads_output.json", "w") as f:
        json.dump(ads, f, indent=2)

    return ads