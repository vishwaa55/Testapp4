"""Pydantic schemas for ShopEase API requests and responses."""

from datetime import datetime
from typing import Any, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    """Shared product attributes."""

    name: str = Field(..., min_length=1, max_length=120)
    category: str = Field(default="general", max_length=80)
    price: float = Field(..., gt=0)
    stock_quantity: int = Field(default=0, ge=0)
    description: Optional[str] = Field(default="", max_length=500)


class ProductCreate(ProductBase):
    """Schema for creating a product."""


class ProductResponse(ProductBase):
    """Schema for returning a product."""

    model_config = ConfigDict(from_attributes=True)

    id: int


class PaginatedProductsResponse(BaseModel):
    """Schema for paginated product listings."""

    items: List[ProductResponse]
    page: int
    page_size: int
    total: int


class PricingRequest(BaseModel):
    """Schema for price calculation requests."""

    subtotal: float = Field(..., ge=0)
    discount_amount: float = Field(default=0.0, ge=0)
    tax_rate: float = Field(default=0.10, ge=0, le=1.0)


class PricingResponse(BaseModel):
    """Schema for price calculation results."""

    subtotal: float
    discount_amount: float
    taxable_amount: float
    tax_amount: float
    total_amount: float


class OrderCreate(BaseModel):
    """Schema for creating an order."""

    customer_name: str = Field(..., min_length=1, max_length=120)
    status: str = Field(default="pending", max_length=40)
    subtotal: float = Field(..., ge=0)
    discount_amount: float = Field(default=0.0, ge=0)
    tax_rate: float = Field(default=0.10, ge=0, le=1.0)


class OrderResponse(BaseModel):
    """Schema for returning an order."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_name: str
    status: str
    subtotal: float
    discount_amount: float
    tax_amount: float
    total_amount: float
    created_at: datetime


class AnalyticsSummaryResponse(BaseModel):
    """Schema for order analytics summary."""

    total_orders: int
    delivered_orders: int
    completion_rate: float
    total_revenue: float


class InventoryStatusResponse(BaseModel):
    """Schema for product inventory classification."""

    product_id: int
    name: str
    stock_quantity: int
    low_stock: bool
    threshold: int


class ExportRequest(BaseModel):
    """Schema for invoice export requests."""

    order_id: int
    filename: str
    content: str


class ReportRequest(BaseModel):
    """Schema for report generation requests."""

    report_name: str
    output_dir: Optional[str] = None


class ImportCatalogRequest(BaseModel):
    """Schema for YAML catalog import requests."""

    yaml_content: str


class ImportCatalogResponse(BaseModel):
    """Schema for YAML catalog import results."""

    imported: Any
