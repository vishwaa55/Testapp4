"""Order management routes for ShopEase API."""

from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    ExportRequest,
    OrderCreate,
    OrderResponse,
    PricingRequest,
    PricingResponse,
)
from app.services.export_service import export_invoice
from app.services.order_service import create_order, get_order, list_orders
from app.services.pricing_service import calculate_order_pricing

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/price-preview", response_model=PricingResponse)
def preview_price(payload: PricingRequest) -> dict:
    """Preview pricing calculation for an order."""
    return calculate_order_pricing(
        subtotal=payload.subtotal,
        discount_amount=payload.discount_amount,
        tax_rate=payload.tax_rate,
    )


@router.post("", response_model=OrderResponse, status_code=201)
def place_order(payload: OrderCreate, db: Session = Depends(get_db)):
    """Create a new order."""
    return create_order(
        db=db,
        customer_name=payload.customer_name,
        subtotal=payload.subtotal,
        discount_amount=payload.discount_amount,
        tax_rate=payload.tax_rate,
        status=payload.status,
    )


@router.get("", response_model=List[OrderResponse])
def get_orders(
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """List orders with optional status filtering."""
    return list_orders(db=db, status=status)


@router.get("/{order_id}", response_model=OrderResponse)
def retrieve_order(order_id: int, db: Session = Depends(get_db)):
    """Retrieve a single order by ID."""
    order = get_order(db=db, order_id=order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.post("/export")
def export_order_invoice(payload: ExportRequest) -> dict:
    """Export an order invoice to disk."""
    output_path = export_invoice(filename=payload.filename, content=payload.content)
    return {"status": "exported", "path": str(output_path)}
