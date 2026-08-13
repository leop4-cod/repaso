# Restaurant Operations and Billing API

Backend REST API developed in Python and FastAPI designed for restaurant floor management, digital kitchen orders, and automated billing calculation with tax breakdowns.

## Architecture and Technologies

Layered architecture separating data models, business domain rules, and HTTP endpoint controllers.

- Runtime: Python 3.10+
- Framework: FastAPI
- Data Validation: Pydantic v2
- Server: Uvicorn ASGI

## API Endpoints

Interactive Swagger documentation is available at `/docs`.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Service healthcheck verification |
| GET | `/api/tables` | Current state of dining tables |
| GET | `/api/menu` | List of active menu items and pricing |
| POST | `/api/orders` | Register new kitchen order for a table |
| GET | `/api/orders/{order_id}/bill` | Generate itemized bill with tax computation |
| PATCH | `/api/orders/{order_id}/status` | Update preparation and delivery order status |

## Installation and Execution

Clone the repository and install requirements:

```bash
git clone https://github.com/leop4-cod/repaso.git
cd repaso
pip install -r requirements.txt
```

Start the ASGI server:

```bash
uvicorn restaurante_api.main:app --reload --port 8000
```
