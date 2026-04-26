import json
import os
from datetime import datetime

DATA_FILE = "products.json"


# --------------------------
# Data Handling
# --------------------------

def load_data():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(products):
    with open(DATA_FILE, "w") as f:
        json.dump(products, f, indent=4)


# --------------------------
# Product Model
# --------------------------

def create_product(name, quantity, expiration_date):
    return {
        "id": int(datetime.now().timestamp()),
        "name": name.strip().lower(),
        "quantity": quantity,
        "expiration_date": expiration_date
    }


# --------------------------
# Core Functions
# --------------------------

def add_product(products):
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    expiration_date = input("Enter expiration date (DD-MM-YYYY): ")

    try:
        date_obj = datetime.strptime(expiration_date, "%d-%m-%Y")
        expiration_date = date_obj.strftime("%d-%m-%Y")  # keep same format
    except ValueError:
        print(" Invalid date format! Use DD-MM-YYYY.\n")
        return

    product = create_product(name, quantity, expiration_date)
    products.append(product)

    save_data(products)
    print(" Product added!\n")


def view_products(products):
    if not products:
        print("No products found.\n")
        return

    print("\n--- Product List ---")
    for i, p in enumerate(products, start=1):
        print(f"{i}. {p['name']} ({p['quantity']}) - {p['expiration_date']}")
    print()

def delete_product(products):
    if not products:
        print("No products to delete.\n")
        return products

    print("\n--- Select product to delete ---")
    for i, p in enumerate(products, start=1):
        print(f"{i}. {p['name']} ({p['quantity']}) - {p['expiration_date']}")

    try:
        choice = int(input("Enter number: "))

        if choice < 1 or choice > len(products):
            print(" Invalid choice.\n")
            return products

        removed = products.pop(choice - 1)
        save_data(products)

        print(f" Deleted: {removed['name']}\n")

    except ValueError:
        print(" Please enter a valid number.\n")

    return products


# --------------------------
# Main Menu
# --------------------------

def main():
    products = load_data()

    while True:
        print("==== SaveBite ====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Delete Product")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_product(products)
        elif choice == "2":
            view_products(products)
        elif choice == "3":
            products = delete_product(products)
        elif choice == "4":
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()