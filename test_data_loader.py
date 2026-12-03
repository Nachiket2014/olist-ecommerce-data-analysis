
from pandas.api.types import is_datetime64_any_dtype
from src.data_loader import load_orders

orders = load_orders()

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

print("Order date column types:")

for column in date_columns:
    print(f"{column}: {orders[column].dtype}")

assert all(
    is_datetime64_any_dtype(orders[column])
    for column in date_columns
)

print("\nAll order date columns verified successfully!")
