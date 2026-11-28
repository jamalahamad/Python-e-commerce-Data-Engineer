# E-Commerce Data Processing System

## 1. Project Overview

A Python-based data processing project that reads customer, product and order datasets, validates records, transforms data, calculates business metrics and generates structured reports.

The project demonstrates a modular data-processing workflow using Python.

## 2. Project Objectives

- Read CSV and JSON source datasets.
- Validate individual records and datasets.
- Detect duplicate records and invalid references.
- Transform orders by combining customer and product information.
- Calculate business performance metrics.
- Generate CSV and JSON reports.
- Preserve rejected records for data-quality tracking.
- Execute the complete workflow through a single entry point.

## 3. Input Dataset Design

### 3.1 Customers

Source: `data/customers.csv`

Contains customer information.

Primary key: `customer_id`

### 3.2 Products

Source: `data/products.json`

Contains product catalogue information.

Primary key: `product_id`

### 3.3 Orders

Source: `data/orders.csv`

Contains customer purchase transactions.

Primary key: `order_id`

## 4. Dataset Relationships

- `Orders.customer_id` references `Customers.customer_id`.
- `Orders.product_id` references `Products.product_id`.

These relationships are validated before order transformation.

## 5. Business Objective

Combine customer, product and order data to produce enriched order datasets and business performance summaries.

Business revenue is calculated using Completed orders only. Cancelled and Pending orders are excluded from revenue.

## 6. Processing Workflow

1. Read source datasets.
2. Validate customers and products.
3. Validate orders and reference relationships.
4. Build customer and product lookup dictionaries.
5. Transform valid orders.
6. Calculate business aggregations.
7. Generate output reports.
8. Record rejected records.

## 7. Output Reports

Generated files are stored in the `output/` directory.

| File | Description |
|---|---|
| `processed_orders.csv` | Enriched order records in CSV format |
| `processed_orders.json` | Enriched order records in JSON format |
| `business_summary.json` | Order and revenue summaries |
| `rejected_records.json` | Invalid customer, product and order records |

## 8. Project Structure

```text
ecommerce_data_processing/
├── main.py
├── config.py
├── logger.py
├── data/
│   ├── customers.csv
│   ├── products.json
│   └── orders.csv
├── modules/
│   ├── __init__.py
│   ├── file_reader.py
│   ├── validator.py
│   ├── transformer.py
│   ├── aggregator.py
│   └── report_generator.py
├── output/
├── logs/
├── test_report_generator.py
├── test_invalid_data.py
├── README.md
├── PYTHON_CONCEPTS.md
└── IMPLEMENTATION_LOG.md
```

## 9. How to Run

Activate the existing virtual environment:

```bash
source ../01_Python/.venv/bin/activate
```

Execute the complete pipeline from the project root:

```bash
python main.py
```

Run the report-generation test:

```bash
python test_report_generator.py
```

Run the invalid-data validation test:

```bash
python test_invalid_data.py
```

## 10. Testing Summary

The following scenarios have been tested:

- Reading customer CSV data.
- Reading product JSON data.
- Reading order CSV data.
- Customer, product and order validation.
- Data transformation.
- Business aggregation.
- CSV and JSON report generation.
- Invalid customer, product and order detection.
- Missing CSV file handling.
- Complete pipeline execution.

## 11. Current Project Status

The complete local processing pipeline has been implemented and executed successfully.

The clean datasets produced:
- 6 valid customers.
- 5 valid products.
- 10 valid orders.
- 10 transformed orders.
- 4 generated reports.

Controlled invalid-data tests also passed.

## 12. Learning Scope

This project provides practical experience with:

- Python programming.
- File handling.
- CSV and JSON processing.
- Data validation.
- Data transformation.
- Dictionary-based lookups.
- Data aggregation.
- Logging and exception handling.
- Modular programming.
- Data-quality reporting.
