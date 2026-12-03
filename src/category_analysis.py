
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def category_analysis():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")

    items = pd.read_csv(
        DATA_PATH / "olist_order_items_dataset_cleaned.csv"
    )

    products = pd.read_csv(DATA_PATH / "products_cleaned.csv")

    translation = pd.read_csv(
        DATA_PATH / "product_category_name_translation_cleaned.csv"
    )

    # Keep delivered orders
    delivered_orders = orders[
        orders["order_status"] == "delivered"
    ][["order_id"]]

    # Connect items to delivered orders
    sales = items.merge(
        delivered_orders,
        on="order_id",
        how="inner"
    )

    # Connect items to products
    sales = sales.merge(
        products[["product_id", "product_category_name"]],
        on="product_id",
        how="left"
    )

    # Add English category names
    sales = sales.merge(
        translation,
        on="product_category_name",
        how="left"
    )

    # Fill missing category labels
    sales["product_category_name_english"] = (
        sales["product_category_name_english"]
        .fillna("Unknown")
    )

    # Category performance
    category_summary = (
        sales.groupby("product_category_name_english")
        .agg(
            revenue=("price", "sum"),
            items_sold=("order_item_id", "count"),
            orders=("order_id", "nunique")
        )
        .sort_values("revenue", ascending=False)
        .reset_index()
    )

    print("\n===== TOP 15 PRODUCT CATEGORIES =====")
    print(category_summary.head(15).to_string(index=False))


if __name__ == "__main__":
    category_analysis()
