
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

from modules.aggregator import calculate_order_summary, calculate_customer_revenue, calculate_category_revenue,calculate_product_revenue,generate_business_summary

# Read source datasets.
customers = read_csv_file("customers.csv")
products = read_json_file("products.json")
orders = read_csv_file("orders.csv")

# Validate datasets.
valid_customers, _ = validate_customers(customers)
valid_products, _ = validate_products(products)

valid_orders, _ = validate_orders(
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

# Calculate order summary.
summary = calculate_order_summary(transformed_orders)

print("\nORDER SUMMARY")
for metric, value in summary.items():
    print(f"{metric}: {value}")

customer_revenue = calculate_customer_revenue(transformed_orders)

print("\nCUSTOMER REVENUE")
for customer, revenue in customer_revenue.items():
    print(f"{customer}: ₹{revenue}")


category_revenue = calculate_category_revenue(transformed_orders)

print("\nCATEGORY REVENUE")

for category, revenue in category_revenue.items():
    print(f"{category}: ₹{revenue}")


product_revenue = calculate_product_revenue(transformed_orders)

print("\nPRODUCT REVENUE")

for product, revenue in product_revenue.items():
    print(f"{product}: ₹{revenue}")



# Generate the complete business summary.
business_summary = generate_business_summary(
    transformed_orders,
    valid_customers
)

print("\nCOMPLETE BUSINESS SUMMARY")

for section, values in business_summary.items():

    print(f"\n{section.upper()}")

    for key, value in values.items():
        print(f"{key}: {value}")


# Verify revenue reconciliation.
order_revenue = business_summary["order_summary"]["total_revenue"]

customer_total = sum(
    business_summary["customer_revenue"].values()
)

category_total = sum(
    business_summary["category_revenue"].values()
)

product_total = sum(
    business_summary["product_revenue"].values()
)

print("\nREVENUE RECONCILIATION")

print("Order revenue:", order_revenue)
print("Customer revenue:", customer_total)
print("Category revenue:", category_total)
print("Product revenue:", product_total)

assert order_revenue == customer_total
assert order_revenue == category_total
assert order_revenue == product_total

print("All revenue totals match!")
