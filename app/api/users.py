from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.schemas.user import UserRead, UserCreate
from app.crud.user import create_user, get_user_by_username, get_user
from app.utils.dependencies import get_current_user, admin_required
from app.utils.security import hash_password

router = APIRouter(prefix="/users", tags=["users"])

# --------------------------
# Get Current User
# --------------------------
@router.get("/me", response_model=UserRead)
def read_current_user(current_user = Depends(get_current_user)):
    return current_user

# --------------------------
# Get All Users (Admin only)
# --------------------------
@router.get("/", response_model=List[UserRead], dependencies=[Depends(admin_required)])
def read_users():
    # For simplicity, retrieve all users
    # You can add pagination/filters like products later
    # Assuming you have a function get_all_users() in crud/user.py
    from app.crud.user import get_all_users
    return get_all_users()

# --------------------------
# Get Single User by ID (Admin only)
# --------------------------
@router.get("/{user_id}", response_model=UserRead, dependencies=[Depends(admin_required)])
def read_user(user_id: int):
    user = get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# --------------------------
# Create User (Admin only)
# --------------------------
@router.post("/", response_model=UserRead, dependencies=[Depends(admin_required)])
def create_new_user(user: UserCreate):
    existing = get_user_by_username(user.username)
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")
    new_user = create_user(
        username=user.username,
        password=user.password,
        email=user.email,
        role="user"  # by default normal user; admin can be added manually or via DB
    )
    return new_user
