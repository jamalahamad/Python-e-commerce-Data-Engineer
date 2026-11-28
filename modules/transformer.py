

def build_customer_lookup(customers):
    """
    Build a dictionary for fast customer lookup.

    Dictionary key: customer_id
    Dictionary value: complete customer record
    """

    customer_lookup = {}

    for customer in customers:

        # Convert CSV customer_id string to integer.
        customer_id = int(customer["customer_id"])

        # Store the complete customer record using its ID.
        customer_lookup[customer_id] = customer

    return customer_lookup


def build_product_lookup(products):
    """
    Build a dictionary for fast product lookup.

    Dictionary key: product_id
    Dictionary value: complete product record
    """

    product_lookup = {}

    for product in products:

        # Product IDs are already integers in the JSON dataset.
        product_id = product["product_id"]

        # Store the complete product record using its ID.
        product_lookup[product_id] = product

    return product_lookup



def transform_orders(orders, customer_lookup, product_lookup):
    """
    Enrich orders with customer and product information.

    Calculates the total value of each order.
    Returns a list of transformed order dictionaries.
    """

    transformed_orders = []

    for order in orders:

        # Convert CSV values into integers.
        order_id = int(order["order_id"])
        customer_id = int(order["customer_id"])
        product_id = int(order["product_id"])
        quantity = int(order["quantity"])

        # Retrieve matching customer and product records.
        customer = customer_lookup[customer_id]
        product = product_lookup[product_id]

        # Calculate the order value.
        unit_price = product["unit_price"]
        order_total = quantity * unit_price

        # Create the enriched order record.
        transformed_order = {
            "order_id": order_id,
            "customer_id": customer_id,
            "customer_name": customer["customer_name"],
            "city": customer["city"],
            "product_id": product_id,
            "product_name": product["product_name"],
            "category": product["category"],
            "quantity": quantity,
            "unit_price": unit_price,
            "order_total": order_total,
            "order_date": order["order_date"],
            "order_status": order["order_status"]
        }

        transformed_orders.append(transformed_order)

    return transformed_orders


"""
Step 1: Understand what transformation means
Our input datasets contain separate information:

Customer record

{
    "customer_id": "101",
    "customer_name": "John Smith",
    "email": "john@example.com",
    "city": "Bengaluru",
    "signup_date": "2026-01-15"
}

Product record

{
    "product_id": 501,
    "product_name": "Laptop",
    "category": "Electronics",
    "unit_price": 50000,
    "stock_quantity": 20
}

Order record

{
    "order_id": "1001",
    "customer_id": "101",
    "product_id": "501",
    "quantity": "1",
    "order_date": "2026-11-20",
    "order_status": "Completed"
}

We want to combine them into one enriched order record.

Expected transformed record:
{
    "order_id": 1001,
    "customer_id": 101,
    "customer_name": "John Smith",
    "city": "Bengaluru",
    "product_id": 501,
    "product_name": "Laptop",
    "category": "Electronics",
    "quantity": 1,
    "unit_price": 50000,
    "order_total": 50000,
    "order_date": "2026-11-20",
    "order_status": "Completed"
}

Notice that we have:
- Combined information from three datasets.
- Converted numeric strings into integers.
- Calculated order_total.
Step 2: Understand the Python concepts
          Concept	                              Purpose
          Dictionary	                          Store customer and product lookup data
        Dictionary comprehension	              Build lookup dictionaries
          for loop	                                Process each order
             int()	                               Convert CSV values into integers
        Dictionary access	                       Retrieve matching customer/product
            append()	                           Store transformed records

Important: Dictionary lookup
Instead of repeatedly searching a list, we'll build dictionaries indexed by IDs.

For example:
customer_lookup = {
    101: {"customer_name": "John Smith"},
    102: {"customer_name": "Sarah Khan"}
}

Now:
customer = customer_lookup[101]
retrieves John Smith's customer record directly.

This is useful when processing large datasets.


Understand the function
Suppose the input contains six customer records.

The function converts this:
[
    {"customer_id": "101", "customer_name": "John Smith"},
    {"customer_id": "102", "customer_name": "Sarah Khan"}
]

Into this lookup structure:

{
    101: {"customer_id": "101", "customer_name": "John Smith"},
    102: {"customer_id": "102", "customer_name": "Sarah Khan"}
}

We are not changing the original customer records. We are creating a new dictionary for efficient lookup.
"""