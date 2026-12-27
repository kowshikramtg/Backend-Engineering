from pydantic import BaseModel


class ImportStatsResponse(BaseModel):
    job_id: int
    status: str
    total_records: int
    successful_records: int
    failed_records: int
