import csv
from datetime import datetime, UTC

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.database.connection import SessionLocal
from app.models.employee import Employee
from app.models.import_error import ImportError
from app.models.import_job import ImportJob, JobStatus
from app.schemas.employee import EmployeeCreate


REQUIRED_COLUMNS = {"name", "email", "department"}


def process_import(job_id: int, file_path: str):

    db = SessionLocal()

    try:
        job = db.get(ImportJob, job_id)

        if job is None:
            return

        job.status = JobStatus.PROCESSING
        db.commit()

        total = 0
        successful = 0
        failed = 0

        with open(
            file_path,
            mode="r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("CSV file is empty or has no header")

            reader.fieldnames = [
                column.strip().lower()
                for column in reader.fieldnames
            ]

            if not REQUIRED_COLUMNS.issubset(set(reader.fieldnames)):
                raise ValueError(
                    "CSV must contain name, email and department columns"
                )

            seen_emails = set()

            for row_number, row in enumerate(reader, start=2):
                total += 1

                try:
                    record = EmployeeCreate.model_validate(row)

                    email = str(record.email).lower()

                    if email in seen_emails:
                        raise ValueError("Duplicate email in CSV")

                    existing = db.scalar(
                        select(Employee).where(Employee.email == email)
                    )

                    if existing:
                        raise ValueError("Employee email already exists")

                    employee = Employee(
                        name=record.name,
                        email=email,
                        department=record.department
                    )

                    db.add(employee)

                    try:
                        db.flush()
                    except IntegrityError:
                        db.rollback()
                        raise ValueError("Employee email already exists")

                    seen_emails.add(email)
                    successful += 1

                except (ValidationError, ValueError) as exc:
                    failed += 1

                    error = ImportError(
                        job_id=job_id,
                        row_number=row_number,
                        row_data=row,
                        error_message=str(exc)[:500]
                    )

                    db.add(error)

                job.total_records = total
                job.successful_records = successful
                job.failed_records = failed

                db.commit()

        job.status = JobStatus.COMPLETED
        job.completed_at = datetime.now(UTC)
        db.commit()

    except Exception:
        db.rollback()

        job = db.get(ImportJob, job_id)

        if job is not None:
            job.status = JobStatus.FAILED
            job.completed_at = datetime.now(UTC)
            db.commit()

    finally:
        db.close()