from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.import_error import ImportError
from app.models.import_job import ImportJob
from app.schemas.import_error import ImportErrorResponse
from app.schemas.import_job import ImportJobResponse
from app.schemas.import_stats import ImportStatsResponse

router = APIRouter(prefix="/imports", tags=["Import Tracking"])


@router.get("/{job_id}", response_model=ImportJobResponse)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(ImportJob, job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


@router.get("/{job_id}/results", response_model=ImportStatsResponse)
def get_results(job_id: int, db: Session = Depends(get_db)):
    job = db.get(ImportJob, job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job.id,
        "status": job.status.value,
        "total_records": job.total_records,
        "successful_records": job.successful_records,
        "failed_records": job.failed_records,
    }


@router.get("/{job_id}/errors", response_model=list[ImportErrorResponse])
def get_errors(job_id: int, db: Session = Depends(get_db)):
    job = db.get(ImportJob, job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return list(
        db.scalars(select(ImportError).where(ImportError.job_id == job_id)).all()
    )
