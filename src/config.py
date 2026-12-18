
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Main project directories
DATA_DIR = PROJECT_ROOT / "data"
SRC_PATH = PROJECT_ROOT / "src"

# Raw data configuration
RAW_DATA_PATH = DATA_DIR / "raw" / "Telco-Customer-Churn.csv"

# Processed data configuration
PROCESSED_DATA_PATH = DATA_DIR / "processed"

PROCESSED_FILE_PATH = (
    PROCESSED_DATA_PATH / "telecom_churn_cleaned.csv"
)
