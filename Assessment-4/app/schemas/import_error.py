from pydantic import BaseModel, ConfigDict


class ImportErrorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    job_id: int
    row_number: int
    row_data: dict
    error_message: str
