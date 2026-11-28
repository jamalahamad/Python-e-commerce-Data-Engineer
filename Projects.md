Phase 2 — Design our input datasets
Before writing Python code, we need to understand the business data our application will process.

Our e-commerce company has three independent data sources.
1. Customers dataset — customers.csv
Contains customer information.
Field	Data type	Example
customer_id	Integer	101
customer_name	String	John Smith
email	String	john@example.com
city	String	Bengaluru
signup_date	Date	2026-01-15

2. Products dataset — products.json
Contains product catalogue information.
[
    {
        "product_id": 501,
        "product_name": "Laptop",
        "category": "Electronics",
        "unit_price": 50000,
        "stock_quantity": 20
    },
    {
        "product_id": 502,
        "product_name": "Wireless Mouse",
        "category": "Accessories",
        "unit_price": 1000,
        "stock_quantity": 100
    },
    {
        "product_id": 503,
        "product_name": "Keyboard",
        "category": "Accessories",
        "unit_price": 3000,
        "stock_quantity": 50
    },
    {
        "product_id": 504,
        "product_name": "Monitor",
        "category": "Electronics",
        "unit_price": 15000,
        "stock_quantity": 15
    },
    {
        "product_id": 505,
        "product_name": "Headphones",
        "category": "Audio",
        "unit_price": 2500,
        "stock_quantity": 40
    }
]


3. Orders dataset — orders.csv
Contains customer purchases.
Field	Data type	Example
order_id	Integer	1001
customer_id	Integer	101
product_id	Integer	501
quantity	Integer	2
order_date	Date	2026-11-20
order_status	String	Completed

4. Understand the relationships
This is particularly important because we'll use these relationships when joining datasets.
Customers

Primary key: customer_id

One customer can place multiple orders.

customer_id

Orders

Primary key: order_id

Contains customer_id and product_id as references.

product_id

Products

Primary key: product_id

One product can appear in multiple orders.


This is a simplified relational data model. Later, you'll see the same concepts in SQL joins and database relationships.
5. Business rules for our application
Our application will eventually enforce these rules:
Rule	Expected behaviour
Customer ID	Must exist and be unique
Product ID	Must exist and be unique
Order ID	Must exist and be unique
Customer reference	Must match an existing customer
Product reference	Must match an existing product
Quantity	Must be a positive integer
Unit price	Must not be negative
Email	Must have a valid basic email format
Order status	Must be an accepted status
Duplicate order	Must be detected and rejected

We'll deliberately introduce some invalid records later to test our validation logic.

6. Your practical task
Now populate the three files inside your existing data/ directory.
A. customers.csv
Use this sample data:

customer_id,customer_name,email,city,signup_date
101,John Smith,john@example.com,Bengaluru,2026-01-15
102,Sarah Khan,sarah@example.com,Hyderabad,2026-02-10
103,David Miller,david@example.com,Mumbai,2026-03-05
104,Emma Wilson,emma@example.com,Delhi,2026-04-12
105,Michael Brown,michael@example.com,Chennai,2026-05-20
106,Olivia Davis,olivia@example.com,Pune,2026-06-18



B. products.json
Use the five products provided in Section 2.
C. orders.csv

order_id,customer_id,product_id,quantity,order_date,order_status
1001,101,501,1,2026-11-20,Completed
1002,102,502,2,2026-11-20,Completed
1003,103,503,1,2026-11-21,Completed
1004,101,504,1,2026-11-21,Completed
1005,104,505,2,2026-11-22,Completed
1006,105,501,1,2026-11-22,Cancelled
1007,106,502,3,2026-11-23,Completed
1008,102,505,1,2026-11-23,Pending
1009,103,504,2,2026-11-24,Completed
1010,104,503,1,2026-11-24,Completed



7. Document the dataset design
Open README.md and add this section:
## Input Dataset Design

### 1. Customers
Source: data/customers.csv

Contains customer information.
Primary key: customer_id

### 2. Products
Source: data/products.json

Contains product catalogue information.
Primary key: product_id

### 3. Orders
Source: data/orders.csv

Contains customer purchase transactions.
Primary key: order_id

### Relationships

- Orders.customer_id references Customers.customer_id
- Orders.product_id references Products.product_id

### Business Objective

Combine customer, product and order data
to produce processed order datasets and
business performance summaries.


Phase 3 — Module 1: file_reader.py
1. What are we building?
Our application needs to read three input files:
customers.csv

Read using Python's csv module

CSV


products.json

Read using Python's json module

JSON


orders.csv

Read using Python's csv module

CSV


file_reader.py

