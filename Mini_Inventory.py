import json
import os

FILE_NAME = "inventory.json"


# Load inventory data
def load_inventory():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save inventory data
def save_inventory(inventory):
    with open(FILE_NAME, "w") as file:
        json.dump(inventory, file, indent=4)


# Add product
def add_product(inventory):
    product_id = input("Enter Product ID: ")

    for product in inventory:
        if product["id"] == product_id:
            print("Product ID already exists!")
            return

    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    inventory.append({
        "id": product_id,
        "name": name,
        "quantity": quantity,
        "price": price
    })

    save_inventory(inventory)
    print("Product added successfully!")


# View all products
def view_products(inventory):
    if not inventory:
        print("No products available.")
        return

    print("\n--- Product List ---")
    for product in inventory:
        print(
            f"ID: {product['id']}, "
            f"Name: {product['name']}, "
            f"Quantity: {product['quantity']}, "
            f"Price: ₹{product['price']}"
        )


# Search product
def search_product(inventory):
    product_id = input("Enter Product ID to search: ")

    for product in inventory:
        if product["id"] == product_id:
            print("\nProduct Found:")
            print(product)
            return

    print("Product not found!")


# Update product
def update_product(inventory):
    product_id = input("Enter Product ID to update: ")

    for product in inventory:
        if product["id"] == product_id:
            product["name"] = input("Enter New Name: ")
            product["quantity"] = int(input("Enter New Quantity: "))
            product["price"] = float(input("Enter New Price: "))

            save_inventory(inventory)
            print("Product updated successfully!")
            return

    print("Product not found!")


# Delete product
def delete_product(inventory):
    product_id = input("Enter Product ID to delete: ")

    for product in inventory:
        if product["id"] == product_id:
            inventory.remove(product)
            save_inventory(inventory)
            print("Product deleted successfully!")
            return

    print("Product not found!")


# Main menu
def main():
    inventory = load_inventory()

    while True:
        print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product(inventory)

        elif choice == "2":
            view_products(inventory)

        elif choice == "3":
            search_product(inventory)

        elif choice == "4":
            update_product(inventory)

        elif choice == "5":
            delete_product(inventory)

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()