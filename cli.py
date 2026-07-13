import requests

BASE = "http://127.0.0.1:5000"


def view_inventory():
    response = requests.get(f"{BASE}/inventory")

    if response.status_code == 200:
        print("\nInventory:")
        for item in response.json():
            print(item)
    else:
        print("Error retrieving inventory.")


def add_product():

    barcode = input("Barcode: ")
    name = input("Product Name: ")
    brand = input("Brand: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))
    ingredients = input("Ingredients: ")

    data = {
        "barcode": barcode,
        "product_name": name,
        "brand": brand,
        "price": price,
        "stock": stock,
        "ingredients": ingredients
    }

    response = requests.post(f"{BASE}/inventory", json=data)

    if response.status_code == 201:
        print("Product added successfully.")
    else:
        print("Failed to add product.")
        print(response.json())


def update_stock():

    item = input("Item ID: ")

    stock = int(input("New Stock: "))

    response = requests.patch(
        f"{BASE}/inventory/{item}",
        json={"stock": stock}
    )

    if response.status_code == 200:
        print("Stock updated successfully.")
    else:
        print(response.json())


def delete_product():

    item = input("Item ID: ")

    response = requests.delete(f"{BASE}/inventory/{item}")

    if response.status_code == 200:
        print("Product deleted successfully.")
    else:
        print(response.json())


def search_api():

    barcode = input("Barcode: ")

    response = requests.get(f"{BASE}/search/{barcode}")

    if response.status_code == 200:
        print(response.json())
    else:
        print("Product not found.")


def main():

    while True:

        print("""
===============================
Inventory Management System
===============================

1. View Inventory
2. Add Product
3. Update Stock
4. Delete Product
5. Search OpenFoodFacts
6. Exit
""")

        choice = input("Choice: ")

        if choice == "1":
            view_inventory()

        elif choice == "2":
            add_product()

        elif choice == "3":
            update_stock()

        elif choice == "4":
            delete_product()

        elif choice == "5":
            search_api()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()