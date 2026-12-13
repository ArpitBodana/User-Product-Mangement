from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.product import Products
from app.schemas.product_schema import ProductCreate, ProductUpdate


def create_product(data: ProductCreate, user, db: Session):

    product = Products(
        **data.model_dump(),
        user_id=user.id
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def get_products(user, db: Session):

    return db.query(Products).filter(
        Products.user_id == user.id
    ).all()


def get_product(product_id: int, user, db: Session):

    product = db.query(Products).filter(
        Products.id == product_id,
        Products.user_id == user.id
    ).first()

    if not product:
        raise HTTPException(404, "Product not found")

    return product


def update_product(
    product_id: int,
    data: ProductUpdate,
    user,
    db: Session
):

    product = get_product(product_id, user, db)

    update_data = data.model_dump(exclude_unset=True)

# setting updated_data to existing setattr => setattr(product,"name","xyz")=> product.name="xyz"
    for key, value in update_data.items():
        setattr(product, key, value) 

    db.commit()
    db.refresh(product)

    return product


def delete_product(product_id: int, user, db: Session):

    product = get_product(product_id, user, db)

    db.delete(product)
    db.commit()

    return {"message": "Product deleted successfully"}