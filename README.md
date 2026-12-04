# ShopEase API (`Testapp4`)

ShopEase API is a standalone Python e-commerce backend built as an end-to-end functional and security remediation benchmark target.

> **Note:** The initial test suite intentionally contains failing functional and security tests representing seeded benchmark defects. These failures are expected prior to remediation.

## Technology Stack

- **Python 3.12**
- **FastAPI** & **Uvicorn**
- **SQLAlchemy** & **SQLite**
- **Pydantic v2**
- **pytest** & **httpx**
- **PyYAML**

## Architecture Overview

```text
app/
├── main.py          # FastAPI application entrypoint and health/config endpoints
├── database.py      # SQLAlchemy engine, session management, and SQLite setup
├── models.py        # ORM models (Product, Order)
├── schemas.py       # Pydantic request/response schemas
├── routes/          # HTTP route handlers (products, orders, analytics, inventory)
└── services/        # Business logic and domain services
```

## Installation

```bash
python -m venv .venv
# On Linux/macOS:
source .venv/bin/activate
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Running the API

```bash
uvicorn app.main:app --reload --port 8000
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Running Tests

Run functional tests only:

```bash
pytest tests/functional -q
```

Run security tests only:

```bash
pytest tests/security -q
```

Run the full test suite:

```bash
pytest -q
```

## API Endpoints & Example Requests

### Health Check
```bash
curl http://127.0.0.1:8000/health
```

### Products
- `POST /products` — Create a product
  ```bash
  curl -X POST http://127.0.0.1:8000/products \
    -H "Content-Type: application/json" \
    -d '{"name": "Wireless Mouse", "category": "electronics", "price": 29.99, "stock_quantity": 15}'
  ```
- `GET /products?page=1&page_size=10` — Paginated product listing
- `GET /products/search?q=Mouse` — Search products by name
- `POST /products/import` — Import catalog entries from YAML

### Orders & Pricing
- `POST /orders/price-preview` — Preview subtotal, discount, tax, and total
  ```bash
  curl -X POST http://127.0.0.1:8000/orders/price-preview \
    -H "Content-Type: application/json" \
    -d '{"subtotal": 100.0, "discount_amount": 20.0, "tax_rate": 0.10}'
  ```
- `POST /orders` — Create an order
- `GET /orders?status=shipped` — List orders with optional status filter
- `GET /orders/{order_id}` — Retrieve a single order
- `POST /orders/export` — Export an invoice file

### Analytics & Reports
- `GET /analytics/summary` — Order completion rate and revenue summary
- `POST /analytics/reports` — Generate a sales report

### Inventory
- `GET /inventory/{product_id}` — Check low-stock status for a product
