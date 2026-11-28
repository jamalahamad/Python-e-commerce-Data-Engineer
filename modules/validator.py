

from datetime import datetime

from logger import logger


def validate_customer(customer):
    """
    Validate an individual customer record.

    Returns:
        A list of validation error messages.
        An empty list means the record passed validation.
    """

    errors = []

    # Check that the input is a dictionary.
    if not isinstance(customer, dict):
        return ["Customer record must be a dictionary"]

    # Validate required fields.
    required_fields = [
        "customer_id",
        "customer_name",
        "email",
        "city",
        "signup_date"
    ]

    for field in required_fields:

        value = customer.get(field)

        # Check for missing, None or empty values.
        if value is None or (
            isinstance(value, str) and not value.strip()
        ):
            errors.append(f"{field} is required")

    # Validate customer ID.
    customer_id = customer.get("customer_id")

    if customer_id is not None and str(customer_id).strip():

        try:
            customer_id = int(customer_id)

            if customer_id <= 0:
                errors.append("customer_id must be positive")

        except (ValueError, TypeError):
            errors.append("customer_id must be an integer")

    # Validate customer name.
    customer_name = customer.get("customer_name")

    if customer_name is not None:

        if not isinstance(customer_name, str):
            errors.append("customer_name must be a string")

    # Validate email using a basic format check.
    email = customer.get("email")

    if email is not None and isinstance(email, str) and email.strip():

        email = email.strip()

        if "@" not in email or "." not in email.split("@")[-1]:
            errors.append("Invalid email format")

    # Validate city.
    city = customer.get("city")

    if city is not None and not isinstance(city, str):
        errors.append("city must be a string")

    # Validate signup date.
    signup_date = customer.get("signup_date")

    if signup_date is not None and str(signup_date).strip():

        try:
            datetime.strptime(
                str(signup_date).strip(),
                "%Y-%m-%d"
            )

        except ValueError:
            errors.append("signup_date must use YYYY-MM-DD format")

    return errors



def validate_customers(customers):
    """
    Validate the complete customer dataset.

    Checks individual customer records and duplicate IDs.

    Returns:
        valid_customers: Records that pass validation.
        invalid_customers: Records with their validation errors.
    """

    valid_customers = []
    invalid_customers = []

    # Store customer IDs that have already been accepted.
    seen_customer_ids = set()

    logger.info(
        f"Starting customer dataset validation: {len(customers)} records"
    )

    for customer in customers:

        # First validate the individual customer.
        errors = validate_customer(customer)

        # Check duplicate IDs only if individual validation passed.
        if not errors:

            customer_id = int(customer["customer_id"])

            if customer_id in seen_customer_ids:
                errors.append(
                    f"Duplicate customer_id: {customer_id}"
                )
            else:
                seen_customer_ids.add(customer_id)

        # Separate valid and invalid records.
        if errors:

            invalid_customers.append({
                "record": customer,
                "errors": errors
            })

            logger.warning(
                f"Invalid customer record: {errors}"
            )

        else:
            valid_customers.append(customer)

    logger.info(
        f"Valid customers: {len(valid_customers)}"
    )

    logger.info(
        f"Invalid customers: {len(invalid_customers)}"
    )

    return valid_customers, invalid_customers


def validate_product(product):
    """
    Validate an individual product record.

    Returns:
        A list of validation error messages.
        An empty list means validation passed.
    """

    errors = []

    # Check whether the input is a dictionary.
    if not isinstance(product, dict):
        return ["Product record must be a dictionary"]

    # Define the required product fields.
    required_fields = [
        "product_id",
        "product_name",
        "category",
        "unit_price",
        "stock_quantity"
    ]

    # Check for missing or empty required fields.
    for field in required_fields:

        value = product.get(field)

        if value is None or (
            isinstance(value, str) and not value.strip()
        ):
            errors.append(f"{field} is required")

    # Validate product ID.
    product_id = product.get("product_id")

    if product_id is not None:

        if (
            not isinstance(product_id, int)
            or isinstance(product_id, bool)
            or product_id <= 0
        ):
            errors.append("product_id must be a positive integer")

    # Validate product name.
    product_name = product.get("product_name")

    if product_name is not None:

        if not isinstance(product_name, str):
            errors.append("product_name must be a string")

    # Validate category.
    category = product.get("category")

    if category is not None:

        if not isinstance(category, str):
            errors.append("category must be a string")

    # Validate unit price.
    unit_price = product.get("unit_price")

    if unit_price is not None:

        if (
            not isinstance(unit_price, (int, float))
            or isinstance(unit_price, bool)
        ):
            errors.append("unit_price must be numeric")

        elif unit_price < 0:
            errors.append("unit_price cannot be negative")

    # Validate stock quantity.
    stock_quantity = product.get("stock_quantity")

    if stock_quantity is not None:

        if (
            not isinstance(stock_quantity, int)
            or isinstance(stock_quantity, bool)
        ):
            errors.append("stock_quantity must be an integer")

        elif stock_quantity < 0:
            errors.append("stock_quantity cannot be negative")

    return errors


