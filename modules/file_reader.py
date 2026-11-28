

import csv
import json

from pathlib import Path

from logger import logger


# Locate the project root directory.
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define the location of the input data directory.
DATA_DIR = PROJECT_DIR / "data"


def read_csv_file(filename):
    """
    Read a CSV file and return its rows as a list of dictionaries.

    Args:
        filename: Name of the CSV file.

    Returns:
        A list containing one dictionary per CSV row.
    """

    # Build the complete file path.
    file_path = DATA_DIR / filename

    logger.info(f"Reading CSV file: {file_path}")

    try:
        # Open the CSV file safely using a context manager.
        with open(file_path, "r", newline="", encoding="utf-8") as file:

            # Read each row as a dictionary using column headers.
            reader = csv.DictReader(file)

            records = list(reader)

        logger.info(
            f"Successfully read {len(records)} records from {filename}"
        )

        return records

    except FileNotFoundError:
        logger.error(f"CSV file not found: {file_path}")
        raise

    except PermissionError:
        logger.error(f"Permission denied while reading: {file_path}")
        raise

    except OSError:
        logger.exception(f"File system error while reading: {file_path}")
        raise


def read_json_file(filename):
    """
    Read a JSON file and return its contents as Python data.

    Args:
        filename: Name of the JSON file.

    Returns:
        Python data created from the JSON content.
    """

    # Build the complete file path.
    file_path = DATA_DIR / filename

    logger.info(f"Reading JSON file: {file_path}")

    try:
        # Open and read the JSON file.
        with open(file_path, "r", encoding="utf-8") as file:

            # Convert JSON content into Python objects.
            records = json.load(file)

        logger.info(f"Successfully read JSON file: {filename}")

        return records

    except FileNotFoundError:
        logger.error(f"JSON file not found: {file_path}")
        raise

    except json.JSONDecodeError:
        logger.exception(f"Invalid JSON format in file: {filename}")
        raise

    except PermissionError:
        logger.error(f"Permission denied while reading: {file_path}")
        raise

    except OSError:
        logger.exception(f"File system error while reading: {file_path}")
        raise
