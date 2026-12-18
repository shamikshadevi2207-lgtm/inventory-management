
# Inventory Management Module

inventory = []

def add_product(product_id, name, price, quantity):
    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "quantity": quantity
    }

    inventory.append(product)
    print("Product added successfully!")


def view_products():
    for product in inventory:
        print(product)


def search_product(product_id):
    for product in inventory:
        if product["id"] == product_id:
            return product

    return None


def update_quantity(product_id, quantity):
    product = search_product(product_id)

    if product:
        product["quantity"] = quantity
        print("Quantity updated successfully!")
    else:
        print("Product not found!")


def delete_product(product_id):
    product = search_product(product_id)

    if product:
        inventory.remove(product)
        print("Product deleted successfully!")
    else:
        print("Product not found!") 
        
def low_stock_alert():
    print("\nLow Stock Products:")

    for product in inventory:
        if product["quantity"] < 5:
            print(product)