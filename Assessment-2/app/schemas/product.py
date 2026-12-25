from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    sku: str = Field(min_length=3, max_length=50)
    price:  float = Field(gt=0)
    stock:  int = Field(gt=0)

# class ProductUpdate(BaseModel):
#     name: str = Field(min_length=2, max_length=100)
#     description: str | None = Field(default=None, max_length=500)
#     price: float = Field(gt=0)
#     stock: int = Field(gt=0)

class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    sku: str
    price: float
    stock: int
    created_at: datetime
    updated_at: datetime

class ProductUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    sku: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)

class StockAdjustment(BaseModel):
    quantity: int = Field(gt=0)
    operation: str = Field(pattern="^(add|reduce)$")