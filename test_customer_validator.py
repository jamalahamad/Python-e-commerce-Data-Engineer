
from modules.file_reader import read_csv_file
from modules.validator import validate_customer


# Read actual customer records.
customers = read_csv_file("customers.csv")

print("CUSTOMER VALIDATION RESULTS")

# Validate each customer independently.
for customer in customers:

    errors = validate_customer(customer)

    if errors:
        print(
            f"Customer {customer.get('customer_id')} - INVALID"
        )

        for error in errors:
            print("  -", error)

    else:
        print(
            f"Customer {customer['customer_id']} - VALID"
        )


# Test deliberately invalid customer records.
invalid_customer = {
    "customer_id": "abc",
    "customer_name": "",
    "email": "invalid-email",
    "city": "Bengaluru",
    "signup_date": "2026-15-40"
}

print("\nINVALID CUSTOMER TEST")

errors = validate_customer(invalid_customer)

for error in errors:
    print("-", error)
