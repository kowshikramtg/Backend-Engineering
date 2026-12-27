import asyncio
import uuid
from pathlib import Path

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    File,
    HTTPException,
    UploadFile,
    status,
)
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.import_job import ImportJob
from app.schemas.import_job import ImportJobResponse
from app.services.import_service import process_import

router = APIRouter(prefix="/imports", tags=["Imports"])

UPLOAD_DIR = Path("uploads")
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


@router.post("", response_model=ImportJobResponse, status_code=status.HTTP_202_ACCEPTED)
async def upload_csv(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if Path(file.filename or "").suffix.lower() != ".csv":
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    UPLOAD_DIR.mkdir(exist_ok=True)

    file_path = UPLOAD_DIR / f"{uuid.uuid4()}.csv"

    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File size exceeds 5 MB limit")

    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    await asyncio.to_thread(file_path.write_bytes, content)

    job = ImportJob(
        filename=file.filename,
    )

    try:
        db.add(job)
        db.commit()
        db.refresh(job)
    except SQLAlchemyError:
        db.rollback()
        file_path.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail="Could not create import job")

    background_tasks.add_task(process_import, job.id, str(file_path))

    return job
