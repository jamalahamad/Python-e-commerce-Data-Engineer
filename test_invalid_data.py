
from modules.file_reader import read_csv_file, read_json_file
from modules.validator import (
    validate_customers,
    validate_products,
    validate_orders
)
from modules.report_generator import generate_rejected_records_json

# Read original datasets.
customers = read_csv_file("customers.csv")
products = read_json_file("products.json")
orders = read_csv_file("orders.csv")

# Introduce controlled invalid records in memory.
customers[0]["email"] = "invalid-email"

products[0]["unit_price"] = -100

orders[0]["customer_id"] = "999"

# Validate datasets.
valid_customers, invalid_customers = validate_customers(customers)

valid_products, invalid_products = validate_products(products)

valid_orders, invalid_orders = validate_orders(
    orders,
    valid_customers,
    valid_products
)

# Generate rejected records report.
rejected_file = generate_rejected_records_json(
    invalid_customers,
    invalid_products,
    invalid_orders
)

# Display results.
print("\nINVALID DATA TEST RESULTS")
print("Invalid customers:", len(invalid_customers))
print("Invalid products:", len(invalid_products))
print("Invalid orders:", len(invalid_orders))
print("Valid orders:", len(valid_orders))
print("Rejected report:", rejected_file)

# Basic assertions.
assert len(invalid_customers) >= 1
assert len(invalid_products) >= 1
assert len(invalid_orders) >= 1

print("\nAll invalid-data tests passed!")
