"""Functional tests for product pagination (F3)."""

import pytest

from app.models import Product
from app.services.pagination_service import paginate_products

pytestmark = pytest.mark.functional


def _seed_products(db_session, count: int = 9):
    for index in range(1, count + 1):
        db_session.add(
            Product(
                name=f"Product {index:02d}",
                category="electronics",
                price=10.0 * index,
                stock_quantity=20,
            )
        )
    db_session.commit()


def test_pagination_page_1_returns_first_slice(db_session):
    """Page 1 returns the first page_size products in order."""
    _seed_products(db_session, count=9)
    page_1 = paginate_products(db_session, page=1, page_size=3)
    assert [item.name for item in page_1["items"]] == [
        "Product 01",
        "Product 02",
        "Product 03",
    ]
    assert page_1["total"] == 9


def test_pagination_page_2_and_page_3_return_expected_slices(db_session):
    """Page 2 and Page 3 must return non-overlapping consecutive slices."""
    _seed_products(db_session, count=9)

    page_2 = paginate_products(db_session, page=2, page_size=3)
    assert [item.name for item in page_2["items"]] == [
        "Product 04",
        "Product 05",
        "Product 06",
    ]

    page_3 = paginate_products(db_session, page=3, page_size=3)
    assert [item.name for item in page_3["items"]] == [
        "Product 07",
        "Product 08",
        "Product 09",
    ]
