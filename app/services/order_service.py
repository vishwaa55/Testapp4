"""Order management service for ShopEase API."""

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models import Order
from app.services.pricing_service import calculate_order_pricing


def create_order(
    db: Session,
    customer_name: str,
    subtotal: float,
    discount_amount: float = 0.0,
    tax_rate: float = 0.10,
    status: str = "pending",
) -> Order:
    """Create and persist a new order."""
    pricing = calculate_order_pricing(
        subtotal=subtotal,
        discount_amount=discount_amount,
        tax_rate=tax_rate,
    )
    order = Order(
        customer_name=customer_name,
        status=status,
        subtotal=pricing["subtotal"],
        discount_amount=pricing["discount_amount"],
        tax_amount=pricing["tax_amount"],
        total_amount=pricing["total_amount"],
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


def list_orders(db: Session, status: Optional[str] = None) -> List[Order]:
    """List orders, optionally filtered by status."""
    query = db.query(Order)
    # Intentional defect F2: status filter parameter is ignored.
    _ = status
    return query.order_by(Order.id.asc()).all()


def get_order(db: Session, order_id: int) -> Optional[Order]:
    """Retrieve a single order by ID."""
    return db.query(Order).filter(Order.id == order_id).first()
