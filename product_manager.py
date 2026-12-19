
# ==========================================
# PROJECT: PRODUCT DATA MANAGER
# Purpose: Manage shop products using Python
# Data Structures.
# ==========================================


# Product records stored in a list.
# Each product is represented by a dictionary.

products = [
    {
        "id": 1,
        "name": "Milk",
        "price": 120,
        "stock": 15
    },
    {
        "id": 2,
        "name": "Bread",
        "price": 80,
        "stock": 5
    },
    {
        "id": 3,
        "name": "Rice",
        "price": 250,
        "stock": 20
    }
]


# STEP 1: Display all products

def display_products():

    print("\n--- ALL PRODUCTS ---")

    for product in products:

        print(
            f"ID: {product['id']} | "
            f"Name: {product['name']} | "
            f"Price: {product['price']} | "
            f"Stock: {product['stock']}"
        )


# STEP 2: Add a new product

def add_product(product_id, name, price, stock):

    new_product = {
        "id": product_id,
        "name": name,
        "price": price,
        "stock": stock
    }

    products.append(new_product)

    print(f"{name} added successfully.")


# STEP 3: Search product by name

def search_product(name):

    for product in products:

        if product["name"].lower() == name.lower():

            return product

    return None


# STEP 4: Update product stock

def update_stock(product_id, new_stock):

    for product in products:

        if product["id"] == product_id:

            product["stock"] = new_stock

            print("Stock updated successfully.")

            return

    print("Product not found.")


# STEP 5: Find low-stock products

def find_low_stock():

    low_stock = [
        product
        for product in products
        if product["stock"] < 10
    ]

    print("\n--- LOW STOCK PRODUCTS ---")

    for product in low_stock:

        print(product["name"], "-", product["stock"])


# STEP 6: Get unique product names using a set

def get_unique_names():

    unique_names = {
        product["name"]
        for product in products
    }

    print("\nUnique product names:", unique_names)


# STEP 7: Calculate total inventory value

def calculate_inventory_value():

    total_value = sum(
        product["price"] * product["stock"]
        for product in products
    )

    print("\nTotal inventory value:", total_value)


# MAIN PROGRAM

def main():

    display_products()

    add_product(4, "Sugar", 150, 12)

    display_products()

    result = search_product("Milk")

    print("\nSearch result:", result)

    update_stock(2, 15)

    find_low_stock()

    get_unique_names()

    calculate_inventory_value()


# Program entry point

if __name__ == "__main__":

    main()
