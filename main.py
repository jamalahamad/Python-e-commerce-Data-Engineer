
from logger import logger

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

from modules.aggregator import generate_business_summary

from modules.report_generator import (
    generate_processed_orders_csv,
    generate_processed_orders_json,
    generate_business_summary_json,
    generate_rejected_records_json
)


def main():
    """
    Execute the complete E-Commerce data processing pipeline.
    """

    logger.info("========== E-COMMERCE PIPELINE STARTED ==========")

    # STEP 1: Read source datasets.
    customers = read_csv_file("customers.csv")
    products = read_json_file("products.json")
    orders = read_csv_file("orders.csv")

    # STEP 2: Validate customer and product datasets.
    valid_customers, invalid_customers = validate_customers(customers)
    valid_products, invalid_products = validate_products(products)

    # STEP 3: Validate orders using valid reference datasets.
    valid_orders, invalid_orders = validate_orders(
        orders,
        valid_customers,
        valid_products
    )

    # STEP 4: Build lookup dictionaries.
    customer_lookup = build_customer_lookup(valid_customers)
    product_lookup = build_product_lookup(valid_products)

    # STEP 5: Transform valid orders.
    transformed_orders = transform_orders(
        valid_orders,
        customer_lookup,
        product_lookup
    )

    # STEP 6: Generate reports.
    csv_file = generate_processed_orders_csv(transformed_orders)

    json_file = generate_processed_orders_json(transformed_orders)

    summary_file = generate_business_summary_json(
        transformed_orders,
        valid_customers
    )

    rejected_file = generate_rejected_records_json(
        invalid_customers,
        invalid_products,
        invalid_orders
    )

    # STEP 7: Display pipeline summary.
    logger.info("========== PIPELINE SUMMARY ==========")

    print("\n========== PIPELINE SUMMARY ==========")

    print("Customers read:", len(customers))
    print("Valid customers:", len(valid_customers))
    print("Invalid customers:", len(invalid_customers))

    print("Products read:", len(products))
    print("Valid products:", len(valid_products))
    print("Invalid products:", len(invalid_products))

    print("Orders read:", len(orders))
    print("Valid orders:", len(valid_orders))
    print("Invalid orders:", len(invalid_orders))

    print("Transformed orders:", len(transformed_orders))

    print("\nGenerated reports:")
    print("CSV:", csv_file)
    print("JSON:", json_file)
    print("Business summary:", summary_file)
    print("Rejected records:", rejected_file)

    print("\n========== PIPELINE COMPLETED ==========")

    logger.info("========== E-COMMERCE PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    try:
        main()

    except Exception:
        logger.exception("E-COMMERCE PIPELINE FAILED")
        print("\nPipeline failed. Check logs/application.log for details.")
        raise