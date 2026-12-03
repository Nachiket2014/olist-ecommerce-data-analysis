
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def customer_analysis():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")

    customers = pd.read_csv(
        DATA_PATH / "olist_customers_dataset_cleaned.csv"
    )

    # Keep delivered orders
    delivered_orders = orders[
        orders["order_status"] == "delivered"
    ]

    # Add unique customer IDs
    customer_data = delivered_orders.merge(
        customers[["customer_id", "customer_unique_id"]],
        on="customer_id",
        how="left"
    )

    # Count delivered orders per unique customer
    customer_orders = (
        customer_data.groupby("customer_unique_id")
        .agg(order_count=("order_id", "nunique"))
        .reset_index()
    )

    total_customers = len(customer_orders)

    repeat_customers = (
        customer_orders["order_count"] > 1
    ).sum()

    one_time_customers = (
        customer_orders["order_count"] == 1
    ).sum()

    repeat_percentage = (
        repeat_customers / total_customers * 100
    )

    average_orders = customer_orders["order_count"].mean()

    print("\n===== CUSTOMER ANALYSIS =====")
    print(f"Total Customers: {total_customers:,}")
    print(f"One-Time Customers: {one_time_customers:,}")
    print(f"Repeat Customers: {repeat_customers:,}")
    print(f"Repeat Customer Percentage: {repeat_percentage:.2f}%")
    print(f"Average Orders per Customer: {average_orders:.2f}")


if __name__ == "__main__":
    customer_analysis()
