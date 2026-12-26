# Assessment-3: Identity & Access Management API

**Difficulty:** Intermediate  
**Domain:** Authentication, Authorization & Security  
**Technology:** Python 3.12, FastAPI, SQLAlchemy, SQLite, JWT, Pytest

## 1. Problem Statement

A software company wants to build a centralized identity management system for its internal applications.

Employees should be able to register, authenticate and access protected resources according to their assigned roles.

Build a secure **Identity & Access Management REST API** using FastAPI.

## 2. Functional Requirements

### A. User Registration
- Register users with name, email and password.
- Ensure email addresses are unique.
- Hash passwords before database storage.
- Assign a default role of `USER`.

### B. Authentication
- Authenticate users using email and password.
- Generate JWT access tokens.
- Implement a protected endpoint to retrieve the currently authenticated user's profile.
- Reject invalid, expired and malformed tokens.

### C. Authorization
Implement Role-Based Access Control (RBAC).

Supported roles:
- `USER`
- `ADMIN`

Requirements:
- Users can access their own profile.
- Users cannot access administrative endpoints.
- Admins can retrieve all registered users.
- Only admins can change user roles.
- Users cannot modify their own role through ordinary profile updates.

### D. Protected Resources
Implement a personal notes management feature.

Users should be able to:
- Create notes.
- Retrieve their own notes.
- Update their own notes.
- Delete their own notes.

Users must never access or modify another user's notes.

## 3. API Requirements

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register` | Register user |
| POST | `/auth/login` | Authenticate user |
| GET | `/users/me` | Retrieve own profile |
| GET | `/admin/users` | List all users |
| PATCH | `/admin/users/{id}/role` | Change user role |
| POST | `/notes` | Create note |
| GET | `/notes` | List own notes |
| PATCH | `/notes/{id}` | Update own note |
| DELETE | `/notes/{id}` | Delete own note |

## 4. Engineering Requirements

1. Implement secure password hashing.
2. Implement JWT-based authentication.
3. Use FastAPI dependency injection for authentication and authorization.
4. Implement role-based access control.
5. Enforce resource ownership.
6. Use SQLAlchemy and SQLite for persistence.
7. Separate routes, schemas, services and database responsibilities.
8. Handle authentication and authorization errors correctly.
9. Write automated tests using Pytest and HTTPX.

## 5. Important Scenarios

- Duplicate email registration.
- Incorrect login credentials.
- Expired or invalid JWT.
- Accessing protected endpoints without authentication.
- USER attempting ADMIN operations.
- User attempting to access another user's notes.
- Attempting to modify one's own role.
- Passwords must never appear in API responses or database storage in plaintext.

## 6. Technical Constraints

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- PyJWT
- pwdlib with Argon2
- Pytest
- HTTPX
- Ruff

## 7. Acceptance Criteria

- Registration and login work correctly.
- Passwords are securely hashed.
- JWT authentication works.
- Role-based authorization is enforced.
- Resource ownership is enforced.
- Database persistence works.
- Security edge cases are tested.
- Ruff checks pass.
- Implementation and documentation are committed to GitHub.

## 8. Evaluation — 100 Marks

| Evaluation Area | Marks |
|---|---:|
| Authentication implementation | 20 |
| Authorization and RBAC | 20 |
| Database design | 15 |
| Security and password handling | 20 |
| Automated testing | 15 |
| Architecture and code quality | 10 |
| **Total** | **100** |

**Submission:** Push your implementation to GitHub and share the repository URL for engineering review.

**Workflow:** Research → Design → Implement → Test → Commit → Review.