import requests

def get_hk_product_info(barcode="4891028031219"): # Barcode for a common HK Vitasoy
    """
    Fetches raw product data from Open Food Facts API.
    This fulfills the 'API as a back end' requirement.
    """
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == 1:
                product = data["product"]
                # Extracting raw data to be "transformed" later
                return {
                    "name": product.get("product_name", "Unknown Product"),
                    "brands": product.get("brands", "Unknown Brand"),
                    "nutrients": product.get("nutriments", {}),
                    "labels": product.get("labels", "No labels")
                }
        return {"error": "Product not found"}
    except Exception as e:
        return {"error": str(e)}

def transform_api_output(raw_data):
    """
    This fulfills the requirement: 'must not be provided verbatim... transform or rephrase'.
    """
    if "error" in raw_data:
        return "I couldn't find that item in the kitchen. Ask me about another HK snack!"
    
    name = raw_data['name']
    sugar = raw_data['nutrients'].get('sugars_100g', 'some')
    
    # This string goes to the LLM 
    transformation_prompt = (
        f"Product: {name}. It has {sugar}g of sugar per 100g. "
        "Explain this to the customer like a grumpy but caring Hong Kong Cafe uncle. "
        "Warn them if it's too sweet!"
    )
    return transformation_prompt