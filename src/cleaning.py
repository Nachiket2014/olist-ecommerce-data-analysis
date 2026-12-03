
import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


def load_data(filename):
    """Load a CSV file from the raw data folder."""
    return pd.read_csv(RAW_PATH / filename)


def clean_orders():
    """Clean order data and convert timestamp columns."""

    df = load_data("olist_orders_dataset.csv")

    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

    df.to_csv(PROCESSED_PATH / "orders_cleaned.csv", index=False)

    return df


def clean_products():
    """Handle missing product categories and preserve other missing values."""

    df = load_data("olist_products_dataset.csv")

    df["product_category_name"] = (
        df["product_category_name"].fillna("Unknown")
    )

    df.to_csv(PROCESSED_PATH / "products_cleaned.csv", index=False)

    return df


def clean_reviews():
    """Preserve review scores and handle missing comment fields."""

    df = load_data("olist_order_reviews_dataset.csv")

    df["review_comment_title"] = (
        df["review_comment_title"].fillna("")
    )

    df["review_comment_message"] = (
        df["review_comment_message"].fillna("")
    )

    date_columns = [
        "review_creation_date",
        "review_answer_timestamp"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

    df.to_csv(PROCESSED_PATH / "reviews_cleaned.csv", index=False)

    return df


def clean_geolocation():
    """Create a ZIP-level geolocation lookup."""

    df = load_data("olist_geolocation_dataset.csv")

    df = (
        df.groupby("geolocation_zip_code_prefix", as_index=False)
        .agg({
            "geolocation_lat": "mean",
            "geolocation_lng": "mean",
            "geolocation_city": "first",
            "geolocation_state": "first"
        })
    )

    df.to_csv(PROCESSED_PATH / "geolocation_cleaned.csv", index=False)

    return df


def process_remaining_tables():
    """Copy remaining source tables without unnecessary modifications."""

    files = [
        "olist_customers_dataset.csv",
        "olist_order_items_dataset.csv",
        "olist_order_payments_dataset.csv",
        "olist_sellers_dataset.csv",
        "product_category_name_translation.csv"
    ]

    for filename in files:
        df = load_data(filename)

        output_name = filename.replace(".csv", "_cleaned.csv")

        df.to_csv(PROCESSED_PATH / output_name, index=False)


def run_cleaning_pipeline():
    print("=" * 55)
    print("OLIST DATA CLEANING PIPELINE")
    print("=" * 55)

    orders = clean_orders()
    print("Orders cleaned:", len(orders))

    products = clean_products()
    print("Products cleaned:", len(products))

    reviews = clean_reviews()
    print("Reviews cleaned:", len(reviews))

    geo = clean_geolocation()
    print("Geolocation records after aggregation:", len(geo))

    process_remaining_tables()
    print("Remaining tables processed.")

    print("\nDATA CLEANING COMPLETED")


if __name__ == "__main__":
    run_cleaning_pipeline()
