"""Order analytics service for ShopEase API."""

from typing import Dict

from sqlalchemy.orm import Session

from app.models import Order


def compute_order_analytics(db: Session) -> Dict[str, float]:
    """Compute order completion rate and revenue metrics."""
    orders = db.query(Order).all()
    total_orders = len(orders)
    delivered_orders = sum(1 for order in orders if order.status == "delivered")
    total_revenue = round(sum(order.total_amount for order in orders), 2)

    # Intentional defect F4: division by zero when total_orders is 0.
    completion_rate = round(delivered_orders / total_orders, 4)

    return {
        "total_orders": total_orders,
        "delivered_orders": delivered_orders,
        "completion_rate": completion_rate,
        "total_revenue": total_revenue,
    }
