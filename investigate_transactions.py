
import pandas as pd
from pathlib import Path

DATA = Path("data/raw")

payments = pd.read_csv(
    DATA / "olist_order_payments_dataset.csv"
)

items = pd.read_csv(
    DATA / "olist_order_items_dataset.csv"
)

orders = pd.read_csv(
    DATA / "olist_orders_dataset.csv"
)

# 1. Zero payment records
print("\n========== ZERO PAYMENT RECORDS ==========")

zero_payments = payments[payments["payment_value"] == 0]

print("Count:", len(zero_payments))
print(zero_payments.to_string(index=False))

# 2. Payment type distribution
print("\n========== PAYMENT TYPE DISTRIBUTION ==========")

print(
    payments.groupby("payment_type")
    .agg(
        transactions=("order_id", "count"),
        total_payment=("payment_value", "sum")
    )
    .round(2)
)

# 3. Zero freight records
print("\n========== ZERO FREIGHT RECORDS ==========")

zero_freight = items[items["freight_value"] == 0]

print("Count:", len(zero_freight))
print(zero_freight.head(10).to_string(index=False))

# 4. Check associated order statuses
print("\n========== ZERO PAYMENT ORDER STATUS ==========")

zero_payment_orders = zero_payments[["order_id"]].drop_duplicates()

result = zero_payment_orders.merge(
    orders[["order_id", "order_status"]],
    on="order_id",
    how="left"
)

print(result["order_status"].value_counts(dropna=False))

print("\nTRANSACTION INVESTIGATION COMPLETED")
