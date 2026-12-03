
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def delivery_analysis():

    orders = pd.read_csv(DATA_PATH / "orders_cleaned.csv")

    # Keep delivered orders only
    delivered = orders[
        orders["order_status"] == "delivered"
    ].copy()

    # Convert date columns
    date_columns = [
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        delivered[column] = pd.to_datetime(
            delivered[column],
            errors="coerce"
        )

    # Identify missing delivery dates
    missing_dates = delivered[date_columns].isna().any(axis=1).sum()

    # Remove rows with missing dates for delivery calculations
    delivered = delivered.dropna(subset=date_columns).copy()

    # Calculate delivery performance
    delivered["delivery_days"] = (
        delivered["order_delivered_customer_date"]
        - delivered["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400

    delivered["delay_days"] = (
        delivered["order_delivered_customer_date"]
        - delivered["order_estimated_delivery_date"]
    ).dt.total_seconds() / 86400

    delivered["delivery_month"] = (
        delivered["order_purchase_timestamp"].dt.to_period("M")
    )

    # On-time and late delivery
    on_time = (delivered["delay_days"] <= 0).sum()
    late = (delivered["delay_days"] > 0).sum()

    print("\n===== DELIVERY PERFORMANCE =====")
    print("Delivered Orders:", len(delivered))
    print("Orders with Missing Dates:", missing_dates)

    print(
        "Average Delivery Time:",
        round(delivered["delivery_days"].mean(), 2),
        "days"
    )

    print(
        "Median Delivery Time:",
        round(delivered["delivery_days"].median(), 2),
        "days"
    )

    print(
        "Average Delay:",
        round(delivered["delay_days"].mean(), 2),
        "days"
    )

    print("\n===== ON-TIME VS LATE DELIVERIES =====")
    print("On-Time / Early Deliveries:", on_time)
    print("Late Deliveries:", late)

    print(
        "Late Delivery Percentage:",
        round((late / len(delivered)) * 100, 2),
        "%"
    )

    print("\n===== MONTHLY DELIVERY PERFORMANCE =====")

    monthly = delivered.groupby("delivery_month").agg(
        average_delivery_days=("delivery_days", "mean"),
        average_delay_days=("delay_days", "mean"),
        late_orders=("delay_days", lambda x: (x > 0).sum()),
        total_orders=("order_id", "nunique")
    ).reset_index()

    print(monthly.to_string(index=False))


if __name__ == "__main__":
    delivery_analysis()
