
from modules.file_reader import read_csv_file
from modules.validator import validate_customers


# Read the original customer dataset.
customers = read_csv_file("customers.csv")

# Validate the complete dataset.
valid_customers, invalid_customers = validate_customers(customers)

print("CUSTOMER DATASET VALIDATION")

print("Total customers:", len(customers))
print("Valid customers:", len(valid_customers))
print("Invalid customers:", len(invalid_customers))


# Test duplicate customer IDs.
duplicate_test_data = [
    {
        "customer_id": "101",
        "customer_name": "John",
        "email": "john@example.com",
        "city": "Bengaluru",
        "signup_date": "2026-01-15"
    },
    {
        "customer_id": "102",
        "customer_name": "Sarah",
        "email": "sarah@example.com",
        "city": "Hyderabad",
        "signup_date": "2026-02-10"
    },
    {
        "customer_id": "101",
        "customer_name": "David",
        "email": "david@example.com",
        "city": "Mumbai",
        "signup_date": "2026-03-05"
    }
]

test_valid, test_invalid = validate_customers(
    duplicate_test_data
)

print("\nDUPLICATE CUSTOMER TEST")

print("Valid:", len(test_valid))
print("Invalid:", len(test_invalid))

for item in test_invalid:
    print("Errors:", item["errors"])
