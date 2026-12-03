
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def payment_analysis():

    payments = pd.read_csv(
        DATA_PATH / "olist_order_payments_dataset_cleaned.csv"
    )

    # Payment method summary
    payment_summary = (
        payments.groupby("payment_type")
        .agg(
            total_payment=("payment_value", "sum"),
            transactions=("payment_type", "count"),
            unique_orders=("order_id", "nunique"),
            average_payment=("payment_value", "mean")
        )
        .reset_index()
        .sort_values("total_payment", ascending=False)
    )

    print("\n===== PAYMENT METHOD ANALYSIS =====")
    print(payment_summary.to_string(index=False))

    print("\n===== PAYMENT DATA CHECK =====")
    print(f"Total payment records: {len(payments):,}")
    print(f"Zero-value records: {(payments['payment_value'] == 0).sum():,}")
    print(f"Total payment value: R$ {payments['payment_value'].sum():,.2f}")


if __name__ == "__main__":
    payment_analysis()
