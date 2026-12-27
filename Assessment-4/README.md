# Assessment-4: Bulk Data Processing & Job Management API

## Overview

A REST API built with FastAPI that supports CSV employee imports, background processing, job tracking, and record-level error reporting.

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

- CSV file uploads with file size validation.
- Background processing using FastAPI BackgroundTasks.
- Unique import job identification.
- Job status tracking: PENDING, PROCESSING, COMPLETED, FAILED.
- Employee record validation using Pydantic.
- Duplicate email prevention.
- Partial success handling.
- Persistent import error records.
- Import statistics and processing results.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/imports` | Upload CSV |
| GET | `/imports/{job_id}` | Retrieve job details |
| GET | `/imports/{job_id}/results` | Retrieve import statistics |
| GET | `/imports/{job_id}/errors` | Retrieve failed records |

## CSV Format

Required columns:

```csv
name,email,department
Alice Johnson,alice@example.com,Engineering
Bob Smith,bob@example.com,Finance
```

## Setup

```bash
python -m venv .venv
```

Activate the environment and install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

From the Assessment-4 directory:

```bash
uvicorn app.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

## Run Tests

From the repository root:

```bash
pytest Assessment-4/tests/ -v
```

## Design Notes

- Background processing is implemented using FastAPI BackgroundTasks.
- SQLAlchemy manages persistent employee, job, and error records.
- Invalid records do not prevent valid records from being imported.
- Duplicate employee emails are rejected.
- Automated tests use an isolated in-memory SQLite database.

## Learning Outcomes

- Background job processing.
- Database transaction management.
- CSV parsing and validation.
- REST API design.
- Error handling and partial failure management.
- Automated API testing.