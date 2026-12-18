import pandas as pd

from sqlalchemy import text
from src.database import (
    engine,
    get_customers_table,
    build_upsert_statement
)

# Create a temporary test customer
test_data = pd.DataFrame([
    {
        "customer_id": "ETL-TEST-001",
        "gender": "Female",
        "tenure": 12
    }
])

records = test_data.to_dict(orient="records")

try:
    with engine.connect() as connection:
        transaction = connection.begin()

        try:
            customers = get_customers_table(connection)

            statement = build_upsert_statement(
                customers,
                records
            )

            result = connection.execute(statement)

            print("Test UPSERT executed successfully.")
            print("Rows affected:", result.rowcount)

            # Verify the temporary record inside the transaction
            verification = connection.execute(
                text(
                    "SELECT customer_id, gender, tenure "
                    "FROM customers WHERE customer_id = :customer_id"
                ),
                {"customer_id": "ETL-TEST-001"}
            )

            print("Test record:", verification.fetchone())

        finally:
            transaction.rollback()
            print("Transaction rolled back successfully.")

except Exception as error:
    print("Test failed:", error)
    raise
