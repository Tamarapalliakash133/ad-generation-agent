import json

def extract_ad_insights():
    with open("storage/ads_output.json") as f:
        ads = json.load(f)

    discovered_patterns = []

    for ad in ads:
        text_blob = ad.get("text", "").lower()

        problem = "unknown"
        if "loss" in text_blob:
            problem = "losing money"
        elif "risk" in text_blob:
            problem = "high risk trading"

        angle = "generic"
        if "ai" in text_blob:
            angle = "ai-driven trading"
        elif "automation" in text_blob:
            angle = "automated trading"

        discovered_patterns.append({
            "problem": problem,
            "angle": angle
        })

    return discovered_patterns