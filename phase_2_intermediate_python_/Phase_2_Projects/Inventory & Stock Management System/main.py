import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "inventory.json")

inventory = []

def load_inventory():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return []
    
inventory = load_inventory()

def add_product():
    product_id = input("Enter Product ID: ")
    if any(product["ID"] == product_id for product in inventory):
        print("Product ID must be unique!!")
        return
    product_name = input("Enter Product Name: ").strip()
    if not product_name:
        print("Product Name cannot be empty!!")
        return

    try:
        product_price = int(input("Enter Product Price: "))
        if product_price <= 0:
            print("Invalid Product Price!!")
            return
    except ValueError:
        print("Invalid Input!! PLease enter valid input!")
        return
    try:
        product_quantity = int(input("Enter Product Quantity: "))
        if product_quantity < 0:
            print("Invalid Product Quantity!!! The quantity must be greater than 0!!")
            return
    except ValueError:
        print("Invalid Input!! PLease enter valid input!")
        return
    
    products = {
        "ID": product_id,
        "name": product_name,
        "price": product_price,
        "quantity": product_quantity
    }

    inventory.append(products)
    print("Product Added Successfully.")

def view_product():
    if len(inventory) == 0:
        print("No Product Available!")
        return
    
    for product in inventory:
        print(f"ID: {product['ID']} | Product Name: {product['name']} | Price: {product['price']} | Quantity: {product['quantity']}\n")

def search_product():
    if len(inventory) == 0:
        print("No Product Available!")
        return
    search_id = input("Search Product ID: ").strip().lower()
    
    for product in inventory:
        if product["ID"].lower() == search_id:
            print(f"ID: {search_id} | Product Name: {product['name']} | Price: {product['price']} | Quantity: {product['quantity']}\n")
            return
    
    print(f"Product {search_id} not found!!")

def update_product():
    if len(inventory) == 0:
        print("No Product Available!")
        return
    search_id = input("Search Product ID: ").strip().lower()

    for product in inventory:
        if product["ID"].lower() == search_id:
            print("What you want to update??")
            print("1. Name?")
            print("2. Price?")
            
            choose = input("Enter choice: ")

            if choose == "1":
                new_p_name = input("Enter New Product Name: ").strip()

                product['name'] = new_p_name
                print("Name Updated Successfully.")
                return

            elif choose == "2":
                try:
                    new_p_price = int(input("Enter New Product Price: "))
                    if new_p_price <= 0:
                        print("Invalid Product Price!!! The price must be positive!!")
                        return
                    product['price'] = new_p_price
                    print("Price Updated Successfully.")
                    return
                except ValueError:
                    print("Invalid Input!! PLease enter valid input!")
                    return
    print(f"Product ID {search_id} not found!!")
    
def delete_product():
    if len(inventory) == 0:
        print("No Product Available!")
        return
    search_id = input("Search Product ID: ").strip().lower()

    for index, product in enumerate(inventory):
        if product["ID"].lower() == search_id:
            inventory.pop(index)
            print(f"{search_id} ID Product Deleted Successfully.")
            return
    print(f"Product {search_id} not found!!")

def sell_product():
    product_id = input("Enter Product ID to purchase: ").strip().lower()
    for product in inventory:
        if product["ID"].lower() == product_id:

            try:
                quantity = int(input("Enter Quantity to purchase: "))
                if quantity <= 0:
                    print("Invalid Quantity!")
                    return
                if quantity > product["quantity"]:
                    print("Product Out of Stock!!")
                    return
                product["quantity"] -= quantity
                print("Product Selled Successfully.")
                return
            except ValueError:
                    print("Invalid Input!! PLease enter valid input!")
                    return
    
    print(f"Product not available for this{product_id}")
    
def restock_product():
    if len(inventory) == 0:
        print("No Product Available!")
        return
    product_id = input("Enter Product ID to restock: ").strip().lower()
    for product in inventory:
        if product["ID"].lower() == product_id:
            try:
                quantity = int(input("Enter Quantity For Add: "))
                if quantity <= 0:
                    print("Invalid Quantity!")
                    return
                product["quantity"] += quantity
                print("Restock managed Successfully.")
                return
            except ValueError:
                print("Invalid Input!! PLease enter valid input!")
                return
    print(f"Product ID not found!!")

def low_stock_alert():
    if len(inventory) == 0:
        print("No Product Available!")
        return 
    low_stock = False
    for product in inventory:
        if product["quantity"] <= 2:
            low_stock = True
            print("------------------------ LOW STOCK PRODUCT LIST ----------------------\n")
            print(f"ID: {product['ID']} | Product Name: {product['name']} | Quantity: {product['quantity']}\n")
    if not low_stock:
        print("All Product in stock.")

def inventory_summary():
    if len(inventory) == 0:
        print("No Product Available!")
        return 
    total_products = len(inventory)
    total_units = sum(p["quantity"] for p in inventory)
    total_value = sum(p["price"] * p["quantity"] for p in inventory)

    print("-------- INVENTORY SUMMARY ----------\n")
    print(f"Total Unique Products  : {total_products}")
    print(f"Total Units in Stock   : {total_units}")
    print(f"Total Stock Value      : {total_value}")

def save_data():
    with open(FILE_PATH, "w") as file:
        json.dump(inventory, file, indent= 4)
    print("Product Data Saved Successfully.")

while True:
    print("============== Inventory & Stock Management System ==============")

    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Sell Product")
    print("7. Restock Product")
    print("8. Low Stock Alert")
    print("9. Inventory Summary")
    print("10. Save Data")
    print("11. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_product()
    elif choice == "3":
        search_product()
    elif choice == "4":
        update_product()
    elif choice == "5":
        delete_product()
    elif choice == "6":
        sell_product()
    elif choice == "7":
        restock_product()
    elif choice == "8":
        low_stock_alert()
    elif choice == "9":
        inventory_summary()
    elif choice == "10":
        save_data()
    elif choice == "11":
        save_data()
        print("Exiting..")
        break
    else:
        print("Invalid Choice!!")
