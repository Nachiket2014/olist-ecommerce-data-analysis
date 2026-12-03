
import pandas as pd
from pathlib import Path

DATA = Path("data/raw")

# 1. Delivered orders with missing dates
orders = pd.read_csv(DATA / "olist_orders_dataset.csv")

print("\n========== DELIVERED ORDERS WITH MISSING DATES ==========")

delivered = orders[orders["order_status"] == "delivered"]

date_cols = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

print(delivered[date_cols].isnull().sum())

print("\n========== DELIVERED ORDERS MISSING APPROVAL DATE ==========")
print(
    delivered[delivered["order_approved_at"].isnull()]
    [["order_id", "order_purchase_timestamp",
      "order_delivered_customer_date"]]
)

# 2. Products with missing attributes
products = pd.read_csv(DATA / "olist_products_dataset.csv")

print("\n========== PRODUCTS WITH MISSING ATTRIBUTES ==========")

missing_products = products[products.isnull().any(axis=1)]

print("Products affected:", len(missing_products))
print(missing_products.head(10).to_string(index=False))

print("\nMissing values by product:")
print(missing_products.isnull().sum())

# 3. Check negative and zero business values
items = pd.read_csv(DATA / "olist_order_items_dataset.csv")
payments = pd.read_csv(DATA / "olist_order_payments_dataset.csv")

print("\n========== ORDER ITEM VALUE CHECK ==========")
print("Zero prices:", (items["price"] == 0).sum())
print("Negative prices:", (items["price"] < 0).sum())
print("Zero freight:", (items["freight_value"] == 0).sum())
print("Negative freight:", (items["freight_value"] < 0).sum())

print("\n========== PAYMENT VALUE CHECK ==========")
print("Zero payments:", (payments["payment_value"] == 0).sum())
print("Negative payments:", (payments["payment_value"] < 0).sum())

print("\nDEEP DATA QUALITY CHECK COMPLETED")
