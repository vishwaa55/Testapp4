"""Inventory routes for ShopEase API."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import InventoryStatusResponse
from app.services.inventory_service import get_inventory_status

router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.get("/{product_id}", response_model=InventoryStatusResponse)
def check_inventory(product_id: int, db: Session = Depends(get_db)) -> dict:
    """Return low-stock classification for a product."""
    status = get_inventory_status(db=db, product_id=product_id)
    if status is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return status
