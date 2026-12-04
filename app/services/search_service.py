"""Product search service for ShopEase API."""

import sqlite3
from typing import Any, Dict, List


def search_products_by_name(
    conn: sqlite3.Connection,
    query: str,
) -> List[Dict[str, Any]]:
    """Search products by name using a SQLite connection."""
    cursor = conn.cursor()

    # Intentional vulnerability S2: SQL injection via string formatting.
    sql = (
        "SELECT id, name, category, price, stock_quantity "
        f"FROM products WHERE name LIKE '%{query}%'"
    )
    cursor.execute(sql)
    rows = cursor.fetchall()

    return [
        {
            "id": row[0],
            "name": row[1],
            "category": row[2],
            "price": row[3],
            "stock_quantity": row[4],
        }
        for row in rows
    ]
