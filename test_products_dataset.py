
from modules.file_reader import read_json_file
from modules.validator import validate_products


# Read the original product dataset.
products = read_json_file("products.json")

# Validate the complete dataset.
valid_products, invalid_products = validate_products(products)

print("PRODUCT DATASET VALIDATION")
print("Total products:", len(products))
print("Valid products:", len(valid_products))
print("Invalid products:", len(invalid_products))


# Test duplicate product IDs.
duplicate_test_data = [
    {
        "product_id": 501,
        "product_name": "Laptop",
        "category": "Electronics",
        "unit_price": 50000,
        "stock_quantity": 20
    },
    {
        "product_id": 502,
        "product_name": "Mouse",
        "category": "Accessories",
        "unit_price": 1000,
        "stock_quantity": 100
    },
    {
        "product_id": 501,
        "product_name": "Duplicate Laptop",
        "category": "Electronics",
        "unit_price": 45000,
        "stock_quantity": 10
    }
]

test_valid, test_invalid = validate_products(duplicate_test_data)

print("\nDUPLICATE PRODUCT TEST")
print("Valid:", len(test_valid))
print("Invalid:", len(test_invalid))

for item in test_invalid:
    print("Errors:", item["errors"])
