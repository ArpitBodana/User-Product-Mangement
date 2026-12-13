from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.user_schema import CreateUser, UserLogin, UserResponse
from app.services.auth_service import (
    register_user,
    login_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse)
def register(data: CreateUser,db: Session = Depends(get_db)):
    return register_user(data, db)


@router.post("/login")
def login(
    data: UserLogin,
    db: Session = Depends(get_db)
):
    return login_user(data, db)