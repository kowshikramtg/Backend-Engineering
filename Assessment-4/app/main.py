from fastapi import FastAPI

from app.database.connection import Base, engine
from app.routes.import_tracking import router as tracking_router
from app.routes.imports import router as imports_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bulk Data Processing & Job Management API")

app.include_router(imports_router)

app.include_router(tracking_router)
