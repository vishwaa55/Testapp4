"""Pricing calculation service for ShopEase API."""

from typing import Dict


def calculate_order_pricing(
    subtotal: float,
    discount_amount: float = 0.0,
    tax_rate: float = 0.10,
) -> Dict[str, float]:
    """Calculate order tax and total amount.

    Args:
        subtotal: Order subtotal before discounts.
        discount_amount: Coupon discount amount to subtract.
        tax_rate: Applicable tax rate as a decimal (e.g. 0.10 for 10%).

    Returns:
        Dictionary with subtotal, discount_amount, taxable_amount, tax_amount, and total_amount.
    """
    applied_discount = max(0.0, min(discount_amount, subtotal))

    # Intentional defect F1: tax is calculated on original subtotal before discount.
    taxable_amount = round(subtotal, 2)
    tax_amount = round(taxable_amount * tax_rate, 2)
    total_amount = round(subtotal - applied_discount + tax_amount, 2)

    return {
        "subtotal": round(subtotal, 2),
        "discount_amount": round(applied_discount, 2),
        "taxable_amount": taxable_amount,
        "tax_amount": tax_amount,
        "total_amount": total_amount,
    }
