
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def seller_analysis():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")

    items = pd.read_csv(
        DATA_PATH / "olist_order_items_dataset_cleaned.csv"
    )

    # Keep delivered orders
    delivered_orders = orders[
        orders["order_status"] == "delivered"
    ][["order_id"]]

    # Connect order items with delivered orders
    sales = items.merge(
        delivered_orders,
        on="order_id",
        how="inner"
    )

    # Calculate seller performance
    seller_summary = (
        sales.groupby("seller_id")
        .agg(
            revenue=("price", "sum"),
            items_sold=("order_item_id", "count"),
            orders=("order_id", "nunique")
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
    )

    print("\n===== SELLER PERFORMANCE =====")
    print(f"Total Active Sellers: {len(seller_summary):,}")

    print("\n===== TOP 10 SELLERS BY REVENUE =====")
    print(seller_summary.head(10).to_string(index=False))


if __name__ == "__main__":
    seller_analysis()
