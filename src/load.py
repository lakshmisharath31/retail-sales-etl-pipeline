from pathlib import Path
import os
import sqlite3

import pandas as pd
from dotenv import load_dotenv

# -------------------------
# 0. Load environment vars
# -------------------------
load_dotenv()  # load key-value pairs from .env file


# -------------------------
# 1. Paths & config
# -------------------------
# /.../retail_sales_etl_pipeline
PROJECT_ROOT = Path(__file__).resolve().parents[1]


# Where the cleaned CSV lives
# Uses .env value if set, otherwise defaults to "data/processed"
PROCESSED_DATA_DIR = PROJECT_ROOT / os.getenv("PROCESSED_DATA_DIR", "data/processed")

# The SQLite database file name.
# If .env has no DB_NAME → fallback = retail.db.
DB_NAME = os.getenv("DB_NAME", "retail.db")

#Full file path to SQLite database.
DB_PATH = PROJECT_ROOT / DB_NAME

#The SQLite table name into which the CSV will be loaded.
TABLE_NAME = "retail_sales"

#Main function that loads CSV → SQLite
def load_cleaned_csv_to_sqlite(csv_filename: str, db_path: Path, table_name: str) -> None:
        csv_path = PROCESSED_DATA_DIR / csv_filename  #Full file path to cleaned CSV.

        #Protects the script — stops if CSV is missing.
        if not csv_path.exists():
           raise FileNotFoundError(f"Processed CSV not found: {csv_path}")
        
        #Loads CSV into a pandas DataFrame (df).
        print(f"Reading cleaned data from: {csv_path}")
        df = pd.read_csv(csv_path)

        #Creates the SQLite database if not present.
        #Opens connection to insert data.

        print(f"Connecting to SQLite database at: {db_path}")
        conn = sqlite3.connect(db_path)


        try:
           # to_sql creates the table if it doesn't exist
           # if_exists="replace" overwrites the data each run (good for ETL demos)
           df.to_sql(table_name, conn, if_exists="replace", index=False)
           conn.commit()

           print(f"Loaded {len(df)} rows into table '{table_name}'.")
        finally:
           conn.close()
           print("SQLite connection closed.")


# -------------------------
# 3. Optional: quick preview helper
# -------------------------

def preview_rows(db_path: Path, table_name: str, n: int = 5) -> None:
    """
    Print the first N rows from the given table
    so you can verify that the load worked.
    """
    conn = sqlite3.connect(db_path)

    try:
        query = f"SELECT * FROM {table_name} LIMIT ?"
        preview_df = pd.read_sql_query(query, conn, params=(n,))
        print("\nPreview of rows from SQLite:")
        print(preview_df)
    finally:
        conn.close()


# -------------------------
# 4. Script entry point
# -------------------------

def main() -> None:
    csv_filename = "retail_sales_cleaned.csv"
    load_cleaned_csv_to_sqlite(csv_filename, DB_PATH, TABLE_NAME)
    preview_rows(DB_PATH, TABLE_NAME, n=5)


if __name__ == "__main__":
    main()
