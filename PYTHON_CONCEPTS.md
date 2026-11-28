# Python Concepts — E-Commerce Project

## Module 1: File Reading

### pathlib
- Path(__file__) identifies the current Python file.
- resolve() returns its absolute path.
- parent accesses the containing directory.

### CSV
- csv.DictReader() reads rows as dictionaries.
- CSV values are initially strings.

### JSON
- json.load() reads a JSON file.
- JSON objects become Python dictionaries.
- JSON arrays become Python lists.

### Context Manager
- with open() manages file resources.
- Files are closed automatically after the block.

### Exception Handling
- FileNotFoundError handles missing files.
- PermissionError handles access restrictions.
- JSONDecodeError handles malformed JSON.
- raise propagates the original exception.

## Customer Data Validation

### Concepts used

- Dictionary.get() for safe dictionary access.
- Lists for collecting validation errors.
- int() for numeric conversion.
- try/except for conversion errors.
- datetime.strptime() for date validation.
- String strip() for whitespace handling.

### Validation approach

validate_customer() validates one customer record.

It returns:
- Empty list: validation successful.
- Non-empty list: validation errors.

Duplicate customer IDs will be checked
at the dataset level in a later step.

### Dataset-Level Duplicate Detection

Concepts:
- set()
- Membership testing using `in`
- Dataset iteration
- Nested function reuse

validate_customers() calls validate_customer()
for individual record validation.

A set named seen_customer_ids tracks accepted IDs.

Duplicate IDs are rejected.
The first valid occurrence is retained.

## Product Data Validation

### Concepts used

- isinstance() for type checking.
- Multiple types in isinstance().
- Boolean exclusion from numeric validation.
- Conditional validation.
- Business rules for price and inventory.

### Validation functions

validate_product() validates one product.

It checks:
- Required fields.
- Product ID.
- Product name and category.
- Unit price.
- Stock quantity.

###  Transformer 

set() and duplicate detection.
int() conversion of CSV string values.
datetime.strptime() for date validation.
Referential integrity.
List of dictionaries for valid and invalid records.

First function: calculate_order_summary()
Before coding, let's understand the business rule:
- Total orders = all orders.
- Completed orders = status is Completed.
- Cancelled orders = status is Cancelled.
- Pending orders = status is Pending.
- Total revenue = sum of order_total for Completed orders only.
For example, the cancelled Laptop order worth 50,000 must not contribute to completed revenue.


# Module 5 — Data Aggregation

## 1. What is Data Aggregation?

Data aggregation means collecting and summarizing multiple records
to calculate meaningful business metrics.

Examples:
- Total number of orders
- Completed orders
- Total revenue
- Revenue by customer
- Revenue by product category
- Revenue by individual product

## 2. Python Concepts Learned

### 2.1 len()

Used to count the number of records in a collection.

Example:

    total_orders = len(orders)

### 2.2 Counter Variables

Used to maintain counts while processing records.

Example:

    completed_orders = 0
    completed_orders += 1

The += operator adds a value to the existing variable.

### 2.3 Accumulator Variables

Used to calculate running totals.

Example:

    total_revenue = 0
    total_revenue += order["order_total"]

### 2.4 Conditional Aggregation

Used to include records based on business conditions.

Example:

    if order["order_status"] == "Completed":
        total_revenue += order["order_total"]

Business rule:
Only Completed orders contribute to revenue.
Cancelled and Pending orders are excluded.

### 2.5 Dictionary-Based Grouping

Used to group records by a particular field and calculate totals.

Example:

    customer_revenue = {}

    if customer_name in customer_revenue:
        customer_revenue[customer_name] += order_total
    else:
        customer_revenue[customer_name] = order_total

The dictionary stores each customer's accumulated revenue.

### 2.6 Dictionary Iteration

Used to access grouped results.

Example:

    for customer, revenue in customer_revenue.items():
        print(customer, revenue)

### 2.7 Returning Structured Results

