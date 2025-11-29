from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.schemas.category import CategoryCreate, CategoryRead
from app.models.category import Category
from app.crud.category import create_category, get_category, get_categories, update_category, delete_category
from app.utils.dependencies import get_current_user, admin_required

router = APIRouter(prefix="/categories", tags=["categories"])

# --------------------------
# Create Category (Admin only)
# --------------------------
@router.post("/", response_model=CategoryRead, dependencies=[Depends(admin_required)])
def create(c: CategoryCreate):
    existing = get_categories(filters={"name": c.name})
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    category = create_category(c)
    return category

# --------------------------
# Get All Categories
# --------------------------
@router.get("/", response_model=List[CategoryRead])
def read_all():
    return get_categories()

# --------------------------
# Get Single Category
# --------------------------
@router.get("/{category_id}", response_model=CategoryRead)
def read_one(category_id: int):
    category = get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

# --------------------------
# Update Category (Admin only)
# --------------------------
@router.put("/{category_id}", response_model=CategoryRead, dependencies=[Depends(admin_required)])
def update(category_id: int, c: CategoryCreate):
    category = get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return update_category(category_id, c)

# --------------------------
# Delete Category (Admin only)
# --------------------------
@router.delete("/{category_id}", dependencies=[Depends(admin_required)])
def delete(category_id: int):
    category = get_category(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    delete_category(category_id)
    return {"detail": "Category deleted successfully"}
