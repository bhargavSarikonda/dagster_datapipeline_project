from dagster import asset
import pandas as pd


@asset(group_name="transformation")
def cleaned_orders(
    raw_orders: pd.DataFrame
) -> pd.DataFrame:

    df = raw_orders.copy()

    df = df.dropna()

    df = df[df["status"] != "cancelled"]

    return df


@asset(group_name="transformation")
def enriched_orders(
    cleaned_orders: pd.DataFrame,
    raw_products: pd.DataFrame,
    raw_customers: pd.DataFrame
) -> pd.DataFrame:

    df = cleaned_orders.merge(
        raw_products,
        on="product_id",
        how="left"
    )

    df = df.merge(
        raw_customers,
        on="customer_id",
        how="left"
    )

    return df