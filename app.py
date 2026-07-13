from flask import Flask, jsonify, request

from inventory import inventory
from openfoodfacts import get_product

app = Flask(__name__)



@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Inventory Management API is running"
    })



@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)



@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):

    item = next((item for item in inventory if item["id"] == item_id), None)

    if item:
        return jsonify(item)

    return jsonify({"error": "Item not found"}), 404



@app.route("/inventory", methods=["POST"])
def add_item():

    data = request.get_json()

    required_fields = [
        "barcode",
        "product_name",
        "brand",
        "price",
        "stock",
        "ingredients"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    new_item = {
        "id": len(inventory) + 1,
        "barcode": data["barcode"],
        "product_name": data["product_name"],
        "brand": data["brand"],
        "price": data["price"],
        "stock": data["stock"],
        "ingredients": data["ingredients"]
    }

    inventory.append(new_item)

    return jsonify(new_item), 201



@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):

    item = next((item for item in inventory if item["id"] == item_id), None)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()

    for key, value in data.items():
        if key in item:
            item[key] = value

    return jsonify(item)



@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):

    item = next((item for item in inventory if item["id"] == item_id), None)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    inventory.remove(item)

    return jsonify({
        "message": "Item deleted successfully"
    })



@app.route("/search/<barcode>", methods=["GET"])
def search_product(barcode):

    product = get_product(barcode)

    if product:
        return jsonify(product)

    return jsonify({"error": "Product not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)