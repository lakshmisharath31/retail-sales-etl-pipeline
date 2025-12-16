from pathlib import Path
import pandas as pd

# --------- Paths ---------

# project_root = .../retail_sales_etl_pipeline
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# data/staging -> where extract.py saved the raw copy
STAGING_DIR = PROJECT_ROOT / "data" / "staging"

# data/processed -> where we will save the cleaned data
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# --------- Helper functions ---------

def load_staging(filename: str) -> pd.DataFrame:
    """
    Load the staging CSV file into a DataFrame.
    """
    file_path = STAGING_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Staging file not found: {file_path}")

    df = pd.read_csv(file_path)
    return df

def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardize the retail sales data.

    Steps:
    1. Convert 'date' to datetime and fix invalid dates.
    2. Clean 'product' text (spaces, case).
    3. Convert 'price' and 'quantity' to numeric.
    4. Drop rows with missing or invalid key values.
    5. Add 'total_sales' = price * quantity.
    """

    df_clean = df.copy()

    # 1. Date cleanup: parse dates, coerce bad ones to NaT, then fill with most common date
    df_clean["date"] = pd.to_datetime(df_clean["date"], errors="coerce")

    if df_clean["date"].notna().any():
        most_common_date = df_clean["date"].mode()[0]
        df_clean["date"] = df_clean["date"].fillna(most_common_date)


    # 2. Product cleanup: strip spaces and normalize case
    df_clean["product"] = (
        df_clean["product"]
        .astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

     # 3. Numeric cleanup: make price & quantity numeric, bad values -> NaN
    df_clean["price"] = pd.to_numeric(df_clean["price"], errors="coerce")
    df_clean["quantity"] = pd.to_numeric(df_clean["quantity"], errors="coerce")

      # 4. Drop rows where key fields are missing or not positive
    df_clean = df_clean.dropna(subset=["date", "product", "price", "quantity"])
    df_clean = df_clean[(df_clean["price"] > 0) & (df_clean["quantity"] > 0)]


    # 5. Add total_sales column
    df_clean["total_sales"] = df_clean["price"] * df_clean["quantity"]

     # Optional: sort for nicer viewing
    df_clean = df_clean.sort_values(["date", "product"]).reset_index(drop=True)

    return df_clean

def save_processed(df: pd.DataFrame, filename: str) -> Path:
    """
    Save the cleaned DataFrame into data/processed as a CSV.
    """
    out_path = PROCESSED_DIR / filename
    df.to_csv(out_path, index=False)
    return out_path


# --------- Script entry point ---------

def main() -> None:
    """
    Orchestrate the transform step:
    1. Load staging file.
    2. Clean data.
    3. Save cleaned file to data/processed.
    """
    staging_filename = "retail_sales_staging.csv"
    processed_filename = "retail_sales_cleaned.csv"

    print(f"Loading staging data from: {STAGING_DIR / staging_filename}")
    df_stage = load_staging(staging_filename)

    print(f" Rows before cleaning: {len(df_stage)}")
    df_clean = clean_sales_data(df_stage)
    print(f"🧹 Rows after cleaning:  {len(df_clean)}")

    out_path = save_processed(df_clean, processed_filename)
    print(f"Saved cleaned data to: {out_path}")
    print("\nPreview of cleaned data:")
    print(df_clean.head())


if __name__ == "__main__":
    main()
