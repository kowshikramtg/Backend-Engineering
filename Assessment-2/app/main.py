from fastapi import FastAPI

from app.database.connection import Base, engine
from app.models.product import Product
from app.routes.products import router as product_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title = "Inventory Management API",
    description = "Product and inventory management system",
    version = "1.0.0"
)

app.include_router(product_router)