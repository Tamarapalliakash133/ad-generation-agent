def build_ad_script(insights, product_info):
    intro = f"Introducing {product_info['name']}.\n"
    
    hook = f"Are you tired of {product_info['core_problems'][0]}?\n"

    feature_lines = ""
    for feat in product_info["features"]:
        feature_lines += f"- {feat}\n"

    closing = f"\n{product_info['promise']}.\nStart today."

    script = intro + hook + feature_lines + closing

    return script