
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/raw")

# 1. Order status and missing timestamps
orders = pd.read_csv(DATA_PATH / "olist_orders_dataset.csv")

print("\n========== ORDER STATUS ==========")
print(orders["order_status"].value_counts(dropna=False))

date_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

print("\n========== MISSING DATES BY ORDER STATUS ==========")
for column in date_columns:
    print(f"\n{column}")
    print(
        orders.groupby("order_status")[column]
        .apply(lambda x: x.isna().sum())
    )

# 2. Product missing values
products = pd.read_csv(DATA_PATH / "olist_products_dataset.csv")

print("\n========== PRODUCT MISSING VALUES ==========")
print(products.isnull().sum())
print("\nProducts with missing category:")
print(products["product_category_name"].isna().sum())

# 3. Review comment availability
reviews = pd.read_csv(DATA_PATH / "olist_order_reviews_dataset.csv")

print("\n========== REVIEW ANALYSIS ==========")
print("Total reviews:", len(reviews))
print("Missing review titles:", reviews["review_comment_title"].isna().sum())
print("Missing review messages:", reviews["review_comment_message"].isna().sum())
print("\nReview score distribution:")
print(reviews["review_score"].value_counts().sort_index())

# 4. Geolocation duplicate investigation
geo = pd.read_csv(DATA_PATH / "olist_geolocation_dataset.csv")

print("\n========== GEOLOCATION ANALYSIS ==========")
print("Total rows:", len(geo))
print("Exact duplicate rows:", geo.duplicated().sum())
print(
    "Unique ZIP prefixes:",
    geo["geolocation_zip_code_prefix"].nunique()
)
print(
    "Duplicate ZIP prefixes:",
    geo["geolocation_zip_code_prefix"].duplicated().sum()
)

print("\nDATA QUALITY INVESTIGATION COMPLETED")
