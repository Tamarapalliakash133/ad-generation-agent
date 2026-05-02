from agents.collector import collect_ads_data
from agents.insights import extract_ad_insights
from agents.writer import build_ad_script
from agents.renderer import render_video_ad
from services.product_service import load_product_profile

def start_pipeline():
    print("Step 1: Collecting ads.")
    ads = collect_ads_data()

    print("Step 2: Analyzing ads.")
    insights = extract_ad_insights()

    print("Step 3: Loading product info.")
    product_data = load_product_profile()

    print("Step 4: Generating script.")
    script = build_ad_script(insights, product_data)

    print("Step 5: Creating video.")
    output = render_video_ad(script)

    print("\nPipeline completed:", output)


if __name__ == "__main__":
    start_pipeline()