Reusable functions that return Python data


2. Understand the expected result
When we read a CSV file using csv.DictReader, each row becomes a Python dictionary.

For example, customers.csv:
customer_id,customer_name,email,city,signup_date
101,John Smith,john@example.com,Bengaluru,2026-01-15


Becomes:
{    "customer_id": "101",    "customer_name": "John Smith",    "email": "john@example.com",    "city": "Bengaluru",    "signup_date": "2026-01-15"}



Important: CSV values are initially read as strings. We'll handle type conversion during validation and transformation.
3. First prerequisite — implement logger.py
We'll configure logging once and reuse it throughout the project.

Open logger.py in the project root and add:
import loggingfrom pathlib import Path# Find the root directory of this project.PROJECT_DIR = Path(__file__).resolve().parent# Create the logs directory if it does not exist.LOG_DIR = PROJECT_DIR / "logs"LOG_DIR.mkdir(parents=True, exist_ok=True)# Define the application log file.LOG_FILE = LOG_DIR / "application.log"# Configure logging to write to both terminal and file.logging.basicConfig(    level=logging.INFO,    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",    handlers=[        logging.FileHandler(LOG_FILE, encoding="utf-8"),        logging.StreamHandler()    ])# Create a reusable application logger.logger = logging.getLogger("ECOMMERCE_PROCESSOR")



Why do we need this?

Instead of using print() everywhere, we can use:
logger.info("File reading started")logger.warning("Missing data detected")logger.error("Unable to read file")



These messages will appear in the terminal and logs/application.log.
4. Implement modules/file_reader.py
Open modules/file_reader.py.

Add the following code:
        logger.info(            f"Successfully read {len(records)} records from {filename}"        )        return records    except FileNotFoundError:        logger.error(f"CSV file not found: {file_path}")        raise    except PermissionError:        logger.error(f"Permission denied while reading: {file_path}")        raise    except OSError:        logger.exception(f"File system error while reading: {file_path}")        raisedef read_json_file(filename):    """    Read a JSON file and return its contents as Python data.    Args:        filename: Name of the JSON file.    Returns:        Python data created from the JSON content.    """    # Build the complete file path.    file_path = DATA_DIR / filename    logger.info(f"Reading JSON file: {file_path}")    try:        # Open and read the JSON file.        with open(file_path, "r", encoding="utf-8") as file:            # Convert JSON content into Python objects.            records = json.load(file)        logger.info(f"Successfully read JSON file: {filename}")        return records    except FileNotFoundError:        logger.error(f"JSON file not found: {file_path}")        raise    except json.JSONDecodeError:        logger.exception(f"Invalid JSON format in file: {filename}")        raise    except PermissionError:        logger.error(f"Permission denied while reading: {file_path}")        raise    except OSError:        logger.exception(f"File system error while reading: {file_path}")        raise



5. Understand the important Python concepts
Code	What it does
Path(__file__)	Refers to the current Python file
.resolve()	Gets its absolute path
.parent.parent	Moves from modules/ to the project root
csv.DictReader()	Reads CSV rows as dictionaries
json.load()	Converts JSON file contents into Python objects
with open()	Manages file opening and closing
raise	Propagates the original exception
logger.exception()	Logs an error with exception traceback

Why are we using Path(__file__) instead of a relative path?
Suppose you execute the application from a different working directory.

A simple path such as:
DATA_DIR = Path("data")



depends on where you run the command.

But:
PROJECT_DIR = Path(__file__).resolve().parent.parentDATA_DIR = PROJECT_DIR / "data"



builds the data path based on the actual location of file_reader.py.

This makes our file reader more reliable.
6. Create a temporary test file
In your project root, create:
test_file_reader.py


Add:
from modules.file_reader import read_csv_file, read_json_file# Read the customer dataset.customers = read_csv_file("customers.csv")# Read the product dataset.products = read_json_file("products.json")# Read the order dataset.orders = read_csv_file("orders.csv")# Display the results.print("\nCUSTOMER DATA")print("Total customers:", len(customers))print("First customer:", customers[0])print("\nPRODUCT DATA")print("Total products:", len(products))print("First product:", products[0])print("\nORDER DATA")print("Total orders:", len(orders))print("First order:", orders[0])



7. Execute the test
Open the terminal in your ecommerceproject root directory.

Activate your existing virtual environment using the relative path appropriate to your folder location. If the folder is directly inside AzureDataEngineering, use:
source ../01_Python/.venv/bin/activate


Then execute:
python test_file_reader.py


Expected counts:
Customers6

Products5

Orders10


Your actual first records should match the datasets you created.