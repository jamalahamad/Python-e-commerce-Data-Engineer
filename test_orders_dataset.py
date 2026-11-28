

from modules.file_reader import read_csv_file, read_json_file

from modules.validator import (
    validate_customers,
    validate_products,
    validate_orders
)

# Read all three datasets.
customers = read_csv_file("customers.csv")
products = read_json_file("products.json")
orders = read_csv_file("orders.csv")

# Validate customers and products first.
valid_customers, invalid_customers = validate_customers(customers)
valid_products, invalid_products = validate_products(products)

# Validate orders using the valid reference datasets.
valid_orders, invalid_orders = validate_orders(
    orders,
    valid_customers,
    valid_products
)

print("\nORDER DATASET VALIDATION")
print("Total orders:", len(orders))
print("Valid orders:", len(valid_orders))
print("Invalid orders:", len(invalid_orders))

# Test duplicate order ID and invalid references.
duplicate_test_data = [
    {
        "order_id": "2001",
        "customer_id": "101",
        "product_id": "501",
        "quantity": "1",
        "order_date": "2026-11-25",
        "order_status": "Completed"
    },
    {
        "order_id": "2002",
        "customer_id": "999",
        "product_id": "501",
        "quantity": "1",
        "order_date": "2026-11-25",
        "order_status": "Completed"
    },
    {
        "order_id": "2001",
        "customer_id": "101",
        "product_id": "999",
        "quantity": "1",
        "order_date": "2026-11-25",
        "order_status": "Completed"
    }
]

test_valid, test_invalid = validate_orders(
    duplicate_test_data,
    valid_customers,
    valid_products
)

print("\nDUPLICATE AND REFERENCE TEST")
print("Valid:", len(test_valid))
print("Invalid:", len(test_invalid))

for item in test_invalid:
    print("Order:", item["record"])
    print("Errors:", item["errors"])
