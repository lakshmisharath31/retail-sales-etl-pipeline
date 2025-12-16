# Retail Sales ETL Pipeline (Python)

A production-style **ETL (Extract, Transform, Load) pipeline** built using Python.  
This project demonstrates how raw retail sales data is ingested, cleaned, transformed, and loaded into a relational database using industry best practices.

---

##  Project Overview

This pipeline processes raw retail sales CSV data through a complete ETL workflow:

1. **Extract** raw data from CSV files  
2. **Transform** the data by cleaning, validating, and enriching it  
3. **Load** the processed data into an SQLite database  
4. **Log** every step for traceability and debugging  

This project mirrors **real-world data engineering pipelines**.

---

## 📁 Project Structure

retail_sales_etl_pipeline/
├── data/
│ ├── raw/ # Raw input CSV files
│ ├── staging/ # Extracted (unchanged) data
│ └── processed/ # Cleaned and transformed data
├── logs/ # Pipeline logs
├── src/
│ ├── extract.py # Extract raw data
│ ├── transform.py # Clean and transform data
│ ├── load.py # Load data into SQLite
│ ├── pipeline.py # Orchestrates the ETL workflow
│ └── logger_config.py # Central logging configuration
├── .env # Environment variables (ignored)
├── .gitignore # Git ignore rules
├── requirements.txt # Python dependencies
├── retaildb # SQLite database file (ignored)
└── README.md


---

##  ETL Workflow

### 1️ Extract
- Reads CSV files from `data/raw`
- Validates file existence
- Saves extracted data to `data/staging`

### 2️ Transform
- Removes duplicate records
- Handles missing or invalid values
- Normalizes date formats
- Adds calculated fields (`total_sales`)
- Saves cleaned data to `data/processed`

### 3️ Load
- Loads cleaned data into an SQLite database
- Creates tables automatically if not present
- Verifies inserted records

---

##  Sample Output

| date       | product  | price | quantity | total_sales |
|------------|----------|-------|----------|-------------|
| 2024-01-01 | Milk     | 3.50  | 2        | 7.00        |
| 2024-01-09 | Eggs     | 4.25  | 12       | 51.00       |

---

##  Logging

- Centralized logging using Python’s `logging` module
- Logs written to `logs/pipeline.log`
- Includes timestamps, log level, and pipeline step names

Example:

2025-12-16 08:03:22 | INFO | pipeline | Pipeline completed successfully!

---

##  Configuration

Environment variables are managed using a `.env` file (not committed to Git).

Example:
```env
RAW_DATA_DIR=data/raw
STAGING_DATA_DIR=data/staging
PROCESSED_DATA_DIR=data/processed
DB_PATH=retaildb

---

▶ How to Run the Pipeline:

1️ Create virtual environment
python3 -m venv venv
source venv/bin/activate

2️ Install dependencies
pip install -r requirements.txt

3️ Run the pipeline
python src/pipeline.py

---

Tech Stack:

.Python 3
.Pandas
.SQLite
.python-dotenv
.pathlib
.logging

---

## Why This Project Matters

This project demonstrates core data engineering skills used in real-world pipelines:
- Designing modular ETL components
- Handling raw → staging → processed data flows
- Implementing logging for observability
- Managing configuration with environment variables
- Loading analytical data into a relational database

It reflects how production ETL jobs are structured in analytics and data platforms.

---

##  Key Features

- Modular ETL design (Extract / Transform / Load separation)
- Environment-based configuration using `.env`
- Centralized logging with timestamps and severity levels
- Automatic directory creation
- SQLite database integration
- Re-runnable and idempotent pipeline

---

Future Enhancements:

.PostgreSQL support
.Cloud storage (AWS S3)
.Airflow orchestration
.Dockerization
.Unit testing

---


