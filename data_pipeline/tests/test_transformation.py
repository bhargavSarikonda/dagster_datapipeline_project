from data_pipeline.assets.ingestion import (
    raw_orders,
    raw_customers,
    raw_products
)

from data_pipeline.assets.transformation import (
    cleaned_orders,
    enriched_orders
)


def test_cleaned_orders():

    raw_df = raw_orders()

    cleaned_df = cleaned_orders(raw_df)

    assert len(cleaned_df) > 0

    assert "cancelled" not in cleaned_df["status"].values


def test_enriched_orders():

    orders = raw_orders()

    cleaned = cleaned_orders(orders)

    customers = raw_customers()

    products = raw_products()

    enriched = enriched_orders(
        cleaned,
        products,
        customers
    )

    assert len(enriched) > 0

    assert "product_name" in enriched.columns

    assert "customer_name" in enriched.columns