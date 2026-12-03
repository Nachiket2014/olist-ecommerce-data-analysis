
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def monthly_sales_analysis():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")
    items = pd.read_csv(
        DATA_PATH / "olist_order_items_dataset_cleaned.csv"
    )

    # Convert purchase timestamp
    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"],
        errors="coerce"
    )

    # Keep delivered orders
    delivered_orders = orders[
        orders["order_status"] == "delivered"
    ]

    # Merge order items with order dates
    sales = items.merge(
        delivered_orders[["order_id", "order_purchase_timestamp"]],
        on="order_id",
        how="inner"
    )

    # Extract month
    sales["month"] = (
        sales["order_purchase_timestamp"].dt.to_period("M")
    )

    # Calculate monthly revenue
    monthly_sales = (
        sales.groupby("month")
        .agg(
            revenue=("price", "sum"),
            orders=("order_id", "nunique")
        )
        .reset_index()
    )

    print("\n===== MONTHLY SALES TREND =====")
    print(monthly_sales.to_string(index=False))


if __name__ == "__main__":
    monthly_sales_analysis()
