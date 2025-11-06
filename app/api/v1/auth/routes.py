from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import verify_password, hash_password, create_access_token
from app.schemas.auth_schema import Token, LoginIn
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=Token)
def login(data: LoginIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).one_or_none()
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(400, "Invalid credentials")
    access = create_access_token({"id": user.id, "email": user.email, "role": user.role})
    return Token(access_token=access)

@router.post("/register")
def register(email: str, full_name: str, password: str, role: str, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(400, "Email already registered")
    u = User(email=email, full_name=full_name, hashed_password=hash_password(password), role=role)
    db.add(u); db.commit(); db.refresh(u)
    return {"id": u.id}
