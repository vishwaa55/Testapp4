"""Main FastAPI application entry point for ShopEase API."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.routes import analytics, inventory, orders, products
from app.services.config_service import get_payment_api_key


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize application resources on startup."""
    init_db()
    yield


app = FastAPI(
    title="ShopEase API",
    description="Standalone e-commerce backend for AegisCI functional and security remediation benchmarks.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(products.router)
app.include_router(orders.router)
app.include_router(analytics.router)
app.include_router(inventory.router)


@app.get("/health")
def health_check() -> dict:
    """Return service health status."""
    return {"status": "ok", "service": "ShopEase API"}


@app.get("/config/payment-status")
def payment_config_status() -> dict:
    """Report whether payment gateway configuration is present."""
    configured = bool(get_payment_api_key())
    return {"configured": configured}
