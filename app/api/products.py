from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from typing import Optional
from app.schemas.product import ProductCreate, ProductRead
from app.crud.product import create_product, get_products, get_product
from app.utils.dependencies import get_current_user, admin_required
from app.utils.file_upload import save_image

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=ProductRead, dependencies=[Depends(admin_required)])
def create(p: ProductCreate):
    return create_product(p)

@router.post("/upload-image")
def upload_image(file: UploadFile = File(...)):
    path = save_image(file)
    return {"image_url": path}

@router.get("/", response_model=list[ProductRead])
def list_products(page: int = Query(1, ge=1), limit: int = Query(10, ge=1), category_id: Optional[int] = None, search: Optional[str] = None, sort: Optional[str] = None):
    skip = (page - 1) * limit
    filters = {"category_id": category_id, "search": search, "sort": sort}
    return get_products(skip=skip, limit=limit, filters=filters)

@router.get("/{product_id}", response_model=ProductRead)
def read(product_id: int):
    product = get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Not found")
    return product
