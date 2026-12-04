"""Analytics and reporting routes for ShopEase API."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import AnalyticsSummaryResponse, ReportRequest
from app.services.analytics_service import compute_order_analytics
from app.services.report_service import generate_sales_report

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary", response_model=AnalyticsSummaryResponse)
def get_analytics_summary(db: Session = Depends(get_db)) -> dict:
    """Return order completion and revenue analytics."""
    return compute_order_analytics(db)


@router.post("/reports")
def create_sales_report(payload: ReportRequest) -> dict:
    """Generate a sales report file."""
    report_path = generate_sales_report(
        report_name=payload.report_name,
        output_dir=payload.output_dir,
    )
    return {"status": "generated", "path": str(report_path)}
