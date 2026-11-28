
from modules.file_reader import read_csv_file, read_json_file

# Read the customer dataset.
customers = read_csv_file("customers.csv")

# Read the product dataset.
products = read_json_file("products.json")

# Read the order dataset.
orders = read_csv_file("orders.csv")


# Display the results.
print("\nCUSTOMER DATA")
print("Total customers:", len(customers))
print("First customer:", customers[0])

print("\nPRODUCT DATA")
print("Total products:", len(products))
print("First product:", products[0])

print("\nORDER DATA")
print("Total orders:", len(orders))
print("First order:", orders[0])
