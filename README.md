# Inventory & Product Management System

A menu-driven command-line Python application for managing product inventory. It supports adding, viewing, searching, updating and deleting products, and reports total inventory value, low-stock items and unique product categories.

---

## Features

- Add products with ID, name, category, price and stock quantity
- Prevent duplicate product IDs
- View all products with formatted pricing
- Search a product by ID
- Update a product's price or quantity
- Delete a product, with categories refreshed automatically
- Calculate the total inventory value (price x quantity across all products)
- List low-stock products (fewer than 5 units)
- Show all unique product categories in alphabetical order
- Input validation for empty fields, invalid numbers and negative values

---

## Concepts Practiced

- Dictionaries for structured data (nested dictionaries: product ID -> product details)
- Sets for storing unique values (categories)
- Functions to organize code into reusable blocks
- CRUD operations (Create, Read, Update, Delete)
- Dictionary methods: `get()`, `items()`, `values()`
- Set methods: `add()`, `clear()`
- `sorted()` for ordered output
- Exception handling (`try` / `except ValueError`)
- String methods: `strip()`, `capitalize()`
- Formatted output with f-strings (`:.2f`)
- `while True` menu loop with `break`

---

## Menu Options

| Choice | Action |
|--------|--------|
| 1 | Add Product |
| 2 | View Products |
| 3 | Search Product |
| 4 | Update Product (price or quantity) |
| 5 | Delete Product |
| 6 | Calculate Inventory Value |
| 7 | Show Low Stock Products |
| 8 | Show Categories |
| 9 | Exit |

---

## Data Structure

Each product is stored as a dictionary inside the main inventory dictionary:

```python
inventory = {
    "P101": {
        "name": "Notebook",
        "category": "Stationery",
        "price": 45.50,
        "quantity": 20
    }
}
```

A separate `set` keeps track of unique categories.

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python inventory_management.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

---

## Sample Output

**Adding a product**

```
========================================
              MAIN MENU
========================================
1. Add Product
2. View Products
3. Search Product
4. Update Product
5. Delete Product
6. Calculate Inventory Value
7. Show Low Stock Products
8. Show Categories
9. Exit

Enter your choice: 1
Enter product ID: P101
Enter product name: Notebook
Enter product category: Stationery
Enter product price: 45.50
Enter stock quantity: 20
Product added successfully!
```

**Viewing products**

```
======================================================================
                     PRODUCT INVENTORY
======================================================================

Product ID : P101
Name       : Notebook
Category   : Stationery
Price      : Rs. 45.50
Quantity   : 20
======================================================================
```

**Inventory value and low stock**

```
Total Inventory Value: Rs. 940.00

LOW STOCK PRODUCTS
P102 - Gel Pen (3 units)
```

**Categories**

```
AVAILABLE PRODUCT CATEGORIES:
- Electronics
- Stationery
```

**Validation messages**

```
Product ID already exists!
Name and category cannot be empty!
Price and quantity cannot be negative!
Invalid input! Enter valid numbers.
Product not found!
```

---

## Known Limitations

- Data is stored in memory only, so all records are lost when the program exits
- Product IDs and categories are case-sensitive ("Stationery" and "stationery" count as different categories)
- Only price and quantity can be updated; name and category cannot be edited after adding

---

## Possible Improvements

- Save and load inventory using JSON or CSV files
- Allow editing product name and category
- Make the low-stock threshold configurable
- Add sorting and filtering (by category, price or quantity)
- Track sales and restocking history
- Convert to a class-based design (OOP)
- Build a GUI or web version

---

## Tech

- **Language:** Python 3
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
