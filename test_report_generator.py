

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

from modules.report_generator import (
    generate_processed_orders_csv,
    generate_processed_orders_json,
    generate_business_summary_json,
    generate_rejected_records_json
)

# Read source datasets.
customers = read_csv_file("customers.csv")
products = read_json_file("products.json")
orders = read_csv_file("orders.csv")


# Validate customer and product datasets.
valid_customers, invalid_customers = validate_customers(customers)
valid_products, invalid_products = validate_products(products)


# Validate orders using valid reference datasets.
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


# Generate CSV report.
csv_file = generate_processed_orders_csv(transformed_orders)

print("\nCSV REPORT TEST")
print("Generated file:", csv_file)
print("Transformed records:", len(transformed_orders))


# Generate JSON report.
json_file = generate_processed_orders_json(transformed_orders)

print("\nJSON REPORT TEST")
print("Generated file:", json_file)

# Generate business summary JSON report.
summary_file = generate_business_summary_json(
    transformed_orders,
    valid_customers
)

print("\nBUSINESS SUMMARY REPORT TEST")
print("Generated file:", summary_file)

# Generate rejected records JSON report.
rejected_file = generate_rejected_records_json(
    invalid_customers,
    invalid_products,
    invalid_orders
)

print("\nREJECTED RECORDS REPORT TEST")
print("Generated file:", rejected_file)