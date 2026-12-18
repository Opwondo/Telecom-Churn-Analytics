
import logging

import pandas as pd

from src.config import (
    RAW_DATA_PATH,
    PROCESSED_FILE_PATH
)

from src.database import (
    load_to_mysql,
    test_connection
)


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)



def extract_data(file_path):
    """
    Extract raw customer data from a CSV file.
    """

    logger.info("Starting data extraction.")

    try:
        data = pd.read_csv(file_path)

        logger.info(
            "Successfully extracted %s records and %s columns.",
            data.shape[0],
            data.shape[1]
        )

        return data

    except Exception:
        logger.exception("Data extraction failed.")
        raise



def clean_column_names(data):
    """
    Standardize column names into lowercase snake_case.
    """

    data = data.copy()

    data.columns = (
        data.columns
        .str.strip()
        .str.replace(r"([a-z0-9])([A-Z])", r"\1_\2", regex=True)
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    logger.info("Column names standardized.")

    return data



def clean_total_charges(data):
    """
    Convert total_charges to a numeric data type.
    """

    data = data.copy()

    data["total_charges"] = pd.to_numeric(
        data["total_charges"],
        errors="coerce"
    )

    logger.info("Total charges converted to numeric values.")

    return data

def standardize_categories(data):
    """
    Remove leading and trailing whitespace from text columns.
    """

    data = data.copy()

    categorical_columns = data.select_dtypes(
        include="object"
    ).columns

    for column in categorical_columns:
        data[column] = data[column].str.strip()

    logger.info("Categorical values standardized.")

    return data


def transform_data(data):
    """
    Execute all data transformation steps.
    """

    logger.info("Starting data transformation.")

    data = clean_column_names(data)

    data = clean_total_charges(data)

    data = standardize_categories(data)

    logger.info("Data transformation completed.")

    return data



def validate_data(data, expected_rows=7043, expected_missing_total_charges=11):
    """
    Validate the structure, completeness, data types,
    categorical values, and numerical ranges of the dataset.
    """

    validation_results = []

    # 1. Structural validation
    validation_results.append({
        "check": "Expected record count",
        "result": len(data) == expected_rows,
        "details": f"Found {len(data)} records"
    })

    validation_results.append({
        "check": "Expected column count",
        "result": len(data.columns) == 21,
        "details": f"Found {len(data.columns)} columns"
    })

    # 2. Duplicate validation
    duplicate_records = data.duplicated().sum()

    validation_results.append({
        "check": "Duplicate records",
        "result": duplicate_records == 0,
        "details": f"{duplicate_records} duplicates found"
    })

    duplicate_ids = data["customer_id"].duplicated().sum()

    validation_results.append({
        "check": "Duplicate customer IDs",
        "result": duplicate_ids == 0,
        "details": f"{duplicate_ids} duplicates found"
    })

    # 3. Missing value validation
    missing_ids = data["customer_id"].isnull().sum()

    validation_results.append({
        "check": "Missing customer IDs",
        "result": missing_ids == 0,
        "details": f"{missing_ids} missing IDs"
    })

    missing_charges = data["total_charges"].isnull().sum()

    validation_results.append({
        "check": "Missing total charges",
        "result": missing_charges == expected_missing_total_charges,
        "details": (
            f"{missing_charges} missing values "
            f"({expected_missing_total_charges} expected)"
        )
    })

    # 4. Numerical data type validation
    numeric_columns = [
        "senior_citizen",
        "tenure",
        "monthly_charges",
        "total_charges"
    ]

    for column in numeric_columns:
        is_numeric = pd.api.types.is_numeric_dtype(data[column])

        validation_results.append({
            "check": f"{column} numeric dtype",
            "result": is_numeric,
            "details": str(data[column].dtype)
        })

    # 5. Categorical validation
    expected_categories = {
        "gender": ["Female", "Male"],
        "partner": ["Yes", "No"],
        "dependents": ["Yes", "No"],
        "phone_service": ["Yes", "No"],
        "multiple_lines": ["Yes", "No", "No phone service"],
        "internet_service": ["DSL", "Fiber optic", "No"],
        "online_security": ["Yes", "No", "No internet service"],
        "online_backup": ["Yes", "No", "No internet service"],
        "device_protection": ["Yes", "No", "No internet service"],
        "tech_support": ["Yes", "No", "No internet service"],
        "streaming_tv": ["Yes", "No", "No internet service"],
        "streaming_movies": ["Yes", "No", "No internet service"],
        "contract": ["Month-to-month", "One year", "Two year"],
        "paperless_billing": ["Yes", "No"],
        "payment_method": [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ],
        "churn": ["Yes", "No"]
    }

    for column, expected_values in expected_categories.items():

        invalid_values = data.loc[
            ~data[column].isin(expected_values),
            column
        ].unique()

        validation_results.append({
            "check": f"{column} category validation",
            "result": len(invalid_values) == 0,
            "details": f"Invalid values: {list(invalid_values)}"
        })

    # 6. Numerical business-rule validation
    numerical_rules = {
        "senior_citizen": (0, 1),
        "tenure": (0, 72),
        "monthly_charges": (0, float("inf")),
        "total_charges": (0, float("inf"))
    }

    for column, (minimum, maximum) in numerical_rules.items():

        invalid_values = data[
            (data[column] < minimum) |
            (data[column] > maximum)
        ]

        validation_results.append({
            "check": f"{column} range validation",
            "result": len(invalid_values) == 0,
            "details": f"{len(invalid_values)} invalid records found"
        })

    # 7. Return validation report
    validation_report = pd.DataFrame(validation_results)

    return validation_report


def load_to_csv(data, file_path):
    """
    Save the transformed dataset to a CSV file.
    """

    logger.info("Starting CSV loading.")

    try:
        data.to_csv(file_path, index=False)

        logger.info(
            "Successfully saved %s records to %s.",
            len(data),
            file_path
        )

        return file_path

    except Exception:
        logger.exception("CSV loading failed.")
        raise


def run_etl():
    """
    Orchestrate the complete ETL pipeline.
    """
    logger.info("========== ETL PIPELINE STARTED ==========")

    try:
        # 1. EXTRACT
        raw_data = extract_data(RAW_DATA_PATH)

        # 2. TRANSFORM
        transformed_data = transform_data(raw_data)

        # 3. VALIDATE
        validation_report = validate_data(transformed_data)

        print("\nETL VALIDATION REPORT")
        print("=" * 60)
        print(validation_report.to_string(index=False))

        passed_checks = validation_report["result"].sum()
        total_checks = len(validation_report)

        print("\nVALIDATION SUMMARY")
        print("=" * 60)
        print(f"Passed: {passed_checks}/{total_checks}")
        print(f"Failed: {total_checks - passed_checks}/{total_checks}")

        # Stop loading if validation fails
        if not validation_report["result"].all():
            raise ValueError(
                "Data validation failed. Loading has been stopped."
            )

        logger.info("All validation checks passed.")

        # 4. LOAD TO CSV
        csv_path = load_to_csv(
            transformed_data,
            PROCESSED_FILE_PATH
        )

        # 5. LOAD TO MYSQL
        mysql_records = load_to_mysql(transformed_data)

        logger.info("CSV destination: %s", csv_path)
        logger.info(
            "MySQL loading completed: %s records.",
            mysql_records
        )

        logger.info("========== ETL PIPELINE COMPLETED ==========")

        return transformed_data

    except Exception:
        logger.exception("ETL pipeline failed.")
        raise


if __name__ == "__main__":
    run_etl()
