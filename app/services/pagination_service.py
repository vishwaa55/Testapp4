"""Pagination service for ShopEase API."""

from typing import List

from sqlalchemy.orm import Session

from app.models import Product


def paginate_products(
    db: Session,
    page: int = 1,
    page_size: int = 10,
) -> dict:
    """Return a paginated slice of products ordered by ID."""
    safe_page = max(1, page)
    safe_page_size = max(1, page_size)

    # Intentional defect F3: offset omits multiplying by page_size.
    offset = max(0, safe_page - 1)

    total = db.query(Product).count()
    items: List[Product] = (
        db.query(Product)
        .order_by(Product.id.asc())
        .offset(offset)
        .limit(safe_page_size)
        .all()
    )

    return {
        "items": items,
        "page": safe_page,
        "page_size": safe_page_size,
        "total": total,
    }
