from data_pipeline.assets.ingestion import (
    raw_orders,
    raw_customers,
    raw_products
)

from data_pipeline.assets.transformation import (
    cleaned_orders,
    enriched_orders
)

from data_pipeline.assets.reporting import (
    daily_revenue,
    top_products
)


def test_daily_revenue():

    orders = raw_orders()

    cleaned = cleaned_orders(orders)

    customers = raw_customers()

    products = raw_products()

    enriched = enriched_orders(
        cleaned,
        products,
        customers
    )

    revenue = daily_revenue(enriched)

    assert len(revenue) > 0

    assert "revenue" in revenue.columns


def test_top_products():

    orders = raw_orders()

    cleaned = cleaned_orders(orders)

    customers = raw_customers()

    products = raw_products()

    enriched = enriched_orders(
        cleaned,
        products,
        customers
    )

    report = top_products(enriched)

    assert len(report) > 0

    assert "product_name" in report.columns