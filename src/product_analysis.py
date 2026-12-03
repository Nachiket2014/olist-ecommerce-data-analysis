
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def product_analysis():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")

    items = pd.read_csv(
        DATA_PATH / "olist_order_items_dataset_cleaned.csv"
    )

    products = pd.read_csv(
        DATA_PATH / "products_cleaned.csv"
    )

    translation = pd.read_csv(
        DATA_PATH / "product_category_name_translation_cleaned.csv"
    )

    # Keep delivered orders
    delivered_orders = orders[
        orders["order_status"] == "delivered"
    ][["order_id"]]

    # Connect items with delivered orders
    sales = items.merge(
        delivered_orders,
        on="order_id",
        how="inner"
    )

    # Add product information
    sales = sales.merge(
        products[["product_id", "product_category_name"]],
        on="product_id",
        how="left"
    )

    # Translate category names
    sales = sales.merge(
        translation,
        on="product_category_name",
        how="left"
    )

    sales["product_category_name_english"] = (
        sales["product_category_name_english"]
        .fillna("Unknown")
    )

    # Product performance
    product_summary = (
        sales.groupby(
            ["product_id", "product_category_name_english"]
        )
        .agg(
            revenue=("price", "sum"),
            items_sold=("order_item_id", "count"),
            orders=("order_id", "nunique")
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
    )

    print("\n===== TOP 10 PRODUCTS BY REVENUE =====")
    print(product_summary.head(10).to_string(index=False))

    print("\n===== TOP 10 PRODUCTS BY ITEMS SOLD =====")

    top_selling = product_summary.sort_values(
        "items_sold", ascending=False
    )

    print(top_selling.head(10).to_string(index=False))

    print("\n===== PRODUCT SUMMARY =====")
    print("Unique Products Sold:", sales["product_id"].nunique())
    print("Total Items Sold:", len(sales))
    print("Total Product Revenue: R$", round(sales["price"].sum(), 2))


if __name__ == "__main__":
    product_analysis()
