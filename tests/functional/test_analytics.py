"""Functional tests for order analytics (F4)."""

import pytest

from app.services.analytics_service import compute_order_analytics
from app.services.order_service import create_order

pytestmark = pytest.mark.functional


def test_analytics_with_orders(db_session):
    """Analytics accurately computes completion rate when orders exist."""
    create_order(db_session, customer_name="Alice", subtotal=100.0, status="delivered")
    create_order(db_session, customer_name="Bob", subtotal=50.0, status="pending")

    summary = compute_order_analytics(db_session)
    assert summary["total_orders"] == 2
    assert summary["delivered_orders"] == 1
    assert summary["completion_rate"] == 0.5


def test_analytics_empty_dataset_returns_zero_metrics(db_session):
    """Analytics must return zero-valued metrics when there are no orders."""
    summary = compute_order_analytics(db_session)
    assert summary == {
        "total_orders": 0,
        "delivered_orders": 0,
        "completion_rate": 0.0,
        "total_revenue": 0.0,
    }
