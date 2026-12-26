from fastapi import FastAPI

from app.database.connection import Base, engine
from app.routes.admin import router as admin_router
from app.routes.auth import router as auth_router
from app.routes.notes import router as notes_router
from app.routes.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Identity & Access Management API")

app.include_router(auth_router)

app.include_router(users_router)

app.include_router(admin_router)

app.include_router(notes_router)