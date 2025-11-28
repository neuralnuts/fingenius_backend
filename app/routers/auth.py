from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.sql import User
from app.models.domain import UserCreate, UserResponse
from passlib.context import CryptContext

router = APIRouter(prefix="/auth", tags=["Auth"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/signup", response_model=UserResponse)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.phone_number == user.phone_number).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Phone number already registered")

    hashed_pw = pwd_context.hash(user.password)
    new_user = User(
        phone_number=user.phone_number,
        full_name=user.full_name,
        email=user.email,
        hashed_password=hashed_pw,
        pan_number=user.pan_number
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login")
def login():
    return {"msg": "JWT Token generation would go here"}