Functions can return dictionaries containing multiple calculated metrics.

Example:

    summary = {
        "total_orders": total_orders,
        "completed_orders": completed_orders,
        "total_revenue": total_revenue
    }

    return summary

## 3. Aggregation Functions Implemented

1. calculate_order_summary()
2. calculate_customer_revenue()
3. calculate_category_revenue()
4. calculate_product_revenue()

## 4. Important Data Engineering Concepts

- Aggregation
- Grouping
- Conditional aggregation
- Revenue calculation
- Business metrics
- Revenue breakdown
- Data summarization

## 5. Business Rules

- All orders are included in total order count.
- Only Completed orders contribute to revenue.
- Cancelled orders are excluded from revenue.
- Pending orders are excluded from revenue.
- Revenue is calculated using order_total.

## 6. Current Learning Status

All four aggregation functions have been implemented
and tested successfully using the E-Commerce dataset.

# Module 6 — Data Report Generation

## 1. What is Report Generation?

Report generation means converting processed data and business metrics into files that can be stored, shared, reviewed, or consumed by other systems.

In this project, we generate four reports:

1. processed_orders.csv
2. processed_orders.json
3. business_summary.json
4. rejected_records.json

## 2. Python Concepts Learned

### 2.1 csv.DictWriter()

Used to write a list of dictionaries into a CSV file.

Example:

```python
writer = csv.DictWriter(file, fieldnames=fieldnames)
writer.writeheader()
writer.writerows(orders)
```

- `DictWriter()` creates a CSV dictionary writer.
- `writeheader()` writes column names.
- `writerows()` writes multiple records.

### 2.2 json.dump()

Used to serialize Python objects and write them into a JSON file.

Example:

```python
json.dump(data, file, indent=4, ensure_ascii=False)
```

- `json.dump()` writes Python data into a JSON file.
- `indent=4` makes JSON readable.
- `ensure_ascii=False` preserves Unicode characters.

### 2.3 pathlib Path

Used to manage file and directory paths.

Concepts:
- `Path()` creates a path object.
- `resolve()` returns an absolute path.
- `parent` accesses the parent directory.
- `/` joins path components.
- `mkdir(parents=True, exist_ok=True)` creates directories when needed.

### 2.4 File Writing

Used the `with open()` context manager to write files.

Example:

```python
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

The context manager automatically closes the file after the block finishes.

### 2.5 Exception Handling During File Writing

Used:

```python
except OSError:
    logger.exception("Failed to generate report")
    raise
```

- `OSError` handles file-system errors.
- `logger.exception()` records the error and traceback.
- `raise` propagates the original exception.

### 2.6 Module Reusability

The report generator reuses business aggregation logic:

```python
business_summary = generate_business_summary(orders, customers)
```

This avoids duplicating aggregation logic inside the report-generation module.

## 3. Report Generation Functions Implemented

1. `generate_processed_orders_csv()`
2. `generate_processed_orders_json()`
3. `generate_business_summary_json()`
4. `generate_rejected_records_json()`

## 4. Reports Generated

### 4.1 processed_orders.csv

Contains enriched order records in CSV format.

### 4.2 processed_orders.json

Contains enriched order records in JSON format.

### 4.3 business_summary.json

Contains:
- Order summary
- Customer revenue
- Category revenue
- Product revenue

### 4.4 rejected_records.json

Contains:
- Invalid customers
- Invalid products
- Invalid orders

## 5. Important Data Engineering Concepts

- Data serialization
- CSV report generation
- JSON report generation
- File-system operations
- Structured output
- Module reusability
- Data-quality reporting
- Exception handling
- Separation of responsibilities

## 6. Current Learning Status

All four report-generation functions have been implemented.

All four report files have been generated successfully using the current E-Commerce datasets.

The rejected-record report was verified and contained:
- Invalid customers: 0
- Invalid products: 0
- Invalid orders: 0

End-to-end integration and testing with deliberately invalid records are still pending.
