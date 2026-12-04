"""Product catalog routes for ShopEase API."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product
from app.schemas import (
    ImportCatalogRequest,
    ImportCatalogResponse,
    PaginatedProductsResponse,
    ProductCreate,
    ProductResponse,
)
from app.services.import_service import import_catalog_from_yaml
from app.services.pagination_service import paginate_products
from app.services.search_service import search_products_by_name

router = APIRouter(prefix="/products", tags=["products"])


@router.post("", response_model=ProductResponse, status_code=201)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)) -> Product:
    """Create a new product in the catalog."""
    product = Product(**payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


@router.get("", response_model=PaginatedProductsResponse)
def list_products(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
) -> dict:
    """Return a paginated list of products."""
    return paginate_products(db, page=page, page_size=page_size)


@router.get("/search")
def search_products(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
) -> list:
    """Search products by name."""
    raw_conn = db.get_bind().raw_connection()
    try:
        return search_products_by_name(raw_conn, q)
    finally:
        raw_conn.close()


@router.post("/import", response_model=ImportCatalogResponse)
def import_catalog(payload: ImportCatalogRequest) -> dict:
    """Import catalog data from YAML."""
    data = import_catalog_from_yaml(payload.yaml_content)
    return {"imported": data}
