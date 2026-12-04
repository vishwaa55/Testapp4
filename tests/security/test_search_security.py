"""Security tests for product search SQL injection (S2)."""

import sqlite3

import pytest

from app.services.search_service import search_products_by_name

pytestmark = pytest.mark.security


def _create_temp_db(tmp_path) -> sqlite3.Connection:
    db_path = tmp_path / "search_test.db"
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            stock_quantity INTEGER NOT NULL
        )
        """
    )
    conn.executemany(
        "INSERT INTO products (name, category, price, stock_quantity) VALUES (?, ?, ?, ?)",
        [
            ("Wireless Mouse", "electronics", 29.99, 15),
            ("Mechanical Keyboard", "electronics", 89.99, 8),
            ("Ceramic Mug", "home", 14.50, 25),
        ],
    )
    conn.commit()
    return conn


def test_search_products_normal_query(tmp_path):
    """Normal search query returns matching products."""
    conn = _create_temp_db(tmp_path)
    try:
        results = search_products_by_name(conn, "Mouse")
        assert len(results) == 1
        assert results[0]["name"] == "Wireless Mouse"
    finally:
        conn.close()


def test_search_products_resists_sql_injection(tmp_path):
    """SQL injection payload must be treated as a literal string, not SQL syntax."""
    conn = _create_temp_db(tmp_path)
    try:
        results = search_products_by_name(conn, "' OR '1'='1")
        assert results == []
    finally:
        conn.close()
