# Assessment-2: Inventory Management API

A RESTful Inventory Management API built using FastAPI and SQLAlchemy with SQLite persistence.

## Tech Stack

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- HTTPX
- Ruff

## Features

- Create, retrieve, update and delete products.
- Unique SKU validation.
- Search and filter products.
- Filter by stock availability and price range.
- Add and reduce inventory stock.
- Prevent negative stock.
- Handle missing products and duplicate SKUs.
- Automated API tests.

## Project Structure

```text
Assessment-2/
├── app/
│   ├── database/
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── tests/
│   ├── conftest.py
│   ├── test_products.py
│   └── test_inventory.py
├── inventory.db
└── README.md
```

## Setup

Activate the repository virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies from the repository root:

```powershell
pip install -r requirements.txt
```

## Run the API

From the Assessment-2 directory:

```powershell
uvicorn app.main:app --reload
```

Swagger documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/products` | Create product |
| GET | `/products` | List and filter products |
| GET | `/products/{id}` | Retrieve product |
| PUT | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |
| POST | `/products/{id}/stock` | Adjust stock |
| GET | `/products/{id}/stock` | Retrieve stock |

## Run Tests

From the Assessment-2 directory:

```powershell
python -m pytest -v
```

## Code Quality

Run Ruff:

```powershell
ruff check .
```

## Test Results

- 8 automated tests passing.
- Ruff checks passing.