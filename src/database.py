import os

from contextlib import nullcontext
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, MetaData, Table
from sqlalchemy.dialects.mysql import insert as mysql_insert
from sqlalchemy.engine import URL

from src.config import PROJECT_ROOT

# Load environment variables from the project root
ENV_FILE = PROJECT_ROOT / ".env"
load_dotenv(dotenv_path=ENV_FILE)

# Database configuration
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Validate required database configuration
required_variables = {
    "DB_USER": DB_USER,
    "DB_PASSWORD": DB_PASSWORD,
    "DB_HOST": DB_HOST,
    "DB_PORT": DB_PORT,
    "DB_NAME": DB_NAME
}

missing_variables = [
    name for name, value in required_variables.items()
    if not value
]

if missing_variables:
    raise ValueError(
        f"Missing database environment variables: {', '.join(missing_variables)}"
    )

DB_PORT = int(DB_PORT)

DB_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)


# Create SQLAlchemy database engine
engine = create_engine(
    DB_URL,
    pool_pre_ping=True
)


def get_customers_table(connection):
    metadata = MetaData()

    customers = Table(
        "customers",
        metadata,
        autoload_with=connection
    )

    return customers


def build_upsert_statement(customers, records):
    insert_statement = mysql_insert(customers).values(records)

    update_values = {
        column: insert_statement.inserted[column]
        for column in records[0].keys()
        if column != "customer_id"
    }

    upsert_statement = insert_statement.on_duplicate_key_update(
        **update_values
    )

    return upsert_statement




def load_to_mysql(data, batch_size=1000, connection=None):
    records = (
    data.astype(object)
    .where(data.notna(), None)
    .to_dict(orient="records")
    )

    if not records:
        print("No records to load.")
        return 0

    total_records = len(records)

    transaction = (
        engine.begin()
        if connection is None
        else nullcontext(connection)
    )

    with transaction as active_connection:
        customers = get_customers_table(active_connection)

        for start in range(0, total_records, batch_size):
            batch = records[start:start + batch_size]

            statement = build_upsert_statement(
                customers,
                batch
            )

            active_connection.execute(statement)

            print(f"Processed {len(batch)} records.")

    print(
        f"Successfully processed {total_records} customer records."
    )

    return total_records



def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT DATABASE(), VERSION()")
            )

            database_name, mysql_version = result.fetchone()

            print("Database connection successful!")
            print("Connected database:", database_name)
            print("MySQL version:", mysql_version)

    except Exception as error:
        print("Database connection failed!")
        print("Error:", error)
        raise
