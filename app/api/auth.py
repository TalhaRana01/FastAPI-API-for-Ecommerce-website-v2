from fastapi import APIRouter, HTTPException, Depends
from app.schemas.user import UserCreate, Token
from app.crud.user import create_user, get_user_by_username
from app.utils.security import verify_password, create_access_token
from datetime import timedelta

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=dict)
def register(user: UserCreate):
    existing = get_user_by_username(user.username)
    if existing:
        raise HTTPException(status_code=400, detail="Username exists")
    new_user = create_user(user.username, user.password, user.email)
    return {"id": new_user.id, "username": new_user.username}

@router.post("/login", response_model=Token)
def login(form_data: UserCreate):  # you can use OAuth2PasswordRequestForm for form login
    user = get_user_by_username(form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}
