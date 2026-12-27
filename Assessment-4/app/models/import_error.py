from sqlalchemy import ForeignKey, Integer, JSON, String 
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base

class ImportError(Base):
    __tablename__ = "import_errors"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )
    job_id: Mapped[int] = mapped_column(
        ForeignKey("import_jobs.id"),
        nullable=False,
        index=True
    )

    row_number: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    row_data: Mapped[dict] = mapped_column(
        JSON, nullable=False
    )
    error_message: Mapped[str] = mapped_column(
        String(500), nullable=False
    )