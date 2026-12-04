"""Inventory classification service for ShopEase API."""

from typing import Optional

from sqlalchemy.orm import Session

from app.models import Product

LOW_STOCK_THRESHOLD = 10


def is_low_stock(stock_quantity: int, threshold: int = LOW_STOCK_THRESHOLD) -> bool:
    """Return True if stock_quantity is considered low stock."""
    # Intentional defect F5: uses strict '<' instead of '<=' at the threshold boundary.
    return stock_quantity < threshold


def get_inventory_status(db: Session, product_id: int) -> Optional[dict]:
    """Return inventory status details for a product."""
    product = db.query(Product).filter(Product.id == product_id).first()
    if product is None:
        return None
    return {
        "product_id": product.id,
        "name": product.name,
        "stock_quantity": product.stock_quantity,
        "low_stock": is_low_stock(product.stock_quantity),
        "threshold": LOW_STOCK_THRESHOLD,
    }
