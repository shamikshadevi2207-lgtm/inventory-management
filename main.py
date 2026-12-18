
import inventory

inventory.add_product(101, "Laptop", 45000, 10)
inventory.add_product(102, "Mouse", 500, 25)
inventory.add_product(103, "Keyboard", 1000, 15)

print("\nAll Products:")
inventory.view_products()

print("\nSearch Product:")
print(inventory.search_product(101))

print("\nUpdate Quantity:")
inventory.update_quantity(101, 20)

print("\nDelete Product:")
inventory.delete_product(102)

print("\nFinal Inventory:")
inventory.view_products()

print("\nLow Stock Alert:")
inventory.low_stock_alert()