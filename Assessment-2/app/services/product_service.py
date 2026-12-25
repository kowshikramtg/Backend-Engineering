from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate, StockAdjustment


def create_product(db: Session, product_data: ProductCreate) -> Product:
    new_product=Product(
        name = product_data.name, 
        description=product_data.description,
        sku=product_data.sku,
        price=product_data.price,
        stock=product_data.stock
    )
    try:
        db.add(new_product)
        db.commit()
        db.refresh(new_product)

    except IntegrityError:
        db.rollback()
        raise ValueError("SKU already exists")

    return new_product

# retrive all stock details
def get_all_products(
        db: Session,
        search: str | None = None,
        in_stock: bool | None = None,
        min_price: float | None = None,
        max_price: float | None = None
) -> list[Product]:
    query = select(Product)

    if search:
        query = query.where(Product.name.ilike(f"%{search}%"))

    if in_stock is not None:
        if in_stock:
            query = query.where(Product.stock > 0)
        else:
            query = query.where(Product.stock == 0)
    if min_price is not None:
        query = query.where(Product.price >= min_price)
    if max_price is not None:
        query = query.where(Product.price <= max_price)

    return list(db.scalars(query).all())

# retrive specific stock detail
def get_product_by_id(db: Session, product_id: int) -> Product | None:
    return db.get(Product, product_id)


# update products specifically fields using put
def update_product(
        db: Session,
        product_id: int,
        product_data: ProductUpdate
) -> Product | None:
    product = db.get(Product, product_id)

    if product is None:
        return None

    updates = product_data.model_dump()

    for field, value in updates.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)

    return product

# delete product specific to product id 
def delete_product(db: Session, product_id: int) -> bool:
    product = db.get(Product, product_id)

    if product is None:
        return False

    db.delete(product)
    db.commit()

    return True


def adjust_stock(
        db: Session,
        product_id: int,
        adjustment: StockAdjustment
) -> Product | None:
    product = db.get(Product, product_id)

    if product is None:
        return None

    if adjustment.operation == "add":
        product.stock += adjustment.quantity

    elif adjustment.operation == "reduce":
        if product.stock < adjustment.quantity:
            raise ValueError("Insufficient stock available")
        product.stock -= adjustment.quantity

    db.commit()
    db.refresh(product)

    return product

def get_stock(db: Session, product_id: int) -> int | None:
    product = db.get(Product, product_id)

    if product is None:
        return None
    return product.stock