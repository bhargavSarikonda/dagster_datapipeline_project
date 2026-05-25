from dagster import asset
import pandas as pd


@asset(group_name="reporting")
def daily_revenue(
    enriched_orders: pd.DataFrame
) -> pd.DataFrame:

    df = enriched_orders.copy()

    df["revenue"] = (
        df["quantity"] * df["unit_price"]
    )

    report = (
        df.groupby("order_date")["revenue"]
        .sum()
        .reset_index()
    )

    return report


@asset(group_name="reporting")
def top_products(
    enriched_orders: pd.DataFrame
) -> pd.DataFrame:

    report = (
        enriched_orders.groupby("product_name")["quantity"]
        .sum()
        .reset_index()
        .sort_values("quantity", ascending=False)
    )

    return report