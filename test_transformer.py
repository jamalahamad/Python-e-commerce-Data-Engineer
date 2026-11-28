
from modules.file_reader import read_csv_file
from modules.validator import validate_customers
from modules.transformer import build_customer_lookup
from modules.file_reader import read_json_file
from modules.validator import validate_products
from modules.transformer import build_product_lookup

# Read customer data.
customers = read_csv_file("customers.csv")

# Keep only valid customers.
valid_customers, invalid_customers = validate_customers(customers)

# Build the customer lookup dictionary.
customer_lookup = build_customer_lookup(valid_customers)

# Display test results.
print("CUSTOMER LOOKUP TEST")
print("Total customers:", len(valid_customers))
print("Lookup entries:", len(customer_lookup))

print("\nCUSTOMER 101:")
print(customer_lookup[101])

print("\nCUSTOMER 102:")
print(customer_lookup[102])

# Read product data.
products = read_json_file("products.json")

# Keep only valid products.
valid_products, invalid_products = validate_products(products)

# Build the product lookup dictionary.
product_lookup = build_product_lookup(valid_products)

# Display test results.
print("\nPRODUCT LOOKUP TEST")
print("Total products:", len(valid_products))
print("Lookup entries:", len(product_lookup))

print("\nPRODUCT 501:")
print(product_lookup[501])

print("\nPRODUCT 502:")
print(product_lookup[502])

from modules.file_reader import read_csv_file, read_json_file
from modules.validator import (
    validate_customers,
    validate_products,
    validate_orders
)
from modules.transformer import (
    build_customer_lookup,
    build_product_lookup,
    transform_orders
)

# Read source datasets.
customers = read_csv_file("customers.csv")
products = read_json_file("products.json")
orders = read_csv_file("orders.csv")

# Validate all datasets.
valid_customers, _ = validate_customers(customers)
valid_products, _ = validate_products(products)

valid_orders, invalid_orders = validate_orders(
    orders,
    valid_customers,
    valid_products
)

# Build lookup dictionaries.
customer_lookup = build_customer_lookup(valid_customers)
product_lookup = build_product_lookup(valid_products)

# Transform orders.
transformed_orders = transform_orders(
    valid_orders,
    customer_lookup,
    product_lookup
)

print("\nTRANSFORMATION TEST")
print("Input orders:", len(valid_orders))
print("Transformed orders:", len(transformed_orders))

print("\nFIRST TRANSFORMED ORDER:")
print(transformed_orders[0])

print("\nORDER TOTALS:")
for order in transformed_orders:
    print(
        order["order_id"],
        order["product_name"],
        order["order_total"],
        order["order_status"]
    )

