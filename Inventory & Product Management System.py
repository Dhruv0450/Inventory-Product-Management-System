
# Day 06 - Inventory & Product Management System

print("=" * 50)
print("       INVENTORY MANAGEMENT SYSTEM")
print("=" * 50)

# Dictionary to store product information
inventory = {}

# Set to store unique product categories
categories = set()


# Function to add a product
def add_product():

    product_id = input("Enter product ID: ").strip()

    if not product_id:
        print("Product ID cannot be empty!")
        return

    if product_id in inventory:
        print("Product ID already exists!")
        return

    name = input("Enter product name: ").strip()
    category = input("Enter product category: ").strip()

    if not name or not category:
        print("Name and category cannot be empty!")
        return

    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter stock quantity: "))

        if price < 0 or quantity < 0:
            print("Price and quantity cannot be negative!")
            return

    except ValueError:
        print("Invalid input! Enter valid numbers.")
        return

    # Creating product dictionary
    product = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity
    }

    inventory[product_id] = product

    # Set automatically stores unique categories
    categories.add(category)

    print("Product added successfully!")


# Function to display all products
def view_products():

    if not inventory:
        print("Inventory is empty!")
        return

    print("\n" + "=" * 70)
    print("                     PRODUCT INVENTORY")
    print("=" * 70)

    for product_id, product in inventory.items():

        print(f"\nProduct ID : {product_id}")
        print(f"Name       : {product['name']}")
        print(f"Category   : {product['category']}")
        print(f"Price      : Rs. {product['price']:.2f}")
        print(f"Quantity   : {product['quantity']}")

    print("=" * 70)


# Function to search a product
def search_product():

    product_id = input("Enter product ID to search: ").strip()

    product = inventory.get(product_id)

    if product is None:
        print("Product not found!")
        return

    print("\nProduct Found!")

    for key, value in product.items():
        print(f"{key.capitalize()} : {value}")


# Function to update product
def update_product():

    product_id = input("Enter product ID: ").strip()

    product = inventory.get(product_id)

    if product is None:
        print("Product not found!")
        return

    print("\n1. Update Price")
    print("2. Update Quantity")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            new_price = float(input("Enter new price: "))

            if new_price < 0:
                print("Price cannot be negative!")
                return

            product["price"] = new_price

            print("Price updated successfully!")

        elif choice == "2":

            new_quantity = int(input("Enter new quantity: "))

            if new_quantity < 0:
                print("Quantity cannot be negative!")
                return

            product["quantity"] = new_quantity

            print("Quantity updated successfully!")

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")


# Function to delete a product
def delete_product():

    product_id = input("Enter product ID to delete: ").strip()

    if product_id in inventory:

        del inventory[product_id]

        print("Product deleted successfully!")

        # Rebuild categories from remaining products
        categories.clear()

        for product in inventory.values():
            categories.add(product["category"])

    else:
        print("Product not found!")


# Function to calculate inventory value
def inventory_value():

    total_value = 0

    for product in inventory.values():

        total_value += product["price"] * product["quantity"]

    print(f"\nTotal Inventory Value: Rs. {total_value:.2f}")


# Function to display low-stock products
def low_stock_products():

    print("\nLOW STOCK PRODUCTS")

    found = False

    for product_id, product in inventory.items():

        if product["quantity"] < 5:

            print(
                f"{product_id} - {product['name']} "
                f"({product['quantity']} units)"
            )

            found = True

    if not found:
        print("No low-stock products found!")


# Function to display unique categories
def display_categories():

    if not categories:
        print("No categories available!")
        return

    print("\nAVAILABLE PRODUCT CATEGORIES:")

    for category in sorted(categories):
        print("-", category)


# Main application
while True:

    print("\n" + "=" * 40)
    print("              MAIN MENU")
    print("=" * 40)

    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Calculate Inventory Value")
    print("7. Show Low Stock Products")
    print("8. Show Categories")
    print("9. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_product()

    elif choice == "2":
        view_products()

    elif choice == "3":
        search_product()

    elif choice == "4":
        update_product()

    elif choice == "5":
        delete_product()

    elif choice == "6":
        inventory_value()

    elif choice == "7":
        low_stock_products()

    elif choice == "8":
        display_categories()

    elif choice == "9":
        print("\nThank you for using Inventory Management System!")
        break

    else:
        print("Invalid choice! Please select 1-9.")