def validate_products(products):
    """
    Validate the complete product dataset.

    Checks individual product records and duplicate IDs.

    Returns:
        valid_products: Products that pass validation.
        invalid_products: Products with validation errors.
    """

    valid_products = []
    invalid_products = []

    # Track product IDs that have already been accepted.
    seen_product_ids = set()

    logger.info(
        f"Starting product dataset validation: {len(products)} records"
    )

    for product in products:

        # Validate the individual product first.
        errors = validate_product(product)

        # Check duplicate IDs only when individual validation passes.
        if not errors:

            product_id = product["product_id"]

            if product_id in seen_product_ids:
                errors.append(
                    f"Duplicate product_id: {product_id}"
                )
            else:
                seen_product_ids.add(product_id)

        # Separate valid and invalid records.
        if errors:

            invalid_products.append({
                "record": product,
                "errors": errors
            })

            logger.warning(
                f"Invalid product record: {errors}"
            )

        else:
            valid_products.append(product)

    logger.info(f"Valid products: {len(valid_products)}")
    logger.info(f"Invalid products: {len(invalid_products)}")

    return valid_products, invalid_products


from datetime import datetime

def validate_order(order):
    """
    Validate an individual order record.

    Returns a list of validation errors.
    An empty list means the order is valid.
    """

    errors = []

    if not isinstance(order, dict):
        return ["Order record must be a dictionary"]

    # Check that all required fields are present.
    required_fields = [
        "order_id",
        "customer_id",
        "product_id",
        "quantity",
        "order_date",
        "order_status"
    ]

    for field in required_fields:
        value = order.get(field)

        if value is None or (
            isinstance(value, str) and not value.strip()
        ):
            errors.append(f"{field} is required")

    # Validate positive integer fields.
    integer_fields = [
        "order_id",
        "customer_id",
        "product_id",
        "quantity"
    ]

    for field in integer_fields:
        value = order.get(field)

        if value is not None and str(value).strip():
            try:
                number = int(value)

                if number <= 0:
                    errors.append(f"{field} must be positive")

            except (ValueError, TypeError):
                errors.append(f"{field} must be an integer")

    # Validate order date.
    order_date = order.get("order_date")

    if order_date is not None and str(order_date).strip():
        try:
            datetime.strptime(
                str(order_date).strip(),
                "%Y-%m-%d"
            )
        except ValueError:
            errors.append(
                "order_date must use YYYY-MM-DD format"
            )

    # Validate allowed order statuses.
    allowed_statuses = [
        "Completed",
        "Cancelled",
        "Pending"
    ]

    order_status = order.get("order_status")

    if order_status is not None and order_status not in allowed_statuses:
        errors.append("Invalid order_status")

    return errors


def validate_orders(orders, valid_customers, valid_products):
    """
    Validate the complete order dataset.

    Checks:
    - Individual order validation.
    - Duplicate order IDs.
    - Customer references.
    - Product references.

    Returns:
        valid_orders, invalid_orders
    """

    valid_orders = []
    invalid_orders = []

    seen_order_ids = set()

    # Build lookup sets for fast reference checks.
    customer_ids = {
        int(customer["customer_id"])
        for customer in valid_customers
    }

    product_ids = {
        int(product["product_id"])
        for product in valid_products
    }

    logger.info(
        f"Starting order dataset validation: {len(orders)} records"
    )

    for order in orders:

        # First validate the individual order.
        errors = validate_order(order)

        if not errors:

            order_id = int(order["order_id"])
            customer_id = int(order["customer_id"])
            product_id = int(order["product_id"])

            # Check duplicate order IDs.
            if order_id in seen_order_ids:
                errors.append(
                    f"Duplicate order_id: {order_id}"
                )
            else:
                seen_order_ids.add(order_id)

            # Check customer reference.
            if customer_id not in customer_ids:
                errors.append(
                    f"Customer ID does not exist: {customer_id}"
                )

            # Check product reference.
            if product_id not in product_ids:
                errors.append(
                    f"Product ID does not exist: {product_id}"
                )

        if errors:
            invalid_orders.append({
                "record": order,
                "errors": errors
            })

            logger.warning(
                f"Invalid order record: {errors}"
            )
        else:
            valid_orders.append(order)

    logger.info(f"Valid orders: {len(valid_orders)}")
    logger.info(f"Invalid orders: {len(invalid_orders)}")

    return valid_orders, invalid_orders


"""
4. Understand the important Python concepts
A. errors = []

Creates a list to collect validation errors.

One record may have multiple problems, so we don't stop after the first error.

B. customer.get("customer_id")

Retrieves a dictionary value safely.

Unlike direct dictionary access, .get() returns None when the key is missing.

C. int(customer_id)

Converts the CSV string "101" into integer 101.

We use try/except because conversion can fail.

D. datetime.strptime()

Checks whether the date follows the expected format.

datetime.strptime("2026-01-15", "%Y-%m-%d")

E. Returning an error list
- [ ] means validation passed.
- ["Invalid email format"] means validation failed.

"""