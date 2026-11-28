
from modules.file_reader import read_json_file
from modules.validator import validate_product


# Read the original product dataset.
products = read_json_file("products.json")

print("PRODUCT VALIDATION RESULTS")

# Validate each product individually.
for product in products:

    errors = validate_product(product)

    if errors:
        print(
            f"Product {product.get('product_id')} - INVALID"
        )

        for error in errors:
            print("  -", error)

    else:
        print(
            f"Product {product['product_id']} - VALID"
        )


# Test deliberately invalid product data.
invalid_product = {
    "product_id": -501,
    "product_name": "",
    "category": "Electronics",
    "unit_price": -1000,
    "stock_quantity": 5.5
}

print("\nINVALID PRODUCT TEST")

errors = validate_product(invalid_product)

for error in errors:
    print("-", error)
