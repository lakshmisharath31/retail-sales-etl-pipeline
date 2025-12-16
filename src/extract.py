from pathlib import Path
from typing import Optional

import os
import pandas as pd
from dotenv import load_dotenv # type: ignore

# Load environment variables from .env (for DB / cloud later
load_dotenv()

# ---- Paths ----

# project_root = .../retail_sales_etl_pipeline
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# data/raw  -> where you will drop the original CSV
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# data/staging -> where we save extracted (unchanged) data

STAGING_DATA_DIR = PROJECT_ROOT / "data" / "staging"

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
STAGING_DATA_DIR.mkdir(parents=True, exist_ok=True)

# def read_csv_from_raw(filename):
 #   file_path = RAW_DATA_DIR/filename
 #   df=pd.read_csv(file_path)
 #   return df

#def read_csv_from_raw(filename: str, *, dtype: Optional[dict] = None) -> pd.DataFrame:

#Read a CSV file from data/raw into a pandas DataFrame.
def read_csv_from_raw(filename):
    file_path=RAW_DATA_DIR/filename
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    df=pd.read_csv(file_path)
    return df    

#Save the extracted DataFrame into data/staging as a CSV.
def save_to_staging(df,filename):
    out_path=STAGING_DATA_DIR/filename
    df.to_csv(out_path,index=False)    
    return out_path

"""
    1. Read 'retail_sales.csv' from data/raw
    2. Show basic info
    3. Save a copy into data/staging
    """

def main():
    source_filename = list(RAW_DATA_DIR.glob("*.csv"))

    print(f"Reading raw data from: {RAW_DATA_DIR / source_filename[0]}")
    df_raw = read_csv_from_raw(source_filename[0])

    print(f"Loaded {len(df_raw)} rows and {len(df_raw.columns)} columns")
    print("Columns:", list(df_raw.columns))

    staging_file = save_to_staging(df_raw, "retail_sales_staging.csv")
    print(f"Saved staging data to: {staging_file}")

if __name__ == "__main__":
    
    #df = read_csv_from_raw("retail_sales.csv")
    #print(df.head())
    main()

