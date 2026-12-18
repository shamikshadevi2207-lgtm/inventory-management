
# Testing Inventory Management Module

import inventory

# Test 1: Add Product
inventory.add_product(201, "Phone", 15000, 10)

# Test 2: Search Product
product = inventory.search_product(201)

if product:
    print("Test 1 Passed: Product added and found")
else:
    print("Test 1 Failed")

# Test 3: Update Quantity
inventory.update_quantity(201, 20)

if inventory.search_product(201)["quantity"] == 20:
    print("Test 2 Passed: Quantity updated")
else:
    print("Test 2 Failed")

# Test 4: Delete Product
inventory.delete_product(201)

if inventory.search_product(201) is None:
    print("Test 3 Passed: Product deleted")
else:
    print("Test 3 Failed")