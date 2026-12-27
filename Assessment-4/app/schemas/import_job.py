from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.import_job import JobStatus


class ImportJobResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    filename: str
    status: JobStatus
    total_records: int
    successful_records: int
    failed_records: int
    created_at: datetime
    completed_at: datetime | None
