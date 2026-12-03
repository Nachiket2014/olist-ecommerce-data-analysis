
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/raw")

csv_files = sorted(DATA_PATH.glob("*.csv"))

print("=" * 60)
print("OLIST DATASET INSPECTION")
print("=" * 60)

print(f"\nTotal CSV files found: {len(csv_files)}")

for file in csv_files:
    df = pd.read_csv(file)

    print("\n" + "=" * 60)
    print(f"FILE: {file.name}")
    print("=" * 60)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print(f"\nDuplicate rows: {df.duplicated().sum()}")

print("\nDATASET INSPECTION COMPLETED")
