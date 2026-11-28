

import logging
from pathlib import Path

# Find the root directory of this project.
PROJECT_DIR = Path(__file__).resolve().parent

# Create the logs directory if it does not exist.
LOG_DIR = PROJECT_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Define the application log file.
LOG_FILE = LOG_DIR / "application.log"

# Configure logging to write to both terminal and file.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# Create a reusable application logger.
logger = logging.getLogger("ECOMMERCE_PROCESSOR")