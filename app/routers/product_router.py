from fastapi import (
    APIRouter, Depends, BackgroundTasks,
    UploadFile, File, Query
)
from sqlalchemy.orm import Session
import shutil
import os

from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.product_schema import ProductCreate,ProductUpdate,ProductResponse

from app.services.product_service import (
    create_product,
    get_products,
    get_product,
    update_product,
    delete_product
)


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/", response_model=ProductResponse)
def create(
    data: ProductCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return create_product(data, user, db)


@router.get("/", response_model=list[ProductResponse])
def read_all(
    search: str | None = Query(default=None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    products = get_products(user, db)

    if search:
        products = [
            p for p in products
            if search.lower() in p.name.lower()
        ]

    return products


@router.get("/{product_id}", response_model=ProductResponse)
def read_one(
    product_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return get_product(product_id, user, db)


@router.put("/{product_id}", response_model=ProductResponse)
def update(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return update_product(product_id, data, user, db)


@router.delete("/{product_id}")
def delete(
    product_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return delete_product(product_id, user, db)


# Background task example

def process_file(filename: str):
    print(f"Processing file: {filename}")


@router.post("/background-task")
def run_background_task(
    background_tasks: BackgroundTasks,
    user: User = Depends(get_current_user)
):
    background_tasks.add_task(
        process_file,
        "sample.txt"
    )

    return {"message": "Background task scheduled"}


# File upload example

@router.post("/upload")
def upload_file(
    file: UploadFile = File(...),
    user: User = Depends(get_current_user)
):
    os.makedirs("app/uploads", exist_ok=True)

    file_path = os.path.join(
        "app/uploads",
        os.path.basename(file.filename)
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    file.file.close()

    return {
        "message": "File uploaded successfully",
        "filename": os.path.basename(file.filename)
    }