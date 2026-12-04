"""Functional tests for order status filtering (F2)."""

import pytest

from app.services.order_service import create_order, list_orders

pytestmark = pytest.mark.functional


def _seed_orders(db_session):
    create_order(db_session, customer_name="Alice", subtotal=50.0, status="pending")
    create_order(db_session, customer_name="Bob", subtotal=75.0, status="shipped")
    create_order(db_session, customer_name="Charlie", subtotal=120.0, status="delivered")


def test_list_all_orders_without_filter(db_session):
    """Listing orders without a status filter returns all orders."""
    _seed_orders(db_session)
    orders = list_orders(db_session)
    assert len(orders) == 3
    assert {order.status for order in orders} == {"pending", "shipped", "delivered"}


def test_filter_orders_by_shipped_status(db_session):
    """Filtering by status='shipped' must return only shipped orders."""
    _seed_orders(db_session)
    shipped_orders = list_orders(db_session, status="shipped")
    assert len(shipped_orders) == 1
    assert all(order.status == "shipped" for order in shipped_orders)
