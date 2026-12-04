"""Functional tests for inventory low-stock classification (F5)."""

import pytest

from app.services.inventory_service import is_low_stock

pytestmark = pytest.mark.functional


def test_low_stock_below_threshold():
    """Stock quantity of 9 is below threshold 10 and is low stock."""
    assert is_low_stock(9) is True


def test_low_stock_at_threshold_boundary():
    """Stock quantity of 10 equals threshold 10 and must be classified as low stock."""
    assert is_low_stock(10) is True


def test_low_stock_above_threshold():
    """Stock quantity of 11 is above threshold 10 and is not low stock."""
    assert is_low_stock(11) is False
