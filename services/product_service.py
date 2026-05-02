import json

def load_product_profile():
    with open("storage/product_info.json") as file:
        return json.load(file)