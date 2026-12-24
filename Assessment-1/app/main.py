from fastapi import FastAPI
from app.routes.tickets import router as ticket_router

app = FastAPI(
    title="Backend Engineering Lab",
    description="Hands-on backend engineering assessments",
    version="0.1.0",
)

app.include_router(ticket_router)


@app.get("/")
async def root():
    return {
        "message": "Backend Engineering Lab is running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }
