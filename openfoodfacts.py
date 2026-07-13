import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product/{}.json"


def get_product(barcode):
    """
    Fetch product details from the OpenFoodFacts API using a barcode.
    Returns a dictionary if the product exists, otherwise None.
    """

    try:
        url = BASE_URL.format(barcode)
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("status") == 1:
            product = data.get("product", {})

            return {
                "barcode": barcode,
                "product_name": product.get("product_name", "Unknown Product"),
                "brand": product.get("brands", "Unknown Brand"),
                "ingredients": product.get("ingredients_text", "No ingredients available")
            }

        return None

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to OpenFoodFacts: {e}")
        return None