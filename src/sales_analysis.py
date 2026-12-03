import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def sales_overview():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")
    items = pd.read_csv(DATA_PATH / "olist_order_items_dataset_cleaned.csv")

    # Keep only delivered orders
    delivered_orders = orders[
        orders["order_status"] == "delivered"
    ]

    # Connect order items with delivered orders
    sales = items.merge(
        delivered_orders[["order_id"]],
        on="order_id",
        how="inner"
    )

    # Calculate KPIs
    total_revenue = sales["price"].sum()
    total_orders = sales["order_id"].nunique()
    total_items = len(sales)
    average_order_value = total_revenue / total_orders

    print("\n===== SALES OVERVIEW =====")
    print(f"Total Revenue: R$ {total_revenue:,.2f}")
    print(f"Total Orders: {total_orders:,}")
    print(f"Total Items Sold: {total_items:,}")
    print(f"Average Order Value: R$ {average_order_value:,.2f}")


if __name__ == "__main__":
    sales_overview()