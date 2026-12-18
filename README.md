# Telecom Customer Churn Analytics and ETL Automation

## 1. Project Overview

The **Telecom Customer Churn Analytics and ETL Automation** project is a data engineering and analytics project focused on preparing, validating, storing, and analyzing telecommunications customer data.

The project implements an Extract, Transform, Load (ETL) pipeline using Python, Pandas, and MySQL to convert raw customer data into a structured and analysis-ready dataset.

The resulting data is intended to support business analysis, customer retention strategies, and data-driven decision-making.

## 2. Business Problem

Telecommunication companies face customer churn, where customers discontinue their subscriptions or services.

Understanding customer behavior requires reliable, structured, and validated data.

This project addresses the data preparation stage by developing a reusable ETL pipeline that:

- Extracts customer data from CSV files.
- Standardizes column names and categorical values.
- Converts numerical fields into appropriate data types.
- Validates data quality and business rules.
- Stores cleaned data in CSV format.
- Loads customer records into a MySQL database using batch processing and UPSERT operations.

## 3. Project Objectives

- Develop a reusable Python ETL pipeline.
- Apply data cleaning and standardization techniques.
- Implement automated data validation.
- Integrate Python with MySQL.
- Implement batch database loading.
- Prevent duplicate customer records through UPSERT operations.
- Prepare structured data for SQL analysis and Power BI reporting.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL development |
| Pandas | Data manipulation and transformation |
| NumPy | Numerical operations |
| MySQL | Relational database storage |
| SQLAlchemy | Database connectivity and SQL operations |
| PyMySQL | MySQL database driver |
| python-dotenv | Environment variable management |
| Jupyter Notebook | Data exploration and ETL development |
| Git and GitHub | Version control and project hosting |
| Power BI | Planned data visualization |

## 5. Project Architecture

The pipeline follows this workflow:

```text
Raw CSV Dataset
      |
      v
   EXTRACT
      |
      v
  TRANSFORM
      |
      v
   VALIDATE
      |
      v
   LOAD DATA
      |
      +--------------------+
      |                    |
      v                    v
Processed CSV         MySQL Database
                           |
                           v
                    Future SQL Analysis
                           |
                           v
                    Power BI Dashboard
```

## 6. Project Structure

```text
Telecom_Churn_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Telecom_Data_Exploration.ipynb
│   └── 02_ETL_Development.ipynb
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   └── etl.py
│
├── tests/
│   ├── __init__.py
│   ├── test_batch_processing.py
│   ├── test_mysql_batch.py
│   └── test_mysql_loader.py
│
├── sql/
├── powerbi/
├── reports/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 7. Dataset

The project uses the IBM Telco Customer Churn dataset.

The dataset contains:

- 7,043 customer records.
- 21 original data columns.
- Customer demographic information.
- Subscription and service information.
- Contract and payment information.
- Monthly charges, total charges, and churn status.

The raw dataset is not included in this repository. Download it from its original source and place the CSV file at:

```text
data/raw/Telco-Customer-Churn.csv
```

## 8. Installation and Setup

### Prerequisites

Install the following:

- Python 3.10 or later.
- MySQL Server.
- Git.

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Telecom_Churn_Analytics
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create your local `.env` file:

```bash
cp .env.example .env
```

Edit it:

```bash
nano .env
```

Configure your own MySQL credentials:

```text
DB_USER=your_database_username
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=telecom_churn_db
```

**Security:** Never commit your `.env` file or expose database credentials publicly.

### Step 5: Create the MySQL database and table

Run the SQL schema script:

```bash
mysql -u root -p < sql/01_create_database.sql

## 9. Running the ETL Pipeline

After configuring the dataset and MySQL database, run:

```bash
python -m src.etl
```

The pipeline executes the following stages:

1. Extract customer data from the raw CSV file.
2. Standardize column names.
3. Convert `total_charges` into a numeric data type.
4. Standardize categorical values.
5. Execute data validation checks.
6. Save the cleaned dataset to `data/processed/`.
7. Load records into MySQL in batches.

If validation fails, the pipeline stops before loading data.

## 10. Data Validation

The pipeline implements 30 validation checks covering:

- Expected record and column counts.
- Duplicate records.
- Duplicate customer IDs.
- Missing customer IDs.
- Expected missing values in total charges.
- Numeric data types.
- Valid categorical values.
- Numerical business-rule ranges.

The current dataset passes all 30 validation checks.

The 11 missing `total_charges` values are retained because they correspond to customers with zero tenure in the source dataset.

## 11. Database Loading

The MySQL loading process uses:

- SQLAlchemy for database operations.
- PyMySQL for MySQL connectivity.
- Batch processing with a default batch size of 1,000 records.
- MySQL UPSERT operations to update existing customer records rather than creating duplicates.

This makes repeated processing of the same customer records safer.

## 12. Current Project Status

**Implemented:**
- Data exploration.
- Reusable ETL functions.
- Data transformation and standardization.
- 30 automated validation checks.
- CSV output generation.
- MySQL integration.
- Batch loading.
- UPSERT functionality.
- Environment-based database configuration.

**Planned improvements:**
- Automated scheduled ETL execution.
- Expanded SQL business analysis.
- Interactive Power BI dashboard.
- Additional automated tests.
- Monitoring and reporting improvements.

## 13. Future Business Applications

The cleaned dataset can support analysis of:

- Customer churn rates.
- Churn across contract types.
- Customer retention patterns.
- Monthly revenue exposure.
- Service adoption and churn relationships.
- Customer segments requiring retention attention.

## 14. Author

**Wilberforce Opwondo**

GitHub: [Opwondo](https://github.com/Opwondo)

---

*This project is developed as a practical portfolio project demonstrating Python-based ETL development, data validation, relational database integration, and analytics preparation.*
