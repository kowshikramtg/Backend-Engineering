# Assessment-2: Inventory Management API

**Difficulty:** Beginner → Intermediate  
**Domain:** Database Engineering & REST API Development  
**Technology:** Python 3.12, FastAPI, SQLAlchemy, SQLite, Pytest

## 1. Problem Statement

A small retail company currently manages its product inventory using spreadsheets. As its business grows, maintaining stock quantities, tracking products and updating inventory becomes increasingly difficult.

Build an **Inventory Management REST API** that allows the company to manage products and maintain accurate stock information using a persistent database.

## 2. Functional Requirements

### A. Product Management
- Create a product.
- Retrieve all products.
- Retrieve a product by ID.
- Update product details.
- Delete a product.

Each product must contain:
- Unique product ID
- Product name
- Description
- SKU (unique product code)
- Price
- Available stock quantity
- Created timestamp
- Updated timestamp

### B. Inventory Management
Implement functionality to:
- Add stock to an existing product.
- Reduce stock from an existing product.
- Retrieve current stock availability.
- Prevent stock quantities from becoming negative.
- Reject invalid stock adjustment requests.

### C. Product Filtering
Support:
- Search by product name.
- Filter products by stock availability.
- Filter products within a specified price range.

## 3. API Requirements

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/products` | Create product |
| GET | `/products` | List and filter products |
| GET | `/products/{id}` | Retrieve product |
| PUT | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |
| POST | `/products/{id}/stock` | Adjust inventory |
| GET | `/products/{id}/stock` | Check stock |

## 4. Engineering Requirements

1. Integrate SQLite as persistent storage.
2. Use SQLAlchemy ORM for database operations.
3. Design appropriate database models.
4. Implement database session management.
5. Separate API, schemas, services and database responsibilities.
6. Use Pydantic for request and response validation.
7. Handle database errors appropriately.
8. Implement proper HTTP status codes.
9. Write automated tests using Pytest and HTTPX.
10. Ensure data persists after application restart.

## 5. Important Scenarios

- Duplicate SKU submission.
- Updating a nonexistent product.
- Deleting a nonexistent product.
- Attempting to reduce stock below zero.
- Invalid product prices or stock quantities.
- Database connection or transaction failures.
- Application restart without losing existing records.

## 6. Technical Constraints

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- HTTPX
- Ruff

Use SQLAlchemy ORM rather than writing all database operations as raw SQL.

## 7. Acceptance Criteria

- All required endpoints work.
- Product information persists in SQLite.
- Database operations are properly managed.
- Stock cannot become negative.
- Duplicate SKUs are rejected.
- Filtering works correctly.
- Automated tests cover important scenarios.
- Application passes Ruff checks.
- Implementation and documentation are committed to GitHub.

## 8. Evaluation — 100 Marks

| Evaluation Area | Marks |
|---|---:|
| API functionality | 20 |
| Database design and ORM | 25 |
| Data consistency | 15 |
| Validation and error handling | 15 |
| Automated testing | 15 |
| Code quality and documentation | 10 |
| **Total** | **100** |

**Submission:** Push your implementation to GitHub and share the repository URL for engineering review.

**Workflow:** Research → Design → Implement → Test → Commit → Review.