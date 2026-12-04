"""Functional tests for pricing calculations (F1)."""

import pytest

from app.services.pricing_service import calculate_order_pricing

pytestmark = pytest.mark.functional


def test_pricing_without_discount():
    """Pricing without a coupon discount calculates tax on subtotal."""
    result = calculate_order_pricing(subtotal=100.0, discount_amount=0.0, tax_rate=0.10)
    assert result["taxable_amount"] == 100.0
    assert result["tax_amount"] == 10.0
    assert result["total_amount"] == 110.0


def test_pricing_applies_tax_after_coupon_discount():
    """Tax must be computed on (subtotal - discount_amount), not original subtotal."""
    result = calculate_order_pricing(subtotal=100.0, discount_amount=20.0, tax_rate=0.10)
    assert result["taxable_amount"] == 80.0
    assert result["tax_amount"] == 8.0
    assert result["total_amount"] == 88.0
