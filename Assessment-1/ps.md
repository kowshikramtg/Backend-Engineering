# Assessment-1: ServiceDesk REST API

**Difficulty:** Beginner  
**Domain:** Backend API Engineering  
**Technology:** Python 3.12, FastAPI, Pydantic, Pytest

## 1. Problem Statement

A growing software company receives hundreds of internal technical support requests from employees. Currently, requests are handled through informal communication channels, making it difficult to track issues and monitor their progress.

Build a centralized **ServiceDesk REST API** using FastAPI that allows employees to submit support tickets and enables the IT team to manage them.

## 2. Functional Requirements

### A. Create Tickets

Each ticket must contain:

- Unique ticket ID
- Employee name and email
- Issue title and description
- Category: Hardware, Software, Network, Account, Other
- Priority: Low, Medium, High, Critical
- Status: OPEN, IN_PROGRESS, RESOLVED, CLOSED
- Created and updated timestamps

New tickets must automatically receive the `OPEN` status.

### B. Retrieve Tickets

Implement functionality to:

- Retrieve all tickets.
- Retrieve a ticket by ID.
- Retrieve tickets belonging to an employee.
- Filter tickets by priority, status and category.
- Support multiple filters simultaneously.

### C. Update Tickets

Allow partial updates to:

- Priority
- Status
- Description

Updating a ticket must update its `updated_at` timestamp.

### D. Delete Tickets

Allow deletion using ticket ID. Return an appropriate error if the ticket doesn't exist.

## 3. API Requirements

| Method | Endpoint                     | Purpose                   |
| ------ | ---------------------------- | ------------------------- |
| POST   | `/tickets`                   | Create ticket             |
| GET    | `/tickets`                   | List and filter tickets   |
| GET    | `/tickets/{ticket_id}`       | Retrieve ticket           |
| GET    | `/employees/{email}/tickets` | Retrieve employee tickets |
| PATCH  | `/tickets/{ticket_id}`       | Update ticket             |
| DELETE | `/tickets/{ticket_id}`       | Delete ticket             |

## 4. Engineering Requirements

Your implementation must include:

1. Proper FastAPI application structure.
2. Pydantic request and response validation.
3. Appropriate HTTP methods and status codes.
4. Path and query parameter handling.
5. Exception handling.
6. Separation of API routes, schemas and business logic.
7. Input validation and meaningful error responses.
8. Automated testing using Pytest and HTTPX.
9. Accurate Swagger documentation.

**Storage constraint:** Use in-memory storage. Database integration is intentionally excluded from this assessment.

## 5. Edge Cases

Ensure your implementation handles:

- Invalid employee email.
- Unsupported priority or category.
- Missing required fields.
- Nonexistent ticket IDs.
- Invalid status updates.
- Multiple simultaneous filters.
- Partial updates without overwriting unspecified fields.
- Correct timestamp updates.

## 6. Technical Constraints

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX
- Ruff

Additional dependencies require justification.

## 7. Acceptance Criteria

- All six endpoints work correctly.
- Input validation is implemented.
- Appropriate HTTP status codes are returned.
- Edge cases are handled.
- Automated tests cover important scenarios.
- Swagger documentation is accessible.
- Ruff checks pass.
- Implementation is committed to GitHub.

## 8. Evaluation — 100 Marks

| Evaluation Area               |   Marks |
| ----------------------------- | ------: |
| API functionality             |      25 |
| Architecture and design       |      20 |
| Validation and error handling |      15 |
| Data consistency              |      10 |
| Automated testing             |      20 |
| Documentation and Git hygiene |      10 |
| **Total**                     | **100** |

## 9. Learning Resources

- FastAPI: https://fastapi.tiangolo.com/tutorial/
- Pydantic: https://docs.pydantic.dev/latest/
- HTTP Status Codes: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status
- Pytest: https://docs.pytest.org/en/stable/
- HTTPX: https://www.python-httpx.org/

**Submission:** Push your implementation to your GitHub repository and submit the repository URL for engineering review.

**Expected workflow:** Research → Design → Implement → Test → Commit → Review.
