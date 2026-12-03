
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")

def load_orders():
    df = pd.read_csv(DATA_PATH / "orders_cleaned.csv")

    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    return df
