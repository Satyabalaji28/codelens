from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.auth import *
from app.services.auth_service import *

router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post("/register")
def register(
    user: UserRegister,
    db: Session = Depends(get_db),
):
    created = register_user(
        db,
        user.email,
        user.password,
    )

    if not created:
        raise HTTPException(
            status_code=400,
            detail="User already exists",
        )

    return {
        "message": "User created"
    }


@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db),
):
    token = login_user(
        db,
        user.email,
        user.password,
    )

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
        )

    return {
        "access_token": token,
        "token_type": "bearer",
    }