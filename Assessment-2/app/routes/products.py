from fastapi import APIRouter, Depends, status, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.services.product_service import (
    create_product,
    get_all_products,
    get_product_by_id,
    update_product,
    delete_product
)


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

# create a product
@router.post(
    "",
    response_model = ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def add_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db)
):
    return create_product(db, product_data)


# retrieve all products 
@router.get(
    "",
    response_model=list[ProductResponse],
    status_code=status.HTTP_200_OK
)
def retrieve_products(
    search: str | None = None,
    in_stock: bool | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    db: Session = Depends(get_db)
):
    if min_price is not None and max_price is not None:
        if min_price > max_price:
            raise HTTPException(
                status_code = 422,
                detail="Minimum price cannot exceed maximum price"
            )
    return get_all_products(
        db, search, in_stock, min_price, max_price
    )


# retrieve product specific to id
@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK
)
def retrieve_product(
    product_id: int,
    db: Session=Depends(get_db)
):
    product = get_product_by_id(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return product


# updating product fields
@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK
)
def modify_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db)
):
    product = update_product(db, product_id, product_data)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def remove_product(
    product_id: int,
    db: Session=Depends(get_db)
):
    deleted = delete_product(db, product_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )