"""
First report: processed_orders.csv
Understand the concept
We already have transformed orders stored as a list of dictionaries.

For example:

[
    {
        "order_id": 1001,
        "customer_name": "John Smith",
        "product_name": "Laptop",
        "quantity": 1,
        "order_total": 50000
    }
]

We want to write these records into a CSV file.

csv.DictWriter() — writes dictionaries into CSV rows.

writeheader() — writes column names.

writerows() — writes multiple records.

Path — handles file and directory paths.

mkdir() — creates the output directory if it doesn't exist.

"""


import csv
import json
from pathlib import Path
from logger import logger
from modules.aggregator import generate_business_summary


# Identify the root directory of the project.
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define the output directory.
OUTPUT_DIR = PROJECT_DIR / "output"


def generate_processed_orders_csv(orders):
    """
    Generate a CSV report containing transformed orders.

    Writes enriched order records into output/processed_orders.csv.
    """

    # Create the output directory if it doesn't exist.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Define the output file path.
    output_file = OUTPUT_DIR / "processed_orders.csv"

    # Do not generate an empty CSV without column headers.
    if not orders:
        logger.warning("No processed orders available for CSV report")
        return None

    # Use dictionary keys as CSV column names.
    fieldnames = list(orders[0].keys())

    logger.info("Generating processed orders CSV report")

    try:
        # Open the CSV file for writing.
        with open(
            output_file,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            # Create a CSV dictionary writer.
            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            # Write column headers.
            writer.writeheader()

            # Write all transformed order records.
            writer.writerows(orders)

        logger.info(
            f"Successfully generated CSV report: {output_file}"
        )

        return output_file

    except OSError:
        logger.exception("Failed to generate processed orders CSV")
        raise

"""
1. Understand the concept
You already have transformed_orders as a list of dictionaries.

Python provides:
- json.dump() — writes Python data into a JSON file.
- indent=4 — formats JSON with readable indentation.
- encoding="utf-8" — supports standard Unicode text.
- Path — handles file paths.
"""

def generate_processed_orders_json(orders):
    """
    Generate a JSON report containing transformed orders.

    Writes enriched order records into output/processed_orders.json.
    """

    # Create the output directory if it doesn't exist.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Define the output file path.
    output_file = OUTPUT_DIR / "processed_orders.json"

    # Do not generate an empty JSON report.
    if not orders:
        logger.warning("No processed orders available for JSON report")
        return None

    logger.info("Generating processed orders JSON report")

    try:
        # Open the JSON file for writing.
        with open(output_file, "w", encoding="utf-8") as file:

            # Convert the list of dictionaries into formatted JSON.
            json.dump(orders, file, indent=4, ensure_ascii=False)

        logger.info(
            f"Successfully generated JSON report: {output_file}"
        )

        return output_file

    except OSError:
        logger.exception("Failed to generate processed orders JSON")
        raise

"""
1. Implement generate_business_summary_json()
This function will:
1. Receive transformed orders and valid customers.
2. Call generate_business_summary() from aggregator.py.
3. Save the returned dictionary as formatted JSON.
4. Return the generated file path.

"""


def generate_business_summary_json(orders, customers):
    """
    Generate a JSON report containing the business summary.

    Reuses the aggregation logic from aggregator.py and writes
    the results into output/business_summary.json.
    """

    # Create the output directory if it doesn't exist.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Define the output file path.
    output_file = OUTPUT_DIR / "business_summary.json"

    # Do not generate a report when there are no orders.
    if not orders:
        logger.warning("No processed orders available for business summary")
        return None

    # Generate business-level aggregations.
    business_summary = generate_business_summary(orders, customers)

    logger.info("Generating business summary JSON report")

    try:
        # Open the JSON file for writing.
        with open(output_file, "w", encoding="utf-8") as file:

            # Write the business summary as formatted JSON.
            json.dump(
                business_summary,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info(
            f"Successfully generated business summary: {output_file}"
        )

        return output_file

    except OSError:
        logger.exception("Failed to generate business summary JSON")
        raise

"""Step 4 — generate_rejected_records_json()
This report will collect all records rejected by our validation process.

We'll keep the three datasets separate so that we can identify where each rejected record originated.
"""

def generate_rejected_records_json(
    invalid_customers,
    invalid_products,
    invalid_orders
):
    """
    Generate a JSON report containing all rejected records.

    Separates rejected customers, products, and orders
    for data-quality tracking.
    """

    # Create the output directory if it doesn't exist.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Define the output file path.
    output_file = OUTPUT_DIR / "rejected_records.json"

    # Organize rejected records by dataset.
    rejected_records = {
        "invalid_customers": invalid_customers,
        "invalid_products": invalid_products,
        "invalid_orders": invalid_orders
    }

    logger.info("Generating rejected records JSON report")

    try:
        # Open the JSON file for writing.
        with open(output_file, "w", encoding="utf-8") as file:

            # Write rejected records as formatted JSON.
            json.dump(
                rejected_records,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info(
            f"Successfully generated rejected records report: {output_file}"
        )

        return output_file

    except OSError:
        logger.exception("Failed to generate rejected records JSON")
        raise
