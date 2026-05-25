from data_pipeline.assets.ingestion import (
    raw_orders,
    raw_customers,
    raw_products
)


def test_raw_orders():

    df = raw_orders()

    assert len(df) > 0

    assert "order_id" in df.columns


def test_raw_customers():

    df = raw_customers()

    assert len(df) > 0

    assert "customer_name" in df.columns


def test_raw_products():

    df = raw_products()

    assert len(df) > 0

    assert "product_name" in df.columns