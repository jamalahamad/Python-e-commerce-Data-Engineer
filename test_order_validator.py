
from modules.file_reader import read_csv_file
from modules.validator import validate_order

orders = read_csv_file("orders.csv")

print("INDIVIDUAL ORDER VALIDATION")

for order in orders:
    errors = validate_order(order)

    if errors:
        print("INVALID:", order.get("order_id", "MISSING ORDER ID"), errors)
    else:
        print("VALID:", order["order_id"])

# Test an intentionally invalid order.
invalid_order = {
    "order_id": "-100",
    "customer_id": "abc",
    "product_id": "501",
    "quantity": "0",
    "order_date": "2026/11/25",
    "order_status": "Unknown"
}

print("\nINVALID ORDER TEST")
print(validate_order(invalid_order))

