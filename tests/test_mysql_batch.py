
import pandas as pd

from src.database import engine, load_to_mysql

# Create three artificial test customers
test_data = pd.DataFrame([
    {"customer_id": "BATCH-TEST-001", "gender": "Female", "tenure": 12},
    {"customer_id": "BATCH-TEST-002", "gender": "Male", "tenure": 24},
    {"customer_id": "BATCH-TEST-003", "gender": "Female", "tenure": 36}
])

try:
    with engine.connect() as connection:
        transaction = connection.begin()

        try:
            load_to_mysql(
                test_data,
                batch_size=2,
                connection=connection
            )

        finally:
            transaction.rollback()
            print("Test transaction rolled back.")

except Exception as error:
    print("Batch test failed:", error)
    raise
