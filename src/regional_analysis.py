
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def regional_analysis():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")
    items = pd.read_csv(
        DATA_PATH / "olist_order_items_dataset_cleaned.csv"
    )
    customers = pd.read_csv(
        DATA_PATH / "olist_customers_dataset_cleaned.csv"
    )

    # Keep delivered orders only
    delivered = orders[
        orders["order_status"] == "delivered"
    ].copy()

    # Attach actual customer identity and state
    delivered = delivered.merge(
        customers[["customer_id", "customer_unique_id", "customer_state"]],
        on="customer_id",
        how="left"
    )

    # Attach order item details
    delivered_items = delivered.merge(
        items[["order_id", "price"]],
        on="order_id",
        how="inner"
    )

    # Regional performance
    regional = delivered_items.groupby("customer_state").agg(
        total_revenue=("price", "sum"),
        total_items=("price", "count"),
        total_orders=("order_id", "nunique"),
        unique_customers=("customer_unique_id", "nunique")
    ).reset_index()

    regional = regional.sort_values(
        by="total_revenue",
        ascending=False
    )

    print("\n===== REGIONAL ANALYSIS =====")
    print(regional.head(10).to_string(index=False))

    print("\n===== REGIONAL SUMMARY =====")
    print("Total States:", regional["customer_state"].nunique())
    print(
        "Total Unique Customers:",
        delivered["customer_unique_id"].nunique()
    )
    print("Total Delivered Orders:", delivered["order_id"].nunique())
    print(
        "Total Revenue: R$",
        round(delivered_items["price"].sum(), 2)
    )


if __name__ == "__main__":
    regional_analysis()
