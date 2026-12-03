
import pandas as pd
from pathlib import Path

DATA = Path("data/processed")

print("=" * 55)
print("PROCESSED DATA VERIFICATION")
print("=" * 55)

for file in sorted(DATA.glob("*.csv")):
    df = pd.read_csv(file)

    print(f"\nFile: {file.name}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

# Verify order dates
orders = pd.read_csv(DATA / "orders_cleaned.csv")

print("\nOrder date columns:")
print(orders.dtypes)

# Verify product categories
products = pd.read_csv(DATA / "products_cleaned.csv")

print("\nUnknown product categories:")
print(
    (products["product_category_name"] == "Unknown").sum()
)

# Verify review scores
reviews = pd.read_csv(DATA / "reviews_cleaned.csv")

print("\nReview score distribution:")
print(reviews["review_score"].value_counts().sort_index())

# Verify geolocation
geo = pd.read_csv(DATA / "geolocation_cleaned.csv")

print("\nGeolocation rows:", len(geo))
print(
    "Unique ZIP prefixes:",
    geo["geolocation_zip_code_prefix"].nunique()
)

print("\nVERIFICATION COMPLETED")
