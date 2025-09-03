"""
data_cleaning.py
----------------
Cleans the raw e-commerce orders dataset:
  - Parses dates, drops duplicates, fills missing ratings
  - Adds derived columns: Month, DayOfWeek, RevenueAfterDiscount
  - Outputs cleaned CSV to data/processed/
"""

import pandas as pd
import numpy as np
from pathlib import Path

RAW_PATH     = Path(__file__).resolve().parents[1] / "data" / "raw"  / "ecommerce_orders.csv"
CLEAN_PATH   = Path(__file__).resolve().parents[1] / "data" / "processed" / "ecommerce_cleaned.csv"


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} rows, {df.shape[1]} columns")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    print("\n--- Missing values before cleaning ---")
    print(df.isnull().sum()[df.isnull().sum() > 0])

    # 1. Parse dates
    df["OrderDate"] = pd.to_datetime(df["OrderDate"])

    # 2. Drop exact duplicates
    before = len(df)
    df = df.drop_duplicates(subset="OrderID")
    print(f"\nDuplicates removed: {before - len(df)}")

    # 3. Fill missing ratings with median per category
    df["Rating"] = df.groupby("Category")["Rating"].transform(
        lambda x: x.fillna(x.median())
    )

    # 4. Ensure numeric types
    for col in ["UnitPrice", "DiscountAmount", "TotalPrice"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # 5. Remove rows where TotalPrice is zero or negative
    df = df[df["TotalPrice"] > 0]

    # 6. Derived features
    df["Month"]      = df["OrderDate"].dt.month
    df["MonthName"]  = df["OrderDate"].dt.strftime("%b")
    df["DayOfWeek"]  = df["OrderDate"].dt.day_name()
    df["Quarter"]    = df["OrderDate"].dt.quarter
    df["IsWeekend"]  = df["OrderDate"].dt.dayofweek.isin([5, 6]).astype(int)

    # Revenue band
    df["RevenueBand"] = pd.cut(
        df["TotalPrice"],
        bins=[0, 50, 200, 500, 10000],
        labels=["Low (<$50)", "Mid ($50–$200)", "High ($200–$500)", "Premium ($500+)"]
    )

    print(f"\nCleaned dataset: {len(df)} rows")
    print(df.dtypes)
    return df


def save(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"\nSaved cleaned data -> {path}")


if __name__ == "__main__":
    df = load_data(RAW_PATH)
    df = clean(df)
    save(df, CLEAN_PATH)
