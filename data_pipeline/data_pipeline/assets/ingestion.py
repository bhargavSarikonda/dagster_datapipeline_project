from dagster import asset
import pandas as pd


@asset(group_name="ingestion")
def raw_orders() -> pd.DataFrame:

    return pd.read_csv(
        "C:\Dagster_learning\data_pipeline\data\orders.csv"
    )


@asset(group_name="ingestion")
def raw_customers() -> pd.DataFrame:

    return pd.read_csv(
        "C:\Dagster_learning\data_pipeline\data\customers.csv"
    )


@asset(group_name="ingestion")
def raw_products() -> pd.DataFrame:

    return pd.read_csv(
        "C:\Dagster_learning\data_pipeline\data\products.csv"
    